from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from blueprintapp.extensions import db, bcrypt, login_manager
from blueprintapp.models import User

migrate = Migrate()

def create_app():

    app = Flask(__name__, template_folder='templates')

    app.config.from_object("blueprintapp.config.Config")
    db.init_app(app)
    bcrypt.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    #1. Importacion del blueprint (Para cada modulo)
    from blueprintapp.miembros.routes import bp_miembro
    from blueprintapp.core.routes import bp_core
    from blueprintapp.tareas.routes import bp_tarea
    from blueprintapp.main import main_bp
    from blueprintapp.auth import auth_bp

    #2. Registrar el blueprint (Para cada modulo)
    app.register_blueprint(bp_miembro, url_prefix="/miembros")
    app.register_blueprint(bp_core, url_prefix="/core")
    app.register_blueprint(bp_tarea, url_prefix="/tareas")
    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)

    with app.app_context():
        db.create_all()

    return app



    

