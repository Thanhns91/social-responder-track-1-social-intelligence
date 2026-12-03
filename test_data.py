import unittest
from starter import inputs


class DatasetTest(unittest.TestCase):
    def test_input(self):
        rows = list(inputs())
        self.assertEqual(len(rows), 9000)
        ids = [row["message_id"] for row in rows]
        self.assertTrue(all(ids))
        self.assertEqual(len(ids), len(set(ids)))
