class Vehicle:
    def __init__(self, capacity):
        self.capacity = capacity

    def fare(self):
        return self.capacity * 100


class Bus(Vehicle):
    def fare(self):
        base = super().fare()
        return base + base * 0.10


bus = Bus(50)
print(bus.fare())