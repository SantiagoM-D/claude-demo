from fastapi import APIRouter
from models import User, UserCreate, UserUpdate
from utils import format_user_name, validate_age

router = APIRouter(prefix="/users", tags=["users"])

# Base de datos en memoria (para el demo)
USERS_DB: dict[int, dict] = {
    1: {"id": 1, "name": "Ana García", "email": "ana@example.com", "age": 28, "status": "active"},
    2: {"id": 2, "name": "Carlos López", "email": "carlos@example.com", "age": 35, "status": "active"},
    3: {"id": 3, "name": "María Torres", "email": "maria@example.com", "age": 22, "status": "inactive"},
}
next_id = 4


@router.get("/", response_model=list[User])
def list_users():
    return list(USERS_DB.values())


@router.get("/{user_id}", response_model=User)
def get_user(user_id: int):
    # BUG: KeyError no manejado — devuelve 500 si el usuario no existe
    # Debería usar: if user_id not in USERS_DB: raise HTTPException(404)
    return USERS_DB[user_id]


@router.post("/", response_model=User, status_code=201)
def create_user(user: UserCreate):
    global next_id

    # BUG: no valida si el email ya existe (permite duplicados)
    if not validate_age(user.age):
        from fastapi import HTTPException
        raise HTTPException(status_code=400, detail="Age must be non-negative")

    formatted_name = format_user_name(user.name)
    new_user = {
        "id": next_id,
        "name": formatted_name,
        "email": user.email,
        "age": user.age,
        "status": "active",
    }
    USERS_DB[next_id] = new_user
    next_id += 1
    return new_user


@router.patch("/{user_id}/status", response_model=User)
def update_user_status(user_id: int, update: UserUpdate):
    # BUG: mismo problema — KeyError si user_id no existe
    # BUG: no valida que update.status sea "active" o "inactive"
    user = USERS_DB[user_id]
    user["status"] = update.status
    return user


@router.delete("/{user_id}")
def delete_user(user_id: int):
    # BUG: KeyError si user_id no existe
    del USERS_DB[user_id]
    return {"message": "deleted"}
