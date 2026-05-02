def calculator(expression: str) -> dict:
    """
    Evaluates a mathematical expression and returns the result.
    Use this for arithmetic, algebra results, percentages, and any numeric calculation.

    Args:
        expression: A valid Python math expression as a string. 
                    Examples: "2 + 2", "3 * (4 + 5)", "100 / 4", "2 ** 8"

    Returns:
        A dictionary with the result or an error message.
    """
    try:
        # Restrict to safe math evaluation only
        allowed_names = {"__builtins__": {}}
        import math
        allowed_names.update(vars(math))
        result = eval(expression, allowed_names)  # noqa: S307
        return {"result": result, "expression": expression}
    except ZeroDivisionError:
        return {"error": "Division by zero is not allowed."}
    except Exception as e:
        return {"error": f"Could not evaluate expression: {str(e)}"}
