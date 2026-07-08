import os
import shutil
from file_management import *
from generate_content import *
from http.server import HTTPServer, SimpleHTTPRequestHandler



def main():
        copy_content("./", "static", "public")
        from_path = "./content/index.md"
        template_path = "./template.html"
        dest_path = "./public"
        generate_page(from_path, template_path, dest_path)
        os.chdir(dest_path)
        print("Starting HTTP Server...")
        httpd = HTTPServer(('localhost', 8888), SimpleHTTPRequestHandler)
        httpd.serve_forever()

if __name__ == "__main__":
    main()