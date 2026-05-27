
from flask import Blueprint, render_template, request, redirect, url_for
from blueprintapp.app import db
from blueprintapp.clientes.models import Cliente

bp_clientes = Blueprint("clientes", __name__, template_folder="templates")

@bp_clientes.route("/")
def index():
    clientes = Cliente.query.all()
    return render_template("clientes/index.html", datos=clientes)

@bp_clientes.route("/crear", methods=["GET", "POST"])
def crear():
    if request.method == "GET":
        return render_template("clientes/crear.html")
    elif request.method == "POST":
        nombre = request.form["nombre"]
        telefono = request.form["telefono"]
#########crear un nuevo objeto
        cliente = Cliente( nombre=nombre, telefono=telefono)
        db.session.add(cliente)
        db.session.commit()
        return redirect(url_for("bp_clientes.index"))

  
@bp_clientes.route("/eliminar/<int:id>")
def eliminar(id):
    dato = Cliente.query.get_or_404(id)
    db.session.delete(dato)
    db.session.commit()
    return redirect(url_for("clientes.index"))
