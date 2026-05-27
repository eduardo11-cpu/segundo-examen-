
from flask import Blueprint, render_template, request, redirect, url_for
from blueprintapp.app import db
from blueprintapp.productos.models import Producto

bp_productos = Blueprint("productos", __name__, template_folder="../templates/productos")

@bp_productos.route("/")
def index():
    productos = Producto.query.all()
    return render_template("productos/index.html", productos=productos)

@bp_productos.route("/crear", methods=["GET", "POST"])
def crear():
    if request.method == "POST":
        nombre = request.form["nombre"]
        precio = request.form["precio"]
        stock = request.form["stock"]

        nuevo = Producto(nombre=nombre, precio=precio, stock=stock)
        db.session.add(nuevo)
        db.session.commit()
        return redirect(url_for("productos.index"))

    return render_template("productos/crear.html")

@bp_productos.route("/eliminar/<int:id>")
def eliminar(id):
    producto = Producto.query.get_or_404(id)
    db.session.delete(producto)
    db.session.commit()
    return redirect(url_for("productos.index"))
