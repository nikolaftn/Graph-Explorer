import re
from datetime import date
from uuid import uuid4

from graph_explorer_api.models.graph import Edge, Graph, Node


class JsonGraphParser:
    def parse(self, data: dict | list) -> Graph:
        graph = Graph({}, [], directed=True)

        if  isinstance(data,dict):
            self._parse_object(data,graph)
        
        elif isinstance(data,list):
            for item in data:
                if isinstance(item,dict):
                    self._parse_object(item,graph)
                else:
                    self._parse_object({"value":item},graph)
        else:
            raise ValueError("Unsupported JSON root type")
        return graph



    def _parse_object(self, data: dict, graph: Graph) -> str:
        node_id = str(uuid4())

        node = Node(node_id, {})
        graph.add_node(node)

        for key, value in data.items():

            if type(value) in (str, int, float):
                node.attributes[key] = self._parse_value(value)

            elif isinstance(value, (dict, list)):
                children = value if isinstance(value, list) else [value]

                for child in children:
                    if isinstance(child, dict):
                        child_id = self._parse_object(child, graph)

                        edge = Edge(node_id, child_id, {"label": key})
                        graph.add_edge(edge)

        return node_id

    def _parse_value(self, value: str | int | float) -> str | int | float | date:
        if isinstance(value, str) and re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
            try:
                return date.fromisoformat(value)
            except ValueError:
                return value
        return value
