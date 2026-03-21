import sys
import os
import pytest
from httpx import AsyncClient, ASGITransport

# Agregar el directorio padre al path para los imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app


@pytest.fixture
async def client():
    async with AsyncClient(
        transport=ASGITransport(app=app), base_url="http://test"
    ) as ac:
        yield ac


# ---- Tests que pasan ----

@pytest.mark.asyncio
async def test_root(client):
    response = await client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()


@pytest.mark.asyncio
async def test_list_users(client):
    response = await client.get("/users/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0


@pytest.mark.asyncio
async def test_get_existing_user(client):
    response = await client.get("/users/1")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert "name" in data
    assert "email" in data


@pytest.mark.asyncio
async def test_calc_addition(client):
    response = await client.get("/calc/?operation=add&a=3&b=4")
    assert response.status_code == 200
    assert response.json()["result"] == 7.0


# ---- Tests que FALLAN (bugs a corregir) ----

@pytest.mark.asyncio
async def test_get_nonexistent_user_returns_404(client):
    # BUG: actualmente devuelve 500 (KeyError), debería ser 404
    response = await client.get("/users/9999")
    assert response.status_code == 404  # FALLA — devuelve 500


@pytest.mark.asyncio
async def test_calc_division_by_zero_returns_error(client):
    # BUG: actualmente lanza ZeroDivisionError (500), debería ser 400 o 422
    response = await client.get("/calc/?operation=divide&a=10&b=0")
    assert response.status_code == 422  # FALLA — lanza 500


@pytest.mark.asyncio
async def test_calc_invalid_operation_returns_error(client):
    # BUG: operación inválida devuelve None en result, causando error críptico
    response = await client.get("/calc/?operation=modulo&a=10&b=3")
    assert response.status_code == 400  # FALLA


@pytest.mark.asyncio
async def test_delete_nonexistent_user_returns_404(client):
    # BUG: KeyError — debería ser 404
    response = await client.delete("/users/9999")
    assert response.status_code == 404  # FALLA — devuelve 500


# ---- TODO: tests por escribir (ejercicio) ----

# TODO: test_create_user_success
# TODO: test_create_user_duplicate_email_returns_409
# TODO: test_create_user_invalid_age_returns_400
# TODO: test_update_user_status_success
# TODO: test_update_user_status_invalid_value_returns_422
# TODO: test_calc_subtraction
# TODO: test_calc_multiplication
# TODO: test_calc_division
