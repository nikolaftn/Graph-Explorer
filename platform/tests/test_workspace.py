import unittest

from graph_explorer_api.models.graph import Graph, Node, Edge
from graph_explorer_platform.graph_service import GraphService
from graph_explorer_platform.workspace import Workspace

from stubs import StubDataSource, StubVisualizer


class WorkspaceTests(unittest.TestCase):
    
    def setUp(self):
        self.graph=Graph({},[],directed=True)

        self.graph.add_node(Node("1",{
            "name":"Ana",
            "age":20
        }))
        self.graph.add_node(Node("2", {
            "name": "Marko",
            "age": 25
        }))

        self.graph.add_node(Node("3", {
            "name": "Petar",
            "age": 30
        }))

        self.graph.add_edge(Edge("1", "2", {}))
        self.graph.add_edge(Edge("2", "3", {}))

        self.source = StubDataSource(self.graph)
        self.visualizer = StubVisualizer()

        self.service = GraphService(
            self.source,
            self.visualizer
        )

        self.workspace = Workspace(
            "1",
            "Test Workspace",
            self.service
        )


    def test_workspace_creation(self):
        self.assertEqual(self.workspace.id, "1")

        self.assertEqual(
            self.workspace.name,
            "Test Workspace"
        )

        self.assertIs(self.workspace.service, self.service)

        self.assertIsNone(self.workspace.original_graph)

        self.assertEqual(self.workspace.operations, [])
    
    

    def test_load(self):
        html = self.workspace.load({})

        self.assertEqual(html, self.visualizer.html)

        self.assertIsNotNone(self.workspace.original_graph)

        self.assertEqual(
            len(self.workspace.original_graph.nodes),
            3
        )

        self.assertEqual(
            len(self.workspace.original_graph.edges),
            2
        )

        self.assertEqual(self.workspace.operations, [])
    
    
    def test_original_graph_is_independent(self):
        self.workspace.load({})

        self.service.current_graph.nodes["1"].attributes["name"] = "Jovan"

        self.assertEqual(
            self.workspace.original_graph.nodes["1"].attributes["name"],
            "Ana"
        )