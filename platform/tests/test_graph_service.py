import unittest

from graph_explorer_api.models.graph import Edge, Graph, Node
from graph_explorer_platform.graph_service import GraphService
from stubs import StubDataSource, StubVisualizer


class GraphServiceTests(unittest.TestCase):

    def setUp(self):
        self.graph = Graph({}, [], directed=True)
        self.graph.add_node(Node("a", {"name": "Ana", "age": 19}))
        self.graph.add_node(Node("b", {"name": "Marko", "age": 26}))
        self.graph.add_node(Node("c", {"name": "Petar", "age": 31}))
        self.graph.add_node(Node("d", {"name": "Jovan", "age": 40}))
        self.graph.add_edge(Edge("a", "b", {}))
        self.graph.add_edge(Edge("b", "c", {}))
        self.graph.add_edge(Edge("c", "a", {}))
        self.source = StubDataSource(self.graph)
        self.visualizer = StubVisualizer()
        self.service = GraphService(self.source, self.visualizer)

    def test_load_passes_params_and_returns_visualizer_html(self):
        params = {"path": "people.json"}
        self.visualizer.html = "<section>Expected HTML</section>"

        html = self.service.load(params)

        self.assertEqual(self.source.received_params, params)
        self.assertIs(self.visualizer.received_graph, self.graph)
        self.assertEqual(html, self.visualizer.html)

    def test_filter_passes_subgraph_to_visualizer(self):
        self.service.load({})

        html = self.service.filter("age >= 25")

        result = self.visualizer.received_graph
        self.assertEqual(set(result.nodes), {"b", "c", "d"})
        self.assertEqual(
            [(edge.source_id, edge.target_id) for edge in result.edges],
            [("b", "c")],
        )
        self.assertTrue(result.directed)
        self.assertIs(result, self.service.current_graph)
        self.assertEqual(html, self.visualizer.html)
        self.assertEqual(set(self.graph.nodes), {"a", "b", "c", "d"})
        self.assertEqual(len(self.graph.edges), 3)

    def test_search_after_filter_passes_empty_graph_to_visualizer(self):
        self.service.load({})
        self.service.filter("age >= 25")

        html = self.service.search("Ana")

        self.assertEqual(self.visualizer.received_graph.nodes, {})
        self.assertEqual(self.visualizer.received_graph.edges, [])
        self.assertEqual(html, self.visualizer.html)

    def test_operations_require_loaded_graph(self):
        for operation in (
            self.service.render,
            lambda: self.service.search("Ana"),
            lambda: self.service.filter("age >= 25"),
        ):
            with self.subTest(operation=operation):
                with self.assertRaisesRegex(ValueError, "Graph is not loaded"):
                    operation()
        self.assertIsNone(self.visualizer.received_graph)

    def test_invalid_filter_keeps_current_graph(self):
        self.service.load({})

        with self.assertRaises(ValueError):
            self.service.filter("age >= abc")

        self.assertIs(self.service.current_graph, self.graph)
        self.assertIs(self.visualizer.received_graph, self.graph)
