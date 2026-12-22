from uuid import uuid4

from graph_explorer_platform.workspace import Workspace
from graph_explorer_platform.graph_service import GraphService



class WorkspaceManager:
    def __init__(self):
        self.workspaces:dict[str,Workspace]={}
        self.active_workspace_id:str|None =None
    
    def create_workspace(self,name:str,service:GraphService)->Workspace:
        id=str(uuid4())
        workspace=Workspace(id,name,service)
        self.workspaces[id]=workspace
        self.active_workspace_id=id
        return workspace
    
    def get_workspace(self,workspace_id)->Workspace:
        if workspace_id not in self.workspaces:
            raise ValueError("Workspace does not exist")
        return self.workspaces[workspace_id]

    def get_all_workspaces(self)->list[Workspace]:
        return list(self.workspaces.values())
    
    def get_active_workspace(self)->Workspace|None:
        if self.active_workspace_id is None:
            return None
        return self.workspaces[self.active_workspace_id]
    
    def set_active_workspace(self,workspace_id:str)->None:
        self.get_workspace(workspace_id)
        self.active_workspace_id=workspace_id
    

    def remove_workspace(self, workspace_id: str) -> None:
        self.get_workspace(workspace_id)

        del self.workspaces[workspace_id]

        if self.active_workspace_id == workspace_id:
            self.active_workspace_id = next(
                iter(self.workspaces), None
            )
    

