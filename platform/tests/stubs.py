from typing import Any

from graph_explorer_api.models.graph import Graph
from graph_explorer_api.plugins.data_source import DataSourcePlugin
from graph_explorer_api.plugins.visualizer import VisualizerPlugin


class StubDataSource(DataSourcePlugin):

    def __init__(self, graph: Graph):
        self.graph = graph
        self.received_params = None

    @property
    def id(self) -> str:
        return "stub-source"

    @property
    def name(self) -> str:
        return "Stub Data Source"

    def load(self, source: Any) -> Graph:
        self.received_params = source
        return self.graph


class StubVisualizer(VisualizerPlugin):

    def __init__(self):
        self.received_graph: Graph | None = None
        self.html = "<div>Stub graph</div>"

    @property
    def id(self) -> str:
        return "stub-visualizer"

    @property
    def name(self) -> str:
        return "Stub Visualizer"

    def render(self, graph: Graph) -> str:
        self.received_graph = graph
        return self.html
