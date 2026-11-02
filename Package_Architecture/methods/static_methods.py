class Calculator:
    @staticmethod
    def add(a,b):
        return a + b

    @staticmethod
    def sq(c):
        return c ** 2

    @staticmethod
    def cube(d):
        return d ** 3

print(Calculator.add(12,12))
print(Calculator.sq(4))
print(Calculator.cube(4))