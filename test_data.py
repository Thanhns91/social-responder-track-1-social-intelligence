import unittest
from runner import table


class DatasetTest(unittest.TestCase):
    def test_input(self):
        rows = table("Social_Messages")
        self.assertEqual(len(rows), 9000)
        ids = [row["message_id"] for row in rows]
        self.assertTrue(all(ids))
        self.assertEqual(len(ids), len(set(ids)))
