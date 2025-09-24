import math

def safe_eval(expr, allowed_names=None):
    """
    Safely evaluate a math expression with restricted functions.
    Supports basic operators and math functions/constants.
    """
    if allowed_names is None:
        allowed_names = {}

    # Always include common constants
    allowed_names.update({
        "pi": math.pi,
        "e": math.e,
    })

    try:
        code = compile(expr, "<string>", "eval")
    except Exception as e:
        raise ValueError(f"Invalid expression: {e}")

    # Check that all referenced names are allowed
    for name in code.co_names:
        if name not in allowed_names:
            raise NameError(f"Use of '{name}' not allowed")

    try:
        return eval(code, {"__builtins__": {}}, allowed_names)
    except Exception as e:
        raise ValueError(f"Math error: {e}")
