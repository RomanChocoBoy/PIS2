class Product:
    def __init__(self):
        pass

    def Show(self):
        pass


class Fruit(Product):
    def __init__(self, name, price, country):
        super().__init__()
        self.name = name
        self.price = price
        self.country = country

    def Show(self):
        print(f"Фрукт:")
        print(f"Название: {self.name}")
        print(f"Цена: {self.price} руб")
        print(f"Страна производитель: {self.country}")
        print("----------------------------------------")


class Juice(Product):
    def __init__(self, taste, price):
        super().__init__()
        self.taste = taste
        self.price = price

    def Show(self):
        print(f"Сок:")
        print(f"Вкус: {self.taste}")
        print(f"Цена: {self.price} руб")
        print("----------------------------------------")


class FileReader:
    def __init__(self):
        self.lines = []

    def ReadTheFile(self):
        with open("fruits.txt", 'r', encoding='utf-8') as f:
            for line in f.readlines():
                self.lines.append(line.strip())
        return self.lines



class ItemMaker:
    def __init__(self):
        self.items = []

    def str_to_obj(self, line):
        parts = line.split(';')
        item_type = parts[0].strip()

        iktem = None

        if item_type == "fruit":
            name = parts[1].strip().strip('"')
            price = int(parts[2].strip())
            country = parts[3].strip().strip('"')
            item = Fruit(name, price, country)
        else:
            taste = parts[1].strip().strip('"')
            price = int(parts[2].strip())
            item = Juice(taste, price)
        return item

    def ManageNewItems(self, lines):
        for line in lines:

            item = self.str_to_obj(line)
            self.items.append(item)
        return self.items


class ItemShower:
    def __init__(self, items):
        self.items = items

    def ShowNewItems(self):
        for item in self.items:
            item.Show()


file_reader = FileReader()
item_maker = ItemMaker()

lines = file_reader.ReadTheFile()

items = item_maker.ManageNewItems(lines)

shower = ItemShower(items)
shower.ShowNewItems()