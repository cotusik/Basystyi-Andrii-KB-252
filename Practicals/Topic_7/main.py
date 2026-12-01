from calc_operations import Calculator
from calc_ui import CalcUI


class p53:
    def __init__(self):
        self.calc = Calculator()
        self.ui = CalcUI()

    def run(self):
        while True:
            op = self.ui.get_operation()
            if op == "exit":
                print("Calculator closed. Goodbye!")
                break

            a = self.ui.get_number("Enter first number (a): ")
            b = self.ui.get_number("Enter second number (b): ")

            if op == "+":
                print("Result:", self.calc.add(a, b))
            elif op == "-":
                print("Result:", self.calc.subtract(a, b))
            elif op == "*":
                print("Result:", self.calc.multiply(a, b))
            elif op == "/":
                print("Result:", self.calc.divide(a, b))


if __name__ == "__main__":
    app = p53()
    app.run()