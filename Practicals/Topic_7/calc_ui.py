class CalcUI:
    def get_number(self, prompt):
        while True:
            try:
                return float(input(prompt))
            except ValueError:
                print("Invalid number! Please try again.")

    def get_operation(self):
        while True:
            op = input("Enter operation (+, -, *, /) or 'exit': ").strip()
            if op in ["+", "-", "*", "/", "exit"]:
                return op
            print("Unknown operation! Please try again.")