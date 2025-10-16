class Test:
    def m1(self):
        a = 1000
        print(a)

    def m2(self):
        b = 2000
        # 'a' is not accessible here because it's local to m1,
        # so you can't print(a) directly here.
        print(b)

# Creating an instance and calling methods
t = Test()
t.m1()  # prints 1000
t.m2()  # prints 2000
