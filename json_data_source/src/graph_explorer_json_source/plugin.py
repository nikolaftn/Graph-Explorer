"""JSON source plugin scaffold."""
import json
from graph_explorer_api.plugins.data_source import DataSourcePlugin
from .parser import JsonGraphParser

class JsonDataSource(DataSourcePlugin):

    @property
    def id(self)->str:
        return "json"

    @property
    def name(self) -> str:
        return "JSON data source"

    def load(self, source):
        if not isinstance(source,dict):
            raise ValueError("invalid source parameters")

        

        file=source.get("file")
        if file is None:
            raise ValueError("file does not exist")
        
        try:
            data=json.load(file)
        except json.JSONDecodeError as error:
            raise ValueError("Invalid JSON document") from error
        
        parser=JsonGraphParser()

        return parser.parse(data)
        
        
