import unittest
from generate_content import *

class TestGenerateContent(unittest.TestCase):    
    '''
    def test_extract_headings(self):
        test = extract_title("# Header  ")

        self.assertEqual(test, "Header") 
        self.assertRaises(ValueError, extract_title, "## Header")
        self.assertRaises(ValueError, extract_title, "> Quote")
    '''
    def test_generate_page(self):
        from_path = "/home/faith/workspace/github.com/commlal/static-site-generator/content/index.md"
        template_path = "/home/faith/workspace/github.com/commlal/static-site-generator/template.html"
        dest_path = "/home/faith/workspace/github.com/commlal/static-site-generator/public"
        generate_page(from_path, template_path, dest_path)
if __name__ == "__main__":
    unittest.main()