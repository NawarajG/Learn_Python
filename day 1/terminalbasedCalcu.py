# Build a terminal-based basic calculator supporting +, -, *, /.
def add(x: float, y: float) -> float: return x + y
def subtract(x: float, y: float) -> float: return x - y
def multiply(x: float, y: float) -> float: return x * y
def divide(x: float, y: float) -> float:
    if y == 0:
        raise ZeroDivisionError("Math Error: Cannot divide a number by zero.")
    return x / y

def run_calculator():
    print("=== Terminal Math Calculator ===")
    print("Supported Operations: +, -, *, /")
    print("Type 'exit' at any time to close the calculator.\n")
    
    # Map symbols to their corresponding functions for clean execution lookup
    operations = {
        '+': add,
        '-': subtract,
        '*': multiply,
        '/': divide
    }
    
    while True:
        try:
            # 1. Take operator input
            op = input("Enter operator (+, -, *, /): ").strip()
            
            if op.lower() == 'exit':
                print("Closing calculator. Goodbye!")
                break
                
            if op not in operations:
                print("Error: Unsupported operator! Please try again.")
                continue
            
            # 2. Take numeric inputs
            num1_input = input("Enter first number: ").strip()
            if num1_input.lower() == 'exit': break
            num1 = float(num1_input)
            
            num2_input = input("Enter second number: ").strip()
            if num2_input.lower() == 'exit': break
            num2 = float(num2_input)
            
            # 3. Calculate and display result dynamically
            calc_function = operations[op]
            result = calc_function(num1, num2)
            
            # Clean floating point representation if the answer is a whole number
            if result.is_integer():
                print(f"Result: {num1} {op} {num2} = {int(result)}\n")
            else:
                print(f"Result: {num1} {op} {num2} = {result:.4f}\n")
                
        except ValueError:
            print("Error: Invalid numeric input! Please enter real numbers.\n")
        except ZeroDivisionError as e:
            print(f"{e}\n")

if __name__ == "__main__":
    run_calculator()
