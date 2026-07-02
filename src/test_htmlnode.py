import unittest

from htmlnode import HTMLNode

class TestHTMLNode(unittest.TestCase):
    def test_eq(self):
        node1 = HTMLNode(
            "<p>",
            "testytest",
            None,
            {
                "href": "https://www.google.com",
                "target": "_blank",
            }
        )
        node2 = HTMLNode(
            "<p>",
            "testytest",
            None,
            {
                "href": "https://www.google.com",
                "target": "_blank",
            }
        )
        self.assertEqual(node1.__repr__(), node2.__repr__())
    
    def test_props_to_html(self):
        node = HTMLNode(
            "<p>",
            "testytest",
            None,
            {
                "href": "https://www.google.com",
                "target": "_blank",
            }
        )
        self.assertEqual(node.props_to_html(), "href:\"https://www.google.com\"target:\"_blank\"")

    def test_to_html(self):
        node = HTMLNode(
            "<p>",
            "testytest",
            None,
            {
                "href": "https://www.google.com",
                "target": "_blank",
            }
        )
        with self.assertRaises(Exception):
            node.to_html()