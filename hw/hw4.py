class HotelRoom:
    def __init__(self, room_number, room_type, price_per_night):
        self.room_number=room_number
        self.room_type=room_type
        self.price_per_night=price_per_night
        self.is_available=False
    def book(self):
        if self.is_available==False:
            self.is_available=True
            print("Xona band qilindi")
    def checkout(self):
        if self.is_available:
            self.is_available=False
            print("Xona boshatildi")
    def get_info(self):
        holat = "Band" if self.is_available else "Bosh"
        return f"""Xona {self.room_number} | Turi: {self.room_type} | Narxi: {self.price_per_night} so'm | Xolat: {holat}"""

xona = HotelRoom(room_number=101, room_type="Deluxe", price_per_night=250000)
xona.book()
print(xona.get_info())
xona.checkout()
