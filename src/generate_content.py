from block_markdown_util import *
import os
from pathlib import Path

def extract_title(markdown: str) -> str:
    lines = markdown.splitlines()
    header = lines[0].strip()
    if not header.startswith("# "):
        raise ValueError("Markdown does not start with valid h1 header")
    return header[2:]

def generate_page(basepath: Path, src_path: Path, template_path: Path, dest_path:Path) -> None:
    print(f"Generating page from {src_path.name} to directory {dest_path} using {template_path.name}")

    with open(template_path, "r") as file:
        template = file.read()

    with open(src_path, "r") as file:
        markdown = file.read()

    content_html = markdown_to_html_node(markdown).to_html()
    title = extract_title(markdown)
    template = template.replace("{{ Title }}", title)
    template = template.replace("{{ Content }}", content_html)
    template = template.replace("href=\"/", f"href=\"{basepath}")
    print(f"DEBUG -- replacing href=\"/ with href=\"{basepath}")
    template = template.replace("src=\"/", f"src=\"{basepath}")

    filename = src_path.name.split("/")[-1].split(".")[0] + ".html"

    if not os.path.exists(dest_path):
        os.mkdirs(dest_path)
    
    final_html = open(f"{dest_path}/{filename}", "w")
    final_html.write(template)
    final_html.close()

def generate_pages_recursive(basepath: str, dir_path_content: str, template_path: str, dest_dir_path: str) -> None:
    template_path = Path(os.path.abspath(template_path))
    basepath = Path(basepath)

    scan = os.walk(dir_path_content)
    for item in scan:
        content = [file for file in item[2] if file.endswith(".md")]
        if content:
            for file in content:
                src_path = Path(os.path.abspath(item[0]), file)
                dest_path = Path(os.path.abspath(dest_dir_path)) / Path("." + item[0][len(dir_path_content):])
                if not dest_path.exists():
                    os.makedirs(dest_path)
                    print(f"Creating {dest_path}")
                generate_page(basepath, src_path, template_path, dest_path)