class Order:
    def __init__(self, id, customer_name):
        self.id = id
        self.customer_name = customer_name
        self.items = []           
        self.total_price = 0.0

    def add_item(self, product, price, quantity):
        self.items.append((product, price, quantity))
        self.calculate_total()

    def remove_item(self, product):
        for item in self.items:
            if item[0] == product:
                self.items.remove(item)
                self.calculate_total()
                return
        print("Bunday mahsulot topilmadi")

    def calculate_total(self):
        total = 0
        for product, price, quantity in self.items:
            total += price * quantity
        self.total_price = total
        return total

    def __str__(self):
        return (f"Buyurtma #{self.id} | Xaridor: {self.customer_name} | "
                f"Jami: {self.total_price:.0f} so'm")


buyurtma = Order(id=1, customer_name="Javohir Karimov")

buyurtma.add_item("Olma", 5000, 3)
buyurtma.add_item("Banan", 7000, 2)

print(buyurtma.calculate_total())  

buyurtma.remove_item("Banan")

print(buyurtma)