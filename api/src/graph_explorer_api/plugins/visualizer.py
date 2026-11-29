"""Interface for plugins that visualize graphs."""

from abc import ABC, abstractmethod

from graph_explorer_api.models.graph import Graph


class VisualizerPlugin(ABC):

    @property
    @abstractmethod
    def id(self) -> str:
        raise NotImplementedError

    @property
    @abstractmethod
    def name(self) -> str:
        raise NotImplementedError

    @abstractmethod
    def render(self, graph: Graph) -> str:
        raise NotImplementedError