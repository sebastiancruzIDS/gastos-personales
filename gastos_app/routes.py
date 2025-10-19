from flask import Blueprint, jsonify, request, render_template, redirect, url_for, flash
from .models import db, Expense
from sqlalchemy import func

bp = Blueprint("main", __name__)

# ---------- Vistas HTML ----------
@bp.route("/", methods=["GET"])
def index():
    gastos = Expense.query.order_by(Expense.fecha.desc()).all()
    total = db.session.query(func.coalesce(func.sum(Expense.monto), 0)).scalar() or 0
    return render_template("index.html", gastos=gastos, total=float(total))

@bp.route("/agregar", methods=["POST"])
def agregar():
    descripcion = request.form.get("descripcion", "").strip()
    monto = request.form.get("monto", "").strip()

    if not descripcion:
        flash("La descripción no puede estar vacía.", "error")
        return redirect(url_for("main.index"))

    try:
        valor = float(monto)
        if valor <= 0:
            raise ValueError
    except ValueError:
        flash("Monto inválido. Debe ser un número positivo.", "error")
        return redirect(url_for("main.index"))

    gasto = Expense(descripcion=descripcion, monto=valor)
    db.session.add(gasto)
    db.session.commit()
    flash("Gasto agregado correctamente.", "success")
    return redirect(url_for("main.index"))

@bp.route("/eliminar/<int:gid>", methods=["POST"])
def eliminar(gid: int):
    gasto = Expense.query.get_or_404(gid)
    db.session.delete(gasto)
    db.session.commit()
    flash("Gasto eliminado.", "success")
    return redirect(url_for("main.index"))

# ---------- API REST ----------
@bp.route("/api/gastos", methods=["GET"])
def api_list():
    gastos = Expense.query.order_by(Expense.fecha.desc()).all()
    return jsonify([g.to_dict() for g in gastos])

@bp.route("/api/gastos", methods=["POST"])
def api_create():
    data = request.get_json(force=True, silent=True) or {}
    descripcion = (data.get("descripcion") or "").strip()
    monto = data.get("monto")

    if not descripcion or monto is None:
        return jsonify({"error": "descripcion y monto son requeridos"}), 400

    try:
        valor = float(monto)
        if valor <= 0:
            raise ValueError
    except ValueError:
        return jsonify({"error": "monto debe ser número positivo"}), 400

    gasto = Expense(descripcion=descripcion, monto=valor)
    db.session.add(gasto)
    db.session.commit()
    return jsonify(gasto.to_dict()), 201

@bp.route("/api/gastos/<int:gid>", methods=["DELETE"])
def api_delete(gid: int):
    gasto = Expense.query.get(gid)
    if not gasto:
        return jsonify({"error": "Gasto no encontrado"}), 404
    db.session.delete(gasto)
    db.session.commit()
    return jsonify({"mensaje": "Gasto eliminado correctamente"})

@bp.route("/api/total", methods=["GET"])
def api_total():
    total = db.session.query(func.coalesce(func.sum(Expense.monto), 0)).scalar() or 0
    return jsonify({"total": float(total)})
