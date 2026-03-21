from fastapi import APIRouter
from models import CalcResult
from utils import calculate

router = APIRouter(prefix="/calc", tags=["calc"])


@router.get("/", response_model=CalcResult)
def do_calculation(operation: str, a: float, b: float):
    # BUG: no valida que 'operation' sea un valor permitido
    # BUG: delega a utils.calculate que no maneja division by zero
    # BUG: si calculate devuelve None (operación inválida), falla con error críptico
    result = calculate(operation, a, b)

    return CalcResult(
        operation=operation,
        result=result,
        # BUG: expone información de debug en producción
        internal_debug_info=f"calculated {a} {operation} {b} = {result}"
    )
