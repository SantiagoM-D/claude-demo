from pydantic import BaseModel


# BUG: falta field validation — email sin validación, age sin rango
# BUG: status no tiene valores permitidos definidos
class User(BaseModel):
    id: int
    name: str
    email: str        # debería usar EmailStr de pydantic[email]
    age: int          # debería tener ge=0, le=150
    status: str       # debería ser Literal["active", "inactive"]


# BUG: sin type hint en el campo opcional
class UserCreate(BaseModel):
    name: str
    email: str
    age: int
    extra_data = None  # BUG: sin type hint, sin Field(default=None)


class UserUpdate(BaseModel):
    status: str


# BUG: response model mezcla campos internos con los que se exponen al cliente
class CalcResult(BaseModel):
    operation: str
    result: float
    internal_debug_info: str  # BUG: no debería exponerse en la API pública
