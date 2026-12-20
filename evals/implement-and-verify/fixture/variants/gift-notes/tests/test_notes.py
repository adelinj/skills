import unittest

from shop.notes import gift_wrap_fee, wants_gift_wrap


class GiftWrapTest(unittest.TestCase):
    def test_note_asking_for_gift_wrap(self):
        self.assertTrue(wants_gift_wrap("Please gift wrap it"))

    def test_empty_note(self):
        self.assertFalse(wants_gift_wrap(""))

    def test_fee_for_a_saved_order(self):
        self.assertEqual(gift_wrap_fee({"note": "gift wrap please"}), 2.5)


if __name__ == "__main__":
    unittest.main()
