from flask import Flask
from flask_login import LoginManager
from flask_wtf import CSRFProtect
from .models import db, User

login_manager = LoginManager()
csrf = CSRFProtect()

def create_app(config_name='default'):
    app = Flask(__name__)
    
    # Import config
    from .config import config
    app.config.from_object(config[config_name])
    
    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)
    login_manager.login_view = 'auth.login'

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # Import et enregistrement des Blueprints
    from .auth.routes import auth_bp
    from .admin.routes import admin_bp
    from .main.routes import main_bp
    from .paste.routes import paste_bp
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(paste_bp)

    return app