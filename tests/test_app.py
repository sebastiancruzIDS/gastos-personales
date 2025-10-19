import pytest
import sys
import os

# Añadir el path raíz del proyecto
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from gastos_app import create_app, db
from gastos_app.models import Expense

# Agrega el directorio raíz al path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from gastos_app import create_app, db
from gastos_app.models import Expense


@pytest.fixture
def client():
    # Crea una app Flask en modo prueba con base de datos en memoria
    app = create_app({"TESTING": True, "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:"})
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
        yield client

def test_agregar_gasto_exitoso(client):
    response = client.post("/agregar", data={"descripcion": "Café", "monto": "45.50"})
    assert response.status_code == 302  # Redirección exitosa (después de agregar)

def test_agregar_gasto_sin_datos(client):
    response = client.post("/agregar", data={"descripcion": "", "monto": ""})
    # Redirección por flash (código 302)
    assert response.status_code == 302

def test_agregar_gasto_monto_invalido(client):
    response = client.post("/agregar", data={"descripcion": "Taxi", "monto": "abc"})
    # Redirección por flash (código 302)
    assert response.status_code == 302
