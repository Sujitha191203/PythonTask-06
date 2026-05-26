# Problem 3 : Vehicle Rental

class Vehicle:
    def __init__(self, model, rental_rate):
        self.model = model
        self.rental_rate = rental_rate

    def calculate_rental(self, days):
        return self.rental_rate * days


class Car(Vehicle):
    def __init__(self, model, rental_rate, seats):
        super().__init__(model, rental_rate)
        self.seats = seats

    def calculate_rental(self, days):
        return self.rental_rate * days + 500


class Bike(Vehicle):
    def __init__(self, model, rental_rate, bike_type):
        super().__init__(model, rental_rate)
        self.bike_type = bike_type

    def calculate_rental(self, days):
        return self.rental_rate * days


class Truck(Vehicle):
    def __init__(self, model, rental_rate, load_capacity):
        super().__init__(model, rental_rate)
        self.load_capacity = load_capacity

    def calculate_rental(self, days):
        return self.rental_rate * days + 1000


car = Car("Honda City", 2000, 5)
bike = Bike("Royal Enfield", 800, "Sports")
truck = Truck("Tata Truck", 5000, 10)

print("Car Rental:", car.calculate_rental(3))
print("Bike Rental:", bike.calculate_rental(3))
print("Truck Rental:", truck.calculate_rental(3))