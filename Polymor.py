class Vehicle:
    
    def move(self):
        print("Vehicle is Driving")
class Boat:

    def move(self):
        print("Sailing")
        
Vehicle = Vehicle()
Vehicle.move() 
Boat = Boat()
Boat.move()