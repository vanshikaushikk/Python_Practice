class Calculator:
    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2

    def add(self):
        sum = self.num1 + self.num2
        return sum
    def sub(self):
        sub = self.num1 - self.num2
        return sub
    def mul(self):
        mul = self.num1 * self.num2
        return mul
    def div(self):
        div = self.num1 / self.num2
        return div

c1 = Calculator(10,5)        
print(c1.add())
print(c1.sub())
print(c1.mul())
print(c1.div())

        