import tempfile, unittest
from pathlib import Path
import app
class GraphTest(unittest.TestCase):
    def test_persistence_and_impact(self):
        with tempfile.TemporaryDirectory() as directory:
            app.STORE=Path(directory)/'test.rl'
            c=app.open_graph()
            self.assertEqual(len(app.catalog(c)),15)
            result=app.impact(c,'R1',4)
            self.assertIn('L1',{i['id'] for i in result['items']})
            self.assertIn('T1',{i['id'] for i in result['release_gates']})
            self.assertEqual(len(app.impact(c,'L1',4)['items']),0)
            c.close()
            c=app.open_graph();self.assertEqual(len(app.catalog(c)),15);c.close()
            self.assertTrue(app.STORE.exists())
if __name__=='__main__': unittest.main()
