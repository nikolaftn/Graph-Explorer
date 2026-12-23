import unittest

from graph_explorer_json_source.parser import JsonGraphParser


class JsonGraphParserTests(unittest.TestCase):
    def test_nested_objects_keep_parent_and_label(self):
        data = {
            "name": "Mihajlo",
            "age": 22,
            "faculty": {"name": "FTN", "address": {"city": "Novi Sad"}},
        }
        graph = JsonGraphParser().parse(data)

        self.assertTrue(graph.directed)
        self.assertEqual(len(graph.nodes), 3)
        self.assertEqual(len(graph.edges), 2)
        edges = {edge.attributes["label"]: edge for edge in graph.edges}
        faculty = edges["faculty"]
        address = edges["address"]
        self.assertEqual(faculty.target_id, address.source_id)
        self.assertEqual(graph.get_node(faculty.source_id).attributes,
                         {"name": "Mihajlo", "age": 22})
        self.assertEqual(graph.get_node(faculty.target_id).attributes, {"name": "FTN"})
        self.assertEqual(graph.get_node(address.target_id).attributes, {"city": "Novi Sad"})

    def test_empty_siblings_are_distinct_nodes(self):
        graph = JsonGraphParser().parse({"left": {}, "right": {}})
        self.assertEqual(len(graph.nodes), 3)
        self.assertEqual(len({edge.source_id for edge in graph.edges}), 1)
        self.assertEqual(len({edge.target_id for edge in graph.edges}), 2)

    def test_students_share_the_same_parent(self):
        students = [
            {"name": "Ana", "age": 20},
            {"name": "Marko", "age": 22},
            {"name": "Petar", "age": 25},
        ]
        graph = JsonGraphParser().parse({"name": "FTN", "students": students})
        self.assertEqual(len(graph.nodes), 4)
        self.assertEqual(len(graph.edges), 3)
        for edge in graph.edges:
            self.assertEqual(graph.get_node(edge.source_id).attributes, {"name": "FTN"})
            self.assertEqual(edge.attributes["label"], "students")
        self.assertEqual(
            [graph.get_node(edge.target_id).attributes for edge in graph.edges],
            students,
        )

    def test_empty_list_adds_no_children(self):
        graph = JsonGraphParser().parse({"students": []})
        self.assertEqual(len(graph.nodes), 1)
        self.assertEqual(graph.edges, [])

    def test_list_inside_a_child_object(self):
        data = {"faculties": [{"students": [{"name": "Ana"}]}]}
        graph = JsonGraphParser().parse(data)
        edges = {edge.attributes["label"]: edge for edge in graph.edges}
        self.assertEqual(edges["faculties"].target_id, edges["students"].source_id)
        student = graph.get_node(edges["students"].target_id)
        self.assertEqual(student.attributes["name"], "Ana")

    def test_only_valid_calendar_dates_are_converted(self):
        from datetime import date

        values = ["2024-02-29", "2023-02-29", "20240229", "Ana", 22, 9.5]
        graph = JsonGraphParser().parse(values)
        parsed = [node.attributes["value"] for node in graph.nodes.values()]
        self.assertEqual(parsed, [date(2024, 2, 29), *values[1:]])
