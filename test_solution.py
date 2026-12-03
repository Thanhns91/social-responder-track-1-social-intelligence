import unittest
from solution import Engine, normalize

class ClassificationTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model=Engine()

    def query(self,text):
        return self.model.process({"message_id":"new","content":text})

    def test_slang(self):
        self.assertEqual(normalize("ko 😍"),"không thích")

    def test_uncertainty(self):
        self.assertTrue(self.query("????")["needs_review"])

    def test_spam(self):
        self.assertTrue(self.query("nhan qua nhan qua nhan qua 🎁🎁🎁")["spam"])

