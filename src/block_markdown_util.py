from enum import Enum
from htmlnode import *
from textnode import *
from block_markdown_util import *
from inline_markdown_util import *

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def block_to_block_type(markdown: str) -> BlockType:
    lines = markdown.splitlines()

    if lines[0].startswith(("#", "##", "###", "####", "#####")):
        return BlockType.HEADING
    
    if lines[0].startswith(("```")) and lines[-1].endswith(("```")):       
        return BlockType.CODE
    if lines[0].startswith(("```")) and not lines[-1].endswith(("```")):
        raise ValueError("Invalid code block marking")
    
    if lines[0].startswith(">") and len(lines[0]) > 2:
        return BlockType.QUOTE
    if lines[0].startswith(">") and not len(lines[0]) > 2:
        raise ValueError("Invalid quote block marking - Quote is empty")
    
    if lines[0].startswith("- "):
        for line in lines:
            if not line.startswith("- "):
                return BlockType.PARAGRAPH    
        return BlockType.UNORDERED_LIST
    
    if lines[0].startswith("1."):
        i = 1
        for line in lines:
            if not line.startswith(f"{i}. "):
                return BlockType.PARAGRAPH
            i += 1
        return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH

def markdown_to_html_node(markdown: str) -> HTMLNode:
    blocks = markdown_to_blocks(markdown)
    children = []
    for block in blocks:
        html_node = block_to_html_node(block)
        children.append(html_node)
    return ParentNode("div", children, None)

def block_to_html_node(block: str) -> HTMLNode:
    blocktype = block_to_block_type(block)
    if blocktype == BlockType.PARAGRAPH:
        return paragraph_to_html_node(block)
    if blocktype == BlockType.HEADING:
        return heading_to_html_node(block)
    if blocktype == BlockType.QUOTE:
        return quote_to_html_node(block)
    if blocktype == BlockType.UNORDERED_LIST:
        return unordered_list_to_html_node(block)
    if blocktype == BlockType.ORDERED_LIST:
        return ordered_list_to_html_node(block)
    if blocktype == BlockType.CODE:
        return codeblock_to_html_node(block)
    

def paragraph_to_html_node(block: str) -> HTMLNode:
    tag = "p"
    lines = block.split("\n")
    paragraph = " ".join(lines)
    children = text_to_children(paragraph)
    return ParentNode(tag, children)

def heading_to_html_node(block: str) -> HTMLNode:
    header = block.split(" ")
    tag = "h" + str(len(header[0]))
    children = text_to_children(" ".join(header[1:]))
    return ParentNode(tag, children)

def quote_to_html_node(block: str) -> HTMLNode:
    tag = "blockquote"
    lines = block.split("\n")
    data = []
    for line in lines:
        data.append(line.lstrip("> "))
    quote = " ".join(data)
    children = text_to_children(quote)
    return ParentNode(tag, children)

def unordered_list_to_html_node(block: str) -> HTMLNode:
    tag = "ul"
    inner_tag = "li"
    lines = block.split("\n")
    children = []
    for line in lines:
        children.append(ParentNode(inner_tag, text_to_children(line.lstrip("- "))))
    return ParentNode(tag, children)  

def ordered_list_to_html_node(block: str) -> HTMLNode:
    tag = "ol"
    inner_tag = "li"
    lines = block.split("\n")
    children = []
    i = 1
    for line in lines:
        children.append(ParentNode(inner_tag, text_to_children(line.lstrip(f"{i}. "))))
        i += 1
    return ParentNode(tag, children)

def codeblock_to_html_node(block: str) -> HTMLNode:
    tag = "pre"
    inner_tag = "code"
    text = block[4:-3]
    child = text_node_to_html_node(TextNode(text, TextType.TEXT))
    code_node = ParentNode(inner_tag, [child])
    return ParentNode(tag, [code_node])


def text_to_children(text: str) -> HTMLNode:
    text_nodes = text_to_textnodes(text)
    children = []
    for text_node in text_nodes:
        children.append(text_node_to_html_node(text_node))
    return children