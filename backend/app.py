from flask import Flask
from flask_cors import CORS

from endpoint.home import home_bp
from endpoint.auth import auth_bp
from endpoint.employee import employee_bp
from endpoint.admin import admin_bp

app = Flask(__name__)

CORS(app)

# Register API endpoints
app.register_blueprint(home_bp)
app.register_blueprint(auth_bp)
app.register_blueprint(employee_bp)
app.register_blueprint(admin_bp)


if __name__ == "__main__":
    app.run(debug=True, port=5000)