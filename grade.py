# Simple addition of two numbers with input validation

def get_number(prompt):
    while True:
        s = input(prompt).strip()
        try:
            return float(s)
        except ValueError:
            print("Invalid number, please try again.")

def main():
    a = get_number("Enter first number: ")
    b = get_number("Enter second number: ")
    total = a + b
    # print as int if both inputs were whole numbers
    if a.is_integer() and b.is_integer():
        print("Sum:", int(total))
    else:
        print("Sum:", total)

if __name__ == "__main__":
    main()
    