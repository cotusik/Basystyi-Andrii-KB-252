import functions
import operations


class p53:
    def run_calculator(self):
        while True:
            op = operations.get_operation()
            if op == "exit":
                print("Calculator closed. Goodbye!")
                break

            a = operations.get_number("Enter first number (a): ")
            b = operations.get_number("Enter second number (b): ")

            if op == "+":
                print("Result:", functions.plus(a, b))
            elif op == "-":
                print("Result:", functions.minus(a, b))
            elif op == "*":
                print("Result:", functions.multiply(a, b))
            elif op == "/":
                print("Result:", functions.divide(a, b))


calc_app = p53()
calc_app.run_calculator()