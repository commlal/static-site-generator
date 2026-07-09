import unittest
from generate_content import *

class TestGenerateContent(unittest.TestCase):    
    '''
    def test_extract_headings(self):
        test = extract_title("# Header  ")

        self.assertEqual(test, "Header") 
        self.assertRaises(ValueError, extract_title, "## Header")
        self.assertRaises(ValueError, extract_title, "> Quote")

    def test_generate_page(self):
        from_path = "/home/faith/workspace/github.com/commlal/static-site-generator/content/index.md"
        template_path = "/home/faith/workspace/github.com/commlal/static-site-generator/template.html"
        dest_path = "/home/faith/workspace/github.com/commlal/static-site-generator/public"
        generate_page(from_path, template_path, dest_path)
    '''
    def test_generate_pages_recursively(self):
        dir_path_content = "./content"
        template_path = "./template.html"
        dest_dir_path = "./public"
        generate_pages_recursive(dir_path_content, template_path, dest_dir_path)
if __name__ == "__main__":
    unittest.main()