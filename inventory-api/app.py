"""Contoso Inventory API — minimal Flask stub for the Sherpa sample repo."""

from flask import Flask

from .api.stock import stock_bp
from .api.sync import sync_bp
from .api.reconcile import reconcile_bp


def create_app() -> Flask:
    app = Flask(__name__)
    app.register_blueprint(stock_bp, url_prefix="/v1/stock")
    app.register_blueprint(sync_bp, url_prefix="/v1/sync")
    app.register_blueprint(reconcile_bp, url_prefix="/v1/reconcile")
    return app


if __name__ == "__main__":
    create_app().run(port=8080)
