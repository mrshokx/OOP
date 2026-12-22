class Flight:
    def __init__(self, flight_number, destination, capacity):
        self.flight_number=flight_number
        self.destination=destination
        self.capacity=capacity
        self.passengers=[]
    def add_passenger(self, name, seat):
        if len(self.passengers) >= self.capacity:
            print("Reysda joy qolmadi")
            return
        self.passengers.append((name, seat))
    def remove_passenger(self, name):
        if name in self.passengers:
            self.passengers.remove()
            return
        print("Yolovchi o'chirildi")
    def get_passenger_count(self):
        n=len(self.passengers)
        return f"Jami yo'lovchilar: {n}"
    def __str__(self):
        return f"Reys nomeri: {self.flight_number} | Borish: {self.destination} | Sig'imi: {self.capacity}"

reys = Flight(flight_number="HY123", destination="London", capacity=150)

reys.add_passenger("Ali Karimov", "12A")
reys.add_passenger("Vali Usmonov", "12B")
reys.get_passenger_count()
reys.remove_passenger("Vali Usmonov")
print(reys)
