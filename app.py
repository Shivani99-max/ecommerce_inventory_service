from flask import Flask
from api.routes import inventory_bp

def create_app():
    app = Flask(__name__)
    app.register_blueprint(inventory_bp, url_prefix="/v1/inventory")
    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
