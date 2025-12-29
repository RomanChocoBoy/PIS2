import unittest
from FruitsMaker import Fruit, Juice, FileReader, ItemMaker


class MyTestCase(unittest.TestCase):

    def test_item_maker_fruit(self):

        maker = ItemMaker()
        lines = ['fruit; "Банан"; 80; "Эквадор"']
        items = maker.ManageNewItems(lines)

        self.assertEqual(len(items), 1)
        self.assertIsInstance(items[0], Fruit)
        self.assertEqual(items[0].name, "Банан")
        self.assertEqual(items[0].price, 80)


    def test_item_maker_juice(self):

        maker = ItemMaker()
        lines = ['juice; "яблоко"; 120']
        items = maker.ManageNewItems(lines)

        self.assertEqual(len(items), 1)
        self.assertIsInstance(items[0], Juice)
        self.assertEqual(items[0].taste, "яблоко")
        self.assertEqual(items[0].price, 120)

if __name__ == '__main__':
    unittest.main()