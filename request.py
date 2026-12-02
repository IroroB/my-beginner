def add(x, y):
    return x + y
def substract(x, y):
    return x - y
def multiply(x, y):
    return x * y 
def divide(x, y):
    return x / y 

def main():
    while True:
        bob = input("Enter first number (or q to quit): ").strip()
        if bob.lower() in ("q", "quit"):
            break
        try:
            x = float(bob)
        except ValueError:
            print("Enter a valid number.")
            continue
        operand = input("Enter an operand [+], [-], [*], [/]: ").strip()
        if operand.lower() in ("q", "quit"):
            break
        if operand not in {"+", "-", "*", "/"}:
            print("Enter a correct operand [+] [-] [*] [/].")
            continue
        try:
            y = float(input("Enter second number: "))
            if operand == "+":
                result = x + y
            elif operand == "-":
                result = x - y
            elif operand == "*":
                result = x * y
            else:
                result = x / y
        except ValueError:
            print("Enter valid number.")
            continue
        except ZeroDivisionError:
            print("Can't divide by zero.")
            continue

        print(f"Result {result:g}")

if __name__== "__main__":
    main()
    