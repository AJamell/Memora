from dotenv import load_dotenv
from flask import Flask


def create_app():
    load_dotenv()
    app = Flask(__name__)

    @app.route("/")
    def hello():
        return "Hello, World!"
    return app