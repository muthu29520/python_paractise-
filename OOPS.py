# class Homepage:
#     a=25
#     def m1(self):
#         print("Muthulakshmi")

# obj=Homepage()
# obj.m1()
# print(obj.a)

# class car:
#     wheels=4
#     def __init__(self,brand,model):
#         self.brand=brand
#         self.model=model
    
#     def display_info(self):
#         print(f"{self.brand} {self.model} has {self.wheels} wheels")

# car1=car("tata","nexon")
# car1.display_info()

# Inheritance

# class A:
#     a=14

# class B:
#     b=63

# class C(A,B):
#     c=56

# obj=C()
# print(obj.c)


# Polymorphism 

class cat:
    def speak(self):
        print("Meow")
    
class dog:
    def speak(self):
        print("woof")

a=[cat(),dog()]
a[1].speak()



