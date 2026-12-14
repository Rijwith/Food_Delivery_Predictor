import json
from pathlib import Path
import re
import struct
import unittest
from main import app

class PredictorTest(unittest.TestCase):
    def test_home(self):
        with app.test_client() as client:
            response = client.get('/')
            self.assertEqual(response.status_code, 200)
            self.assertIn(b'Estimate time', response.data)
            response.close()

    def test_export(self):
        # Read the known joblib layout as bytes, without unpickling executable objects.
        root = Path(__file__).parent
        data = (root / 'model.pkl').read_bytes()
        html = (root / 'site/index.html').read_text()
        weights, offset = re.search(r'const weights=(\[.*?\]), intercept=([^\n]+)', html).groups()
        start = data.index(b'ub', data.index(b'coef_')) + 2
        self.assertEqual(tuple(json.loads(weights)), struct.unpack_from('<38d', data, start))
        pos = data.index(b'C\x08', data.index(b'intercept_')) + 2
        self.assertEqual(float(offset), struct.unpack_from('<d', data, pos)[0])
