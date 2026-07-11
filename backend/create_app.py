from flask import Flask

from config import Config
from extensions import db, jwt, cors

from models.user import User
from models.trek import Trek
from models.booking import Booking

from controllers.auth_controller import auth_bp
from controllers.trek_controller import trek_bp
from controllers.booking_controller import booking_bp
from controllers.admin_controller import admin_bp
from controllers.staff_controller import staff_bp

from seed.admin_seed import create_admin


def create_app():

    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)
    jwt.init_app(app)
    cors.init_app(app)

    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(
        trek_bp,
        url_prefix="/api/treks"
    )
    app.register_blueprint(
        booking_bp,
        url_prefix="/api/bookings"
    )
    app.register_blueprint(
        admin_bp,
        url_prefix="/api/admin"
    )
    app.register_blueprint(
        staff_bp,
        url_prefix="/api/staff"
    )

    
    with app.app_context():
        db.create_all()
        create_admin()
        print("DATABASE CREATED")
        
    return app