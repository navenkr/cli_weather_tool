import argparse

def main():
    parser = argparse.ArgumentParser(description="CLI calculator")
    parser.add_argument("operation", type=str, help="Operation to perform (add, subtract, multiply, divide)")
    print(parser)
    args = parser.parse_args()

    print(args)

    operation = args.operation
    print(f"Performing operation: {operation}")

    if operation == "add":
        print("Performing addition")
        print("Result: 5 + 3 = 8")
    elif operation == "subtract":
        print("Performing subtraction")
        print("Result: 5 - 3 = 2")  
    elif operation == "multiply":
        print("Performing multiplication")
        print("Result: 5 * 3 = 15")
    elif operation == "divide":
        print("Performing division")
        print("Result: 5 / 3 = 1.6667")

if __name__ == "__main__":
    main()