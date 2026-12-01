import logging
import functions
import operations

logging.basicConfig(
    filename="calc.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)


class p53:
    def run_calculator(self):
        while True:
            op = operations.get_operation()
            if op == "exit":
                logging.info("User exited the calculator")
                print("Calculator closed. Goodbye!")
                break

            a = operations.get_number("Enter first number (a): ")
            b = operations.get_number("Enter second number (b): ")

            result = None
            if op == "+":
                result = functions.plus(a, b)
            elif op == "-":
                result = functions.minus(a, b)
            elif op == "*":
                result = functions.multiply(a, b)
            elif op == "/":
                result = functions.divide(a, b)

            print("Result:", result)

            log_text = f"Input a={a}, b={b} | Operation: '{op}' | Result: {result}"
            logging.info(log_text)


calc_app = p53()
calc_app.run_calculator()