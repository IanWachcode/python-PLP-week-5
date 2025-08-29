class Iphone:
    def __init__(self, brand, model, storage, color):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.color = color
  
  
    def call(self, number):
        print(f"{self.brand} {self.model} {self.color},{self.storage} is calling {number} 📞")
        
phone1 = Iphone("Iphone16", "ProMax", "256gb", "Lightblue")
phone1.call("0724450377")