import hashlib
import json
from collections import Counter
from solution import Engine, examples, normalize, FIELDS


def held_out(text):
    digest = hashlib.sha256(normalize(text).encode()).digest()
    return int.from_bytes(digest[:4],"big") % 5 == 0


def evaluate():
    train, test = [], []
    for row, label in examples():
        (test if held_out(row["content"]) else train).append((row,label))
    model = Engine(train)
    counts = {field:Counter() for field in FIELDS}
    for row,truth in test:
        pred = model.process(row)
        for field in FIELDS:
            counts[field][truth[field],str(pred[field])] += 1
    metrics = {}
    for field, pairs in counts.items():
        scores = []
        for label in sorted({x for pair in pairs for x in pair}):
            tp = pairs[label,label]
            precision = tp/(sum(n for (a,b),n in pairs.items() if b==label) or 1)
            recall = tp/(sum(n for (a,b),n in pairs.items() if a==label) or 1)
            f1 = 2*precision*recall/(precision+recall or 1)
            scores.append(f1)
            if field=="spam" and label=="True":
                metrics["spam_positive"] = {"precision":precision,"recall":recall,"f1":f1}
        metrics[field+"_macro_f1"] = sum(scores)/(len(scores) or 1)
    return {"train":len(train),"test":len(test),"metrics":metrics}

if __name__=="__main__":
    print(json.dumps(evaluate(),indent=2))

