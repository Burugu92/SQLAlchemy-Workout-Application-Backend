from flask import Flask, make_response
from flask_migrate import Migrate

from models import db
from routes import register_routes

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

migrate = Migrate(app, db)

# Register Routes here
register_routes(app)


if __name__ == '__main__':
    app.run(port=5555, debug=True)