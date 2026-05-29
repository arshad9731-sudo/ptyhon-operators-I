import math

def square_root_finder():
    print("🔢 Welcome to the Square Root Finder!")
    print("Type 'exit' anytime to quit.\n")

    while True:
        # Ask the user for input
        user_input = input("Enter a number: ")

        # Exit option
        if user_input.lower() == "exit":
            print("👋 Goodbye! Thanks for using Square Root Finder.")
            break

        # Validate input
        try:
            number = float(user_input)  # Convert to float
            if number < 0:
                print("❌ Cannot calculate square root of a negative number.\n")
            else:
                result = math.sqrt(number)
                print(f"✅ The square root of {number} is {result:.4f}\n")
        except ValueError:
            print("❌ Invalid input. Please enter a valid number.\n")

# Run the program
if __name__ == "__main__":
    square_root_finder()
