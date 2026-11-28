from typing import Any

from graph_explorer_api.models.graph import Graph
from graph_explorer_api.plugins.data_source import DataSourcePlugin
from graph_explorer_api.plugins.visualizer import VisualizerPlugin
from graph_explorer_platform.graph_operations import filter_graph, search_graph


class GraphService:

    def __init__(self, data_source: DataSourcePlugin, visualizer: VisualizerPlugin):
        self.data_source = data_source
        self.visualizer = visualizer
        self.current_graph: Graph | None = None

    def load(self, params: Any) -> str:
        self.current_graph = self.data_source.load(params)
        return self.render()

    def search(self, query: str) -> str:
        self.current_graph = search_graph(self._get_graph(), query)
        return self.render()

    def filter(self, expression: str) -> str:
        self.current_graph = filter_graph(self._get_graph(), expression)
        return self.render()

    def render(self) -> str:
        return self.visualizer.render(self._get_graph())

    def _get_graph(self) -> Graph:
        if self.current_graph is None:
            raise ValueError("Graph is not loaded")
        return self.current_graph
