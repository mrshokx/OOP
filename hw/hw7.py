class ShoppingCart:
    def __init__(self):
        self.items=[]
    def add_item(self, product, quantity):
        self.items.append((product, quantity))
    def revome_item(self, product):
        for item in self.items:
            if item[0]==product:
                self.items.remove(item)
                return
        print("BUnday mahsulot toplimadi")
    def view_cart(self):
        print(f"Savatchadagi mahsulotlar: {self.items}")
    def checkout(self, prices):
        total=0
        for product, quantity in self.items:
            total+=prices[product]*quantity
        print(f"Umimiy summa: {total} so'm")
        return total

savatcha = ShoppingCart()

savatcha.add_item("Olma", 3)
savatcha.add_item("Banan", 2)

savatcha.view_cart()

narxlar = {"Olma": 5000, "Banan": 7000}
savatcha.checkout(narxlar)