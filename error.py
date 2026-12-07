n = 1
def f():
    global n
    n += 1
f()
print(n)

y = 5
def f():
    y = 5
f()
print(y)


def outer():
    z = 5
    def inner():
        nonlocal z 
        z += 10

    inner()
    print(z)

outer()


def f():
    global a
    print(a)

a = 5
f()