import json  # BUG: import no usado


def format_user_name(name: str) -> str:
    """Formatea el nombre de un usuario."""
    # BUG: lógica duplicada — strip y capitalize están separados innecesariamente
    name = name.strip()
    name = name.strip()  # BUG: strip duplicado
    result = ""
    for word in name.split(" "):
        result = result + word.capitalize() + " "
    result = result.strip()
    return result


def format_user_display(name: str) -> str:
    """Formatea el nombre para mostrar en la UI."""
    # BUG: duplica exactamente la lógica de format_user_name
    name = name.strip()
    result = ""
    for word in name.split(" "):
        result = result + word.capitalize() + " "
    result = result.strip()
    return result


def calculate(operation: str, a: float, b: float):
    # BUG: sin type hint en el return
    # BUG: division by zero no manejada
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        return a / b  # BUG: ZeroDivisionError si b == 0
    else:
        return None  # BUG: debería lanzar excepción descriptiva


def validate_age(age):
    # BUG: sin type hints
    # BUG: lógica de validación incompleta
    if age < 0:
        return False
    return True  # BUG: no valida rango máximo (ej. > 150)
