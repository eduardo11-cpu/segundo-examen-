from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()
migrate = Migrate()

def create_app():
    app = Flask(__name__,template_folder='templates')
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///bd_techbol.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    db.init_app(app)
    migrate.init_app(app,db)
    
#####Importacion de blueprint
    from blueprintapp.clientes.routes import bp_clientes
    from blueprintapp.core.routes import bp_core
    from blueprintapp.productos.routes import bp_productos
    from blueprintapp.pedidos.routes import bp_pedidos
####registrar blueprint
    app.register_blueprint(bp_clientes, url_prefix="/clientes")
    app.register_blueprint(bp_core,url_prefix="/core")
    app.register_blueprint(bp_productos, url_prefix="/productos")
    app.register_blueprint(bp_pedidos, url_prefix="/pedidos")

    return app
