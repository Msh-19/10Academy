import ast
import operator

def calculate(expression: str):
    """
    Safely evaluates a mathematical expression string using the ast module.
    
    Args:
        expression (str): The mathematical expression to evaluate.
        
    Returns:
        float or int: The result of the evaluation.
        
    Raises:
        ValueError: If the expression is invalid or contains unsafe operations.
        ZeroDivisionError: If division by zero is attempted.
    """
    # Allowed operators
    operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.USub: operator.neg,
        ast.UAdd: operator.pos,
    }

    def _eval(node):
        if isinstance(node, ast.Constant):
            if isinstance(node.value, (int, float)):
                return node.value
            raise ValueError(f"Unsupported type: {type(node.value)}")
        elif isinstance(node, ast.BinOp):
            left = _eval(node.left)
            right = _eval(node.right)
            op_type = type(node.op)
            if op_type in operators:
                return operators[op_type](left, right)
            raise ValueError(f"Unsupported operator: {op_type}")
        elif isinstance(node, ast.UnaryOp):
            operand = _eval(node.operand)
            op_type = type(node.op)
            if op_type in operators:
                return operators[op_type](operand)
            raise ValueError(f"Unsupported operator: {op_type}")
        else:
            raise ValueError("Unsupported expression")

    try:
        if not expression.strip():
             return 0
        node = ast.parse(expression, mode='eval')
        return _eval(node.body)
    except (SyntaxError, ValueError) as e:
        raise ValueError(f"Invalid expression: {expression}") from e

def calculator():
    print("Simple Calculator")
    print("Enter expressions like: 2 + 3, 4 * 5, 10 / 2, 7 - 1")
    print("Type 'exit' or 'quit' to quit.")

    while True:
        try:
            expr = input(">>> ").strip()
        except (EOFError, KeyboardInterrupt):
             print("\nGoodbye!")
             break
             
        if expr.lower() in ('exit', 'quit'):
            print("Goodbye!")
            break
        
        if not expr:
            continue

        try:
            # Evaluate the arithmetic expression safely
            result = calculate(expr)
            print("Result:", result)
        except ZeroDivisionError:
            print("Error: Division by zero.")
        except ValueError:
            print("Error: Invalid expression or unsafe input.")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    calculator()