#1. Question answer
# Parent class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def power_on(self):
        print(f"{self.brand} {self.model} is powering on...")

    def power_off(self):
        print(f"{self.brand} {self.model} is shutting down...")


# Child class (Smartphone inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)  # Call parent constructor
        self.storage = storage
        self.battery = battery
        self.__secret_pin = "1234"  # Encapsulation (private attribute)
    
    def call(self, number):
        print(f"📞 Calling {number} from {self.brand} {self.model}...")
    
    def charge(self):
        self.battery = 100
        print(f"{self.brand} {self.model} is now fully charged 🔋")
    
    # Encapsulation example: Access private data through a method
    def unlock(self, pin):
        if pin == self.__secret_pin:
            print("🔓 Phone unlocked successfully!")
        else:
            print("❌ Wrong PIN! Phone remains locked.")


# Example usage
phone1 = Smartphone("Apple", "iPhone 15", "256GB", 85)
phone1.power_on()
phone1.call("123-456-789")
phone1.charge()
phone1.unlock("1234")  # Correct PIN
phone1.unlock("0000")  # Wrong PIN



#2. Question two Asnwers
class Car:
    def move(self):
        print("🚗 The car is driving on the road.")

class Plane:
    def move(self):
        print("✈️ The plane is flying in the sky.")

class Boat:
    def move(self):
        print("🚤 The boat is sailing on the water.")

# Polymorphism in action
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()
