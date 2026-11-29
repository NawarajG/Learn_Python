import ast
import operator

# Map AST node classes to safe, controlled dictionary functions
ALLOWED_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg  # Supports negative numbers like -5
}

def secure_eval(expression_str: str) -> float:
    """Safely evaluates a basic mathematical string expression using AST parsing."""
    # 1. Parse the string into an abstract syntax tree syntax node structure
    tree = ast.parse(expression_str.strip(), mode='eval')
    
    def _eval(node):
        # If the node is a plain constant number, return it directly
        if isinstance(node, ast.Constant):
            return node.value
            
        # If the node is a binary operation (e.g., 5 + 3)
        elif isinstance(node, ast.BinOp):
            left_val = _eval(node.left)
            right_val = _eval(node.right)
            
            # Check if the operator type is in our safe whitelist
            if type(node.op) in ALLOWED_OPERATORS:
                # Handle edge case check for division by zero
                if type(node.op) == ast.Div and right_val == 0:
                    raise ZeroDivisionError("Cannot divide a number by zero.")
                return ALLOWED_OPERATORS[type(node.op)](left_val, right_val)
                
        # If the node is a unary operation (e.g., -5)
        elif isinstance(node, ast.UnaryOp):
            operand_val = _eval(node.operand)
            if type(node.op) in ALLOWED_OPERATORS:
                return ALLOWED_OPERATORS[type(node.op)](operand_val)
                
        # Raise an error if any unlisted element (like functions or variable names) is detected
        raise ValueError(f"Unsupported or unsafe expression component: {ast.dump(node)}")

    return _eval(tree.body)

# ---- Test Execution ----
safe_expressions = [
    "2 + 3 * 4",
    "(50 - 10) / 2",
    "-5 * 2^3"
]

print("--- Safe Evaluation ---")
for expr in safe_expressions:
    # Pre-process '^' to '**' for standard power execution notation
    normalized = expr.replace('^', '**')
    print(f"'{expr}' = {secure_eval(normalized)}")

print("\n--- Attack Block Verification ---")
malicious_input = "__import__('os').system('rm -rf /')"
try:
    secure_eval(malicious_input)
except ValueError as e:
    print(f"Successfully Blocked Malicious Input! Reason: {e}")
