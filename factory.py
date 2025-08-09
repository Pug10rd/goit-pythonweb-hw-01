from abc import ABC, abstractmethod

class Vehicle(ABC):
    def __init__(self, make, model):
        self.make = make
        self.model = model

    @abstractmethod
    def start_engine(self):
        pass

class Car(Vehicle):
    def __init__(self, make, model):
        super().__init__(make, model)

    def start_engine(self):
        print(f"Starting engine of {self.make} {self.model}.")

class Motorcycle(Vehicle):
    def __init__(self, make, model):
        super().__init__(make, model)

    def start_engine(self):
        print(f"Starting engine of {self.make} {self.model}.")

class VehicleFactory(ABC):
    @abstractmethod
    def create_car(self, make, model):
        pass

    @abstractmethod
    def create_motorcycle(self, make, model):
        pass
    
class USVehicleFactory(VehicleFactory):
    def create_car(self, make, model) -> Car:
        return Car(make, f'{model} (US Spec)')

    def create_motorcycle(self, make, model) -> Motorcycle:
        return Motorcycle(make, f'{model} (US Spec)')



class EUVehicleFactory(VehicleFactory):
    def create_car(self, make, model) -> Car:
        return Car(make, f'{model} (EU Spec)')

    def create_motorcycle(self, make, model) -> Motorcycle:
        return Motorcycle(make, f'{model} (EU Spec)')

# Використання
vehicle1 = USVehicleFactory().create_car("Ford", "Mustang")
vehicle1.start_engine()

vehicle2 = EUVehicleFactory().create_motorcycle("Harley-Davidson", "Sportster")
vehicle2.start_engine()

