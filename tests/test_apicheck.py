import unittest,sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(__file__)))
from apicheck import evaluate
class T(unittest.TestCase):
 def test_good(self):self.assertEqual(evaluate(200,100,True,{'Access-Control-Allow-Origin':'*'})['score'],100)
 def test_bad(self):self.assertLess(evaluate(500,3000,False,{})['score'],50)
if __name__=='__main__':unittest.main()
