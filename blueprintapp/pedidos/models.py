from blueprintapp.app import db

class Pedido(db.Model):
    __tablename__ = "pedidos"

    id = db.Column(db.Integer, primary_key=True)
    fecha = db.Column(db.String(50), nullable=False)
    monto = db.Column(db.Float, nullable=False)

    producto_id = db.Column(db.Integer, db.ForeignKey("productos.id"))
    cliente_id = db.Column(db.Integer, db.ForeignKey("clientes.id"))

    def __repr__(self):
        return f"<pedidos {self.fecha}-{self.monto}>"