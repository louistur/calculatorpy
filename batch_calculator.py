"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, subtract, multiply, divide

def process_calculation(operation, a_text, b_text):

    status = "OK"
    result = ""
    error_code = ""

    try:
        float(a_text)
        float(b_text)
    except ValueError:
        status = "ERROR"
        error_code = "INVALID_NUMBER"
        return (status, "", error_code)

    if operation.strip() == "add":
        result = add(a_text, b_text)
        return (status, result, error_code)
    
    elif operation.strip() == "subtract":
        result = subtract(a_text, b_text)
        return (status, result, error_code)
    
    elif operation.strip() == "multiply":
        result = multiply(a_text, b_text)
        return (status, result, error_code)
    
    elif operation.strip() == "divide":
        if b_text == "0":
            status = "ERROR"
            error_code = "DIVISION_BY_ZERO"
            return(status, "", error_code)
        result = divide(a_text, b_text)
        return (status, result, error_code)
    
    else:
        status = "ERROR"
        error_code = "UNKNOWN_OPERATION"
        return (status, "", error_code)

    
    
    """Return (status, result, error_code) for one calculation.

    Inputs are strings. Trim whitespace and use the four imported lab functions.
    Success: ("OK", numeric_result, "").
    The error_code is empty on success because there is no error to report.
    Error: ("ERROR", "", error_code).

    Check errors in order: UNKNOWN_OPERATION, INVALID_NUMBER, DIVISION_BY_ZERO.
    See the brief for the full contract. You may add small helper functions.
    """
    raise NotImplementedError("Complete process_calculation for the coursework")
