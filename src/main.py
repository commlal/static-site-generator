import os
import shutil
from file_management import *
from generate_content import *
from http.server import HTTPServer, SimpleHTTPRequestHandler
from sys import argv

def main():
        # Configure base path
        basepath = argv[1] if (len(argv)>1 and argv[1]) else "/"
        src_path = "./content"
        template_path = "./template.html"
        dest_path = "./docs"

        # Copy contents from static to public
        copy_content("./", "static", dest_path)


        # Generate Content
        generate_pages_recursive(basepath, src_path, template_path, dest_path)

        # Spin up HTTP Server
        os.chdir(dest_path)
        print("Starting HTTP Server...")
        httpd = HTTPServer(('localhost', 8888), SimpleHTTPRequestHandler)
        httpd.serve_forever()

if __name__ == "__main__":
    main()