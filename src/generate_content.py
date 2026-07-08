from block_markdown_util import *
import os

def extract_title(markdown: str) -> str:
    lines = markdown.splitlines()
    header = lines[0].strip()
    if not header.startswith("# "):
        raise ValueError("Markdown does not start with valid h1 header")
    return header[2:]

def generate_page(from_path: str, template_path: str, dest_path:str):
    #print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    with open(template_path, "r") as file:
        template = file.read()

    with open(from_path, "r") as file:
        markdown = file.read()

    content_html = markdown_to_html_node(markdown).to_html()
    title = extract_title(markdown)
    template = template.replace("{{ Title }}", title)
    template = template.replace("{{ Content }}", content_html)

    filename = from_path.split("/")[-1].split(".")[0] + ".html"

    if not os.path.exists(dest_path):
        os.mkdirs(dest_path)
    
    final_html = open(f"{dest_path}/{filename}", "w")
    final_html.write(template)
    final_html.close()



    
