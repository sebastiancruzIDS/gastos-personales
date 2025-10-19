# Gestor de Gastos Personales (Flask + MySQL + Docker)

MVP para registrar, listar y eliminar gastos con cálculo de total. Incluye API REST y vista HTML.

## Requisitos
- Docker y Docker Compose (para ejecución con MySQL)
- Python 3.11+ (opcional para ejecución local sin contenedores)

## Ejecución rápida con Docker
```bash
docker compose up --build
```
App: http://localhost:5000

## Variables
- `DATABASE_URL` (ej. `mysql+pymysql://gastos:gastos123@db:3306/gastosdb`)
- `SECRET_KEY`

## Desarrollo local (sin Docker)
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
export DATABASE_URL='sqlite:///gastos.db'  # o tu cadena MySQL
flask --app run.py --debug run
```

## Pruebas
```bash
pytest -q
```

## Endpoints API
- `GET /api/gastos` lista gastos
- `POST /api/gastos` crea gasto: `{ "descripcion": "...", "monto": 100.0 }`
- `DELETE /api/gastos/<id>` elimina
- `GET /api/total` total acumulado
