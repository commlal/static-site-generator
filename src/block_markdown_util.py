from enum import Enum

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