

##from flask import Flask
##from flask_sqlalchemy import SQLAlchemy
##from flask_migrate import Migrate
from config import Config

##db = SQLAlchemy()
##migrate = Migrate()

##def create_app():
  ##  app = Flask(__name__)
   #3 app.config.from_object(Config)

    ##db.init_app(app)
    ##migrate.init_app(app, db)

    ##from app.clientes.routes import bp_clientes
    ##from app.productos.routes import bp_productos
    #3from app.pedidos.routes import bp_pedidos

    ##app.register_blueprint(bp_clientes, url_prefix="/clientes")
    ##app.register_blueprint(bp_productos, url_prefix="/productos")
    ##app.register_blueprint(bp_pedidos, url_prefix="/pedidos")

    ##return app
