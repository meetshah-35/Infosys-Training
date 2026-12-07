# L – Local
# E – Enclosing
# G – Global
# B – Built-in
#Local Variables -- created inside a funx. & only be used inside that funx
def demo():
    x = 10
    print(x)

demo()

#Global Variables -- created outside all func. whole program can read it
x = 30

def demo():
    print(x)

demo()

count = 0 
def add():
    global count
    count = count + 1

add()
add()
print(count)

#Global Keyword 
x = 10

def demo():
    global x
    x = 20
    print("Inside function:", x)

demo()
print("Outside function:", x)


#Nested Functions
def outer():
    msg = "all from outer"
    def inner():
        print(msg)
    inner()

outer()  

#Non - Local Keyword
def outer():
    x = 10

    def inner():
        nonlocal x
        x = 20
        print("Inner:", x)

    inner()
    print("Outer:", x)

outer()

#LEGB in Action 