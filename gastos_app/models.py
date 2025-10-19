from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Numeric

db = SQLAlchemy()

class Expense(db.Model):
    __tablename__ = "gastos"
    id = db.Column(db.Integer, primary_key=True)
    descripcion = db.Column(db.String(255), nullable=False)
    monto = db.Column(Numeric(10, 2), nullable=False)
    fecha = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "descripcion": self.descripcion,
            "monto": float(self.monto),
            "fecha": self.fecha.strftime("%Y-%m-%d"),
        }
