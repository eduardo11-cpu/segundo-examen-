
from flask import Blueprint, render_template, request, redirect, url_for
from blueprintapp.app import db
from blueprintapp.pedidos.models import Pedido
from blueprintapp.clientes.models import Cliente
from blueprintapp.productos.models import Producto

bp_pedidos = Blueprint("pedidos", __name__, template_folder="../templates/pedidos")

@bp_pedidos.route("/")
def index():
    pedido = Pedido.query.all()
    return render_template("pedidos/index.html", pedido=pedido)

@bp_pedidos.route("/crear", methods=["GET", "POST"])
def crear():
    clientes = Cliente.query.all()
    productos = Producto.query.all()

    if request.method == "POST":
        fecha = request.form["fecha"]
        monto = request.form["monto"]
        producto_id = request.form["producto_id"]
        cliente_id = request.form["cliente_id"]

        nuevo = Pedido(
            fecha=fecha,
            monto=monto,
            producto_id=producto_id,
            cliente_id=cliente_id
        )

        db.session.add(nuevo)
        db.session.commit()

        return redirect(url_for("pedidos.index"))

    return render_template(
        "pedidos/crear.html",
        clientes=clientes,
        productos=productos
    )

@bp_pedidos.route("/eliminar/<int:id>")
def eliminar(id):
    dato = Pedido.query.get_or_404(id)
    db.session.delete(dato)
    db.session.commit()
    return redirect(url_for("pedidos.index"))
