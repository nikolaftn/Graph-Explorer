from graph_explorer_api.models.graph import Graph
from copy import deepcopy
from graph_explorer_platform.graph_service import GraphService



class Workspace:
    def __init__(self,workspace_id:str, name:str,service:GraphService):
        self.id=workspace_id
        self.name=name
        self.service=service
        self.original_graph:Graph|None=None
        self.operations:list[tuple[str,str]]=[]
    
    def load(self,params)->str:
        html=self.service.load(params)

        self.original_graph=deepcopy(self.service.current_graph)
        self.operations.clear()

        return html


    def search(self,query:str)->str:
        html=self.service.search(query)

        self.operations.append(("search",query))

        return html
    
    def filter(self,expression:str)->str:
        html=self.service.filter(expression)
        
        self.operations.append(("filter",expression))
        return html
    
    def reset(self)->str:
        if self.original_graph is None:
            raise ValueError("Graph is not loaded")
        
        self.service.current_graph=deepcopy(self.original_graph)
        self.operations.clear()

        return self.render()


    def render(self)->str:
        return self.service.render()