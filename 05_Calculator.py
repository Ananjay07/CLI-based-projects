class Calculator:
    def __init__(self):
        self.history = []

    def add(self, a, b):
        res = a + b
        self.history.append(f"{a} + {b} = {res}")
        return res

    def subtract(self, a, b):
        res = a - b
        self.history.append(f"{a} - {b} = {res}")
        return res

    def multiply(self, a, b):
        res = a * b
        self.history.append(f"{a} * {b} = {res}")
        return res

    def divide(self, a, b):
        if b == 0:
            return "Error: Division by zero"
        res = a / b
        self.history.append(f"{a} / {b} = {res}")
        return res

    def show_history(self):
        if not self.history:
            print("\n[History is empty]")
        else:
            print("\n--- Calculation History ---")
            for entry in self.history:
                print(entry)
            print("--------------------------")

# --- Interactive Loop ---
calc = Calculator()

while True:
    print("\nCommands: [Number] to start | [h] History | [q] Quit")
    user_input = input("Enter first number or command: ").lower()

    if user_input == 'q':
        print("Goodbye!")
        break
    elif user_input == 'h':
        calc.show_history()
        continue # Goes back to the start of the loop
    
    try:
        # Step 1: Process first number
        num1 = float(user_input)

        # Step 2: Get operator
        op = input("Enter operator (+, -, *, /): ")

        # Step 3: Get second number
        num2 = float(input("Enter second number: "))

        # Step 4: Calculate and show result
        if op == '+':
            print("Result:", calc.add(num1, num2))
        elif op == '-':
            print("Result:", calc.subtract(num1, num2))
        elif op == '*':
            print("Result:", calc.multiply(num1, num2))
        elif op == '/':
            print("Result:", calc.divide(num1, num2))
        else:
            print("Invalid operator!")

    except ValueError:
        print("Invalid input. Please enter a number, 'h', or 'q'.")