class calculator:
    def __init__(self, a, b ):
        self.a = a
        self.b = b
        self.c = c
        self.d = d
    def add(self):
        return self.a + self.b + self.c + self.d
    def sub(self):
        return self.a - self.b - self.c - self.d
    def mul(self):
        return self.a * self.b

    def div(self):
        return self.a / self.b, self.a / self.c , self.a / self.d
    def mod(self):
        return self.a % self.b
    def pow(self):
        return self.a ** self.b
    def sqrt(self):
        return self.a ** 0.5


a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
c = int(input("Enter the third number: "))
d = int(input("Enter the fourth number: "))

calculator = calculator(a, b)
print("Addition value :",calculator.add())
print("______")
print("substraction value:",calculator.sub())
print("_________")
print("Multiplation value :",calculator.mul())
print("_______")
print("Division value :",calculator.div())
print("_______")
print("Modulus value :",calculator.mod())
print("_______")
print("Power value :",calculator.pow())
print("_______")
print("Square value :",calculator.sqrt())
print("_______")
