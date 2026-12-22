from django.apps import AppConfig
from graph_explorer_platform.plugin_manager import PluginManager
from graph_explorer_platform.workspace_manager import WorkspaceManager



class ExplorerConfig(AppConfig):
    name = 'explorer'

    def ready(self):
        from graph_explorer_platform.plugin_manager import PluginManager
        from graph_explorer_platform.workspace_manager import WorkspaceManager

        self.plugin_manager=PluginManager()
        self.plugin_manager.discover_plugins()

        self.workspace_manager=WorkspaceManager()

