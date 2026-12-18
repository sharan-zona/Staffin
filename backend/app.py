from flask import Flask
from flask_cors import CORS

app = Flask(__name__)

CORS(app) #allow frontend communication with backend


@app.route("/")
def home():
    return {
        "message": "Staffin Backend is running!",
        "status": "success"
    }


if __name__ == "__main__":
    app.run(debug=True, port=5000)