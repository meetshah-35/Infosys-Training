# class Car:
#     def __init__(self,brand,color):    #run automatically when you create an object
#         self.brand = brand
#         self.color = color

#     def describe(self):
#         print(self.color, self.brand)

# car1 = Car("Toyota","red")
# car2 = Car("Honda", "blue")
# car1.describe()
# car2.describe()
# print(car2.color) 

# Create object "tarzan" of human class and display it's information using display_info() function.
# class Human:
#     def __init__(self, name, age, address):
#         self.name = name 
#         self.age = age
#         self.address = address

#     def display_info(self):
#         print(f"Name: {self.name}")
#         print(f"Age: {self.age}")
#         print(f"Address: {self.address}")

# tarzan = Human("Tarzan", 21, "Jaipur")

# tarzan.display_info()


# #Using the "del" keyword the "address" property of the "tarzan".
# class Human:

#     def __init__(self, name, age, address):
#         self.name = name
#         self.age = age
#         self.address = address

# tarzan = Human("Tarzan", 21, "Jaipur")

# print(hasattr(tarzan, "name"))
# print(hasattr(tarzan, "age"))
# print(hasattr(tarzan, "address"))
# print(hasattr(tarzan, "salary"))


#Let's create a class with the properties. model, brand, fuel_type, and price. And also add two methods: 
#one to display the car's details and another to calculate the price after applying a discount.
class Car:
    # Constructor
    def __init__(self, model, brand, fuel_type, price):
        self.model = model
        self.brand = brand
        self.fuel_type = fuel_type
        self.price = price

    # Method to display car details
    def display_details(self):
        print("Car Details:")
        print("Model:", self.model)
        print("Brand:", self.brand)
        print("Fuel Type:", self.fuel_type)
        print("Price: ₹", self.price)

    # Method to calculate discounted price
    def calculate_discount(self, discount):
        discounted_price = self.price - (self.price * discount / 100)
        print("Discount:", discount, "%")
        print("Final Price: ₹", discounted_price)


# Creating an object
car1 = Car("Thar", "Mahindra", "Diesel", 1500000)

# Calling methods
car1.display_details()

print("-------------------")

car1.calculate_discount(10)

#Inheritance

#1. Single Inheritance
class Parent:
    def display(self):
        print("This is Parent Class")

class Child(Parent):
    def show(self):
        print("This is Child Class")

obj = Child()
obj.display()
obj.show()

#2. Multiple Inheritance
class Father:
    def father(self):
        print("Father Class")

class Mother:
    def mother(self):
        print("Mother Class")

class Child(Father, Mother):
    def child(self):
        print("Child Class")

obj = Child()
obj.father()
obj.mother()
obj.child()

#Multilevel Inheritance
class Grandfather:
    def grand(self):
        print("Grandfather Class")

class Father(Grandfather):
    def father(self):
        print("Father Class")

class Child(Father):
    def child(self):
        print("Child Class")

obj = Child()
obj.grand()
obj.father()
obj.child()

#4. Hierachiral Inheritance 
class Parent:
    def display(self):
        print("Parent Class")

class Child1(Parent):
    def show1(self):
        print("Child 1")

class Child2(Parent):
    def show2(self):
        print("Child 2")

obj1 = Child1()
obj1.display()
obj1.show1()

obj2 = Child2()
obj2.display()
obj2.show2()

#5. Hybrid Inheritance 
class A:
    def show(self):
        print("Class A")

class B(A):
    pass

class C(A):
    pass

class D(B, C):
    pass

obj = D()
obj.show()