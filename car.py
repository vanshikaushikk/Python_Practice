class Car:
    def __init__(self, type):
        self.type = type

    @staticmethod
    def Start():
        print("Car has started")

    @staticmethod
    def Stop():
        print("Car has stopped")

class Toyota(Car):
    def __init__(self, name, type):
        self.name = name
        super().__init__(type)

Car = Toyota('mercedes', 'electrical')
print(Car.type)  
Car.Stop()                      