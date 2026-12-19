import unittest
from main import Search,load

class SearchTests(unittest.TestCase):
    def test_ranking(self):
        s=Search({'a':'solar energy solar panels','b':'wind energy','c':'python code'}); self.assertEqual(s.search('solar')[0][0],'a'); self.assertEqual(s.search('missing'),[])
    def test_samples(self): self.assertGreaterEqual(len(load('documents')),4)
