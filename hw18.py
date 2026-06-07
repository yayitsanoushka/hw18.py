class BMW:

    def __init__(self, brand):
        self.brand = brand

    def area(self):
        print("My brand is :", self.brand)

# class circle
class ferrari:

    def __init__(self, brand):
        self.brand = brand

    def area(self):
        print("My brand is :", self.brand)

vehicle = BMW
(5)
car = ferrari
# iterating through objects
for brand in (vehicle,car):
    brand.area()