from flask import Flask
from flask_cors import CORS
from routes.event_routes import event_bp

app = Flask(__name__)
CORS(app)  # allow frontend calls

app.register_blueprint(event_bp)

@app.route("/")
def home():
    return {"message": "Flask backend running"}

if __name__ == "__main__":
    app.run(debug=True, port=5000)  # keep 5000