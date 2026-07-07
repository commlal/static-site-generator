import unittest
from htmlnode import *
from textnode import *
from inline_markdown_util import *
from block_markdown_util import *

class TestInlineMarkdown(unittest.TestCase):    

    def test_block_to_block_types_headings(self):
        block = "# heading"
        self.assertEqual(block_to_block_type(block), BlockType.HEADING)
        block = "## heading"
        self.assertEqual(block_to_block_type(block), BlockType.HEADING)
        block = "### heading"
        self.assertEqual(block_to_block_type(block), BlockType.HEADING)
        block = "#### heading"
        self.assertEqual(block_to_block_type(block), BlockType.HEADING)
        block = "##### heading"
        self.assertEqual(block_to_block_type(block), BlockType.HEADING)

    def test_block_to_block_types_code(self):
        block = "```\ncode\n```"
        self.assertEqual(block_to_block_type(block), BlockType.CODE)
    
    def test_block_to_block_types_code_error(self):
        block = "```\ncode\n`"
        self.assertRaises(ValueError, block_to_block_type, block)

    def test_block_to_block_types_quote(self):
        block = "> quote\n> more quote"
        self.assertEqual(block_to_block_type(block), BlockType.QUOTE)
    def test_block_to_block_types_quote_error(self):
        block = ">"
        self.assertRaises(ValueError, block_to_block_type, block)

    def test_block_to_block_types_unordered_list(self):
        block = "- list\n- items"
        self.assertEqual(block_to_block_type(block), BlockType.UNORDERED_LIST)
    
    def test_block_to_block_types_not_unordered_list(self):
        block = "- list\nnot an item"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_block_to_block_types_ordered_list(self):
        block = "1. list\n2. items"
        self.assertEqual(block_to_block_type(block), BlockType.ORDERED_LIST)
    def test_block_to_block_types_not_ordered_list(self):
        block = "1. list\nitem"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_block_to_block_types_paragraph(self):    
        block = "paragraph"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)


if __name__ == "__main__":
    unittest.main()