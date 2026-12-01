import random
import requests


class p53:
    def game(self):
        choices = ["stone", "scissor", "paper"]
        user_choice = input("Enter choice (stone, scissor, paper): ").strip().lower()

        if user_choice not in choices:
            print("Invalid choice! Please choose stone, scissor, or paper.")
            return

        computer_choice = random.choice(choices)
        print("Computer choice:", computer_choice)

        if user_choice == computer_choice:
            print("It is a tie!")
        elif (user_choice == "stone" and computer_choice == "scissor") or \
             (user_choice == "scissor" and computer_choice == "paper") or \
             (user_choice == "paper" and computer_choice == "stone"):
            print("You win!")
        else:
            print("Computer wins!")

    def currency_converter(self):
        currency = input("Enter currency (USD, EUR, PLN): ").strip().upper()
        if currency not in ["USD", "EUR", "PLN"]:
            print("Error: Only USD, EUR, and PLN are supported.")
            return

        try:
            amount = float(input("Enter amount: "))
        except ValueError:
            print("Error: Invalid amount entered.")
            return

        url = f"https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?valcode={currency}&json"
        response = requests.get(url)
        data = response.json()

        rate = data[0]["rate"]
        uah_amount = amount * rate

        print(f"Exchange rate: 1 {currency} = {rate} UAH")
        print(f"Total: {round(uah_amount, 2)} UAH")


app = p53()

print("--- Task 1: Game ---")
app.game()

print("\n--- Task 2: Currency Converter ---")
app.currency_converter()