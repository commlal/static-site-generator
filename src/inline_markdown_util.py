from htmlnode import *
from textnode import TextType, TextNode
import re

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
        split_node = []
        sections = old_node.text.split(delimiter)
        if len(sections) % 2 == 0:
            raise ValueError("Invalid Markdown, section not closed")
        for i in range(len(sections)):
            if sections[i] == "":
                continue
            if i% 2 == 0:
                split_node.append(TextNode(sections[i], TextType.TEXT))
            else:
                split_node.append(TextNode(sections[i], text_type))
        new_nodes.extend(split_node)
    return new_nodes

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
        old_text = old_node.text
        img_tuples = extract_markdown_images(old_text)
        if len(img_tuples) == 0:
            new_nodes.append(old_node)
            continue
        for img_set in img_tuples:
            sections = old_text.split(f"![{img_set[0]}]({img_set[1]})", 1)
            if len(sections) != 2:
                raise ValueError("Invalid Markdown")
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            new_nodes.append(TextNode(img_set[0], TextType.IMAGE, img_set[1]))
            old_text = sections[1]
        if old_text != "":
            new_nodes.append(TextNode(old_text, TextType.TEXT))
    return new_nodes

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
        old_text = old_node.text
        lnk_tuples = extract_markdown_links(old_text)
        if len(lnk_tuples) == 0:
            new_nodes.append(old_node)
            continue
        for lnk_set in lnk_tuples:
            sections = old_text.split(f"[{lnk_set[0]}]({lnk_set[1]})", 1)
            if len(sections) != 2:
                raise ValueError("Invalid Markdown")
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            new_nodes.append(TextNode(lnk_set[0], TextType.LINK, lnk_set[1]))
            old_text = sections[1]
        if old_text != "":
            new_nodes.append(TextNode(old_text, TextType.TEXT))
    return new_nodes

def extract_markdown_images(text: str) -> list[tuple[str, str]]:
    return re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

def extract_markdown_links(text: str) -> list[tuple[str, str]]:
    return re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

def text_to_textnodes(text: str) -> list[TextNode]:
    output = []
    text_node = [TextNode(text, TextType.TEXT)]
    bold_text = split_nodes_delimiter(text_node, "**", TextType.BOLD)
    italic_text = split_nodes_delimiter(bold_text, "_", TextType.ITALIC)
    code_text = split_nodes_delimiter(italic_text, "`", TextType.CODE)
    img_text = split_nodes_image(code_text)
    lnk_text = split_nodes_link(img_text)
    output.extend(lnk_text)
    return output

def markdown_to_blocks(markdown: str) -> list[str]:
    output = []
    blocks = markdown.split("\n\n")
    for block in blocks:
        if block == "":
            continue
        output.append(block.strip())
    return output