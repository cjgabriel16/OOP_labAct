print("--- 1. Single Inheritance ---")

class Instrument:
    def __init__(self, type):
        self.type = type

    def instrumentType(self):
        print(f"Instrument Type: {self.type}")

class Guitar(Instrument):
    def guitarInfo(self):
        #self.instrumentType()  # Inheriting method from Parent
        print(f"{self.type} can be used for strumming and picking.")

# Testing Single Inheritance
guitar = Guitar("Electric Guitar")
print("Instrument:", guitar.type)
guitar.guitarInfo()
print()
# ==========================================
# 2. MULTIPLE INHERITANCE
# ==========================================
print("--- 2. Multiple Inheritance ---")

class Device:
    def __init__(self, storage):
        self.storage = storage

    def devStorage(self):
        print(f"Devices with storage: {self.storage}GB has an high capacity.")

class Laptop:
    def __init__(self, ram):
        self.ram = ram

    def storesData(self):
        print(f"Laptop with high RAM: {self.ram}GB is advised for data storage.")

class Tablet(Device, Laptop):
    def __init__(self, storage, ram, displaySize):
        # Initialize both parents
        Device.__init__(self, storage)
        Laptop.__init__(self, ram)
        self.displaySize = displaySize

    def deviceInfo(self):
        print(f"Tablet Display Size: {self.displaySize} inches")
        print(f"Laptop RAM: {self.ram}GB") 
        print(f"Device Standard Storage: {self.storage}GB")

# Testing Multiple Inheritance
tablet = Tablet(512, 16, 10.5)
tablet.devStorage()
tablet.storesData()
tablet.deviceInfo()
print()
# ==========================================
# 3. MULTILEVEL INHERITANCE
# ==========================================
print("--- 3. Multilevel Inheritance ---")

class Employee:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"Employee's name is {self.name}.")


class Position(Employee):  # Inherits from Employee
    def __init__(self, name, position):
        super().__init__(name)
        self.position = position

    def emPosition(self):
        print(f"Employee's Position: {self.position}")


class Role(Position):  # Inherits from Position
    def __init__(self, name, position, role):
        super().__init__(name, position)
        self.role = role

    def roleDetails(self):
        self.introduce()   # from Employee
        self.emPosition()    # from Position
        print(f"{self.name} works as a {self.position}. His duty is to {self.role}.")

# Testing Multilevel Inheritance
emp = Role("Arckien", "Secretary", "records the minutes of the meeting")
emp.roleDetails()
print()
# ==========================================
# 4. HIERARCHICAL INHERITANCE
# ==========================================
print("--- 4. Hierarchical Inheritance ---")

class Student:
    def __init__(self, name):
        self.name = name

class President(Student):
    def officer(self): # Own method implementation
        print(f"{self.name} is a club President officer.")

class VicePres(Student):
    def officer(self): # Own method implementation
        print(f"{self.name} is a club Vice President officer.")

# Testing Hierarchical Inheritance
student1 = President("Rhayven")
student2 = VicePres("Christine")

student1.officer()
student2.officer()
print()
# ==========================================
# 5. HYBRID INHERITANCE
# ==========================================
print("--- 5. Hybrid Inheritance ---")
# Base class
class Instrument:
    def __init__(self, brand):
        self.brand = brand

    def showBrand(self):
        print(f"Instrument brand is {self.brand}")

# Single inheritance from Instrument
class Guitar(Instrument):
    def __init__(self, brand, strings):
        super().__init__(brand)
        self.strings = strings

    def tune(self):
        print(self.brand, "can be tuned.")

# Another base class
class ElectricFeature:
    def __init__(self, signal):
        self.signal = signal
    
    def signalType(self):
        print(f"Electric Guitar Signal Type is {self.signal}")
        
# Final class inherits from TWO classes (Hybrid)    
class ElectricGuitar(Guitar, ElectricFeature):
    def __init__(self, brand, strings, signal, bodyMaterial):
        Guitar.__init__(self, brand, strings)
        ElectricFeature.__init__(self, signal) 
        self.bodyMaterial = bodyMaterial

    def showDetails(self):
        self.showBrand()
        print(f"Strings: {self.strings}")
        print(f"The {self.brand} is out of {self.bodyMaterial} body material with {self.strings} strings.")

eg = ElectricGuitar("Fender", "Steel", "Active", "Wood")
eg.showDetails()
eg.tune()
eg.signalType()
print()