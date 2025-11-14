# Parent class (Abstraction)
class Vehicle:
    def start(self):
        pass
    
    def stop(self):
        pass

# Child class 1
class BMW(Vehicle):
    def start(self):
        return "BMW is starting with smooth ignition system."

    def stop(self):
        return "BMW has stopped with automatic brake assist."

# Child class 2
class Ferrari(Vehicle):
    def start(self):
        return "Ferrari is starting with high-performance engine roar."

    def stop(self):
        return "Ferrari has stopped using race-grade braking system."

# Polymorphism function
def show_vehicle_info(vehicle):
    print(vehicle.start())
    print(vehicle.stop())


# Creating objects
bmw_car = BMW()
ferrari_car = Ferrari()

# Using polymorphism
print("BMW Output:")
show_vehicle_info(bmw_car)

print("\nFerrari Output:")
show_vehicle_info(ferrari_car)
