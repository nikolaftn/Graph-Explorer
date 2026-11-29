"""Flask application scaffold."""

from graph_explorer_platform.plugin_manager import PluginManager
from graph_explorer_platform.graph_service import GraphService
from flask import Flask

def create_app() -> Flask:
    app = Flask(__name__)

    manager = PluginManager()
    manager.discover_plugins()

    @app.get("/")
    def index():
        source = manager.get_data_source("demo")
        visualizer = manager.get_visualizer("demo")
        service = GraphService(source, visualizer)
        return service.load({})
    
    return app


def main() -> None:
    create_app().run(debug=True)
