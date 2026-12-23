import re
from datetime import date
from uuid import uuid4

from graph_explorer_api.models.graph import Edge, Graph, Node


class JsonGraphParser:
    def parse(self, data: dict | list) -> Graph:
        graph = Graph({}, [], directed=True)
        pending_references:list[tuple[str,str,str]]=[]


        if  isinstance(data,dict):
            self._parse_object(data,graph,pending_references)
        
        elif isinstance(data,list):
            for item in data:
                if isinstance(item,dict):
                    self._parse_object(item,graph,pending_references)
                else:
                    self._parse_object({"value":item},graph,pending_references)
        else:
            raise ValueError("Unsupported JSON root type")
        
        for source_id,target_id,label in pending_references:
            if target_id not in graph.nodes:
                raise ValueError(f"Unkwown reference: {target_id}")
            
            graph.add_edge(Edge(source_id,target_id,{"label":label}))
        return graph



    def _parse_object(self, data: dict, graph: Graph,pending_references: list[tuple[str, str, str]]) -> str:
        
        if "@id" in data:
            node_id=str(data["@id"])
        else:
            node_id = str(uuid4())

        node = Node(node_id, {})
        graph.add_node(node)

        for key, value in data.items():
            if key=="@id":
                continue

            if not isinstance(value,(dict,list)):
                node.attributes[key] = self._parse_value(value)

            elif isinstance(value, (dict, list)):
                children = value if isinstance(value, list) else [value]

                for child in children:
                    if isinstance(child,dict) and "@ref" in child:
                        target_id=str(child["@ref"])

                        pending_references.append((node_id,target_id,key))

                        continue

                    if isinstance(child, dict):
                        child_id = self._parse_object(child, graph,pending_references)
                    else:
                        child_id=self._parse_object({"value":child},graph,pending_references)

                    edge = Edge(node_id, child_id, {"label": key})
                    graph.add_edge(edge)

                        

        return node_id

    def _parse_value(self, value: str | int | float|bool|None) -> str | int | float | date:

        if isinstance(value,bool):
            return "true" if value else "false"
        
        if value is None:
            return "null"
        
        if isinstance(value, str) and re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
            try:
                return date.fromisoformat(value)
            except ValueError:
                return value
        return value
