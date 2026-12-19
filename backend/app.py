
import os

from flask import Flask
from flask_cors import CORS

from endpoint.home import home_bp
from endpoint.auth import auth_bp
from endpoint.employee import employee_bp
from endpoint.admin import admin_bp
from endpoint.leave import leave_bp

app = Flask(__name__)

CORS(app)

# Profile picture upload configuration
UPLOAD_FOLDER = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "uploads",
    "profile_pictures"
)

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

# Register API endpoints
app.register_blueprint(home_bp)
app.register_blueprint(auth_bp)
app.register_blueprint(employee_bp)
app.register_blueprint(admin_bp)
app.register_blueprint(leave_bp)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
