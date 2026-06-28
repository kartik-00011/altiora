from flask import Flask

from config import Config
from extensions import db, jwt, cors

from models.user import User
from models.trek import Trek
from models.booking import Booking


app = Flask(__name__)

app.config.from_object(Config)

db.init_app(app)
jwt.init_app(app)
cors.init_app(app)


@app.route("/")
def home():
    return "Altiora Backend Running"


with app.app_context():
    db.create_all()
    print("DATABASE CREATED")

if __name__ == "__main__":
    app.run(debug=True)