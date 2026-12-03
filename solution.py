"""Vietnamese word/bigram TF-IDF nearest-neighbour classifier."""
import math
import re
import unicodedata as ud
from collections import Counter, defaultdict
from runner import table, main

FIELDS = ("topic", "sentiment", "priority", "spam")
ALIASES = {"ko":"không", "k":"không", "k0":"không", "bn":"bao nhiêu", "bnhiu":"bao nhiêu", "dc":"được", "mik":"mình", "mn":"mọi người", "ad":"quản trị", "😍":" thích ", "😤":" bực ", "😢":" buồn ", "🎁":" quà ", "❤️":" yêu "}


def normalize(text):
    text = ud.normalize("NFC", str(text)).lower()
    for icon in ("😍", "😤", "😢", "🎁", "❤️"):
        text = text.replace(icon, ALIASES[icon])
    words = re.findall(r"\w+", re.sub(r"(.)\1{2,}", r"\1", text))
    return " ".join(ALIASES.get(w,w) for w in words)


def features(text):
    tokens = "".join(c for c in ud.normalize("NFD", text.replace("đ","d")) if not ud.combining(c)).split()
    return set(tokens) | {" ".join(pair) for pair in zip(tokens, tokens[1:])}


def examples():
    messages = {r["message_id"]:r for r in table("Social_Messages")}
    return [(messages[l["message_id"]],l) for l in table("Social_Labels_Train") if l["message_id"] in messages]


class Engine:
    input_table = "Social_Messages"

    def __init__(self, training=None):
        corpus = examples() if training is None else training
        groups = defaultdict(list)
        for row, label in corpus:
            groups[normalize(row["content"])].append(label)
        self.labels = list(groups.values())
        vectors = [features(s) for s in groups]
        df = Counter(x for v in vectors for x in v)
        self.idf = {x:1+math.log((len(vectors)+1)/(n+1)) for x,n in df.items()}
        self.postings = defaultdict(list)
        for i,v in enumerate(vectors):
            norm = math.sqrt(sum(self.idf[x]**2 for x in v)) or 1
            for x in v:
                self.postings[x].append((i,self.idf[x]/norm))

    def process(self, event):
        text = normalize(event["content"])
        tokens = features(text)
        norm = math.sqrt(sum(self.idf.get(x,1)**2 for x in tokens)) or 1
        sims = Counter()
        for x in tokens:
            for i,weight in self.postings.get(x,()):
                sims[i] += weight*self.idf[x]/norm
        votes = {f:Counter() for f in FIELDS}
        for i,sim in sims.most_common(5):
            labs = self.labels[i]
            for lab in labs:
                for f in FIELDS:
                    votes[f][lab[f]] += sim**4 / len(labs)
        out = {"message_id":event["message_id"],"normalized_content":text}
        shares = []
        for f in FIELDS:
            top = votes[f].most_common(1)
            label,weight = top[0] if top else ({"topic":"other","sentiment":"neutral","priority":"low","spam":"False"}[f],0)
            out[f] = label.lower()=="true" if f=="spam" else label
            shares.append(weight/(sum(votes[f].values()) or 1))
        similarity = max(sims.values(),default=0)
        out["confidence"] = round(min(1.0,similarity*min(shares)),3)
        out["needs_review"] = out["confidence"] < .55 or len(tokens)<2
        out["reason"] = "Ý kiến của 5 mẫu gần nhất, có trọng số theo độ tương đồng TF-IDF."
        return out


if __name__ == "__main__":
    main(Engine())

