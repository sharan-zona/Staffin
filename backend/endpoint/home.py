from flask import Flask
from flask_cors import CORS

from endpoint.home import home_bp

app = Flask(__name__)

CORS(app)

app.register_blueprint(home_bp)


if __name__ == "__main__":
    app.run(debug=True, port=5000)