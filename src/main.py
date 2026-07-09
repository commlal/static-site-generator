from file_management import *
from generate_content import *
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

if __name__ == "__main__":
    main()