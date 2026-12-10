import hashlib
import json
import tempfile
import unittest
import zipfile
from pathlib import Path
from scripts.verificar import REQUIRED, ROOT, validar_metadatos, verificar

class VerificadorTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name)/'ejemplo.swb'
        self.meta = json.loads((ROOT/'evidencias/proyecto.json').read_text(encoding='utf-8'))

    def crear(self, names):
        with zipfile.ZipFile(self.path, 'w') as z:
            for n in names: z.writestr(n, 'contenido de prueba')
        data = self.path.read_bytes()
        self.meta.update(sha256=hashlib.sha256(data).hexdigest(), bytes=len(data), entradas=len(names))

    def test_metadatos_originales(self):
        self.assertEqual(validar_metadatos(self.meta)['aplicacion'], 'YATU')

    def test_respaldo_valido(self):
        self.crear(sorted(REQUIRED))
        self.assertEqual(verificar(self.path, self.meta)['entradas'], len(REQUIRED))

    def test_archivo_alterado(self):
        self.crear(sorted(REQUIRED))
        self.path.write_bytes(self.path.read_bytes()+b'x')
        with self.assertRaises(ValueError): verificar(self.path, self.meta)

    def test_estructura_incompleta(self):
        self.crear(['a','b','c','d','e'])
        with self.assertRaises(ValueError): verificar(self.path, self.meta)

    def test_hash_invalido(self):
        self.meta['sha256'] = 'invalido'
        with self.assertRaises(ValueError): validar_metadatos(self.meta)

    def test_componentes_duplicados(self):
        self.meta['componentes'].append(self.meta['componentes'][0])
        with self.assertRaises(ValueError): validar_metadatos(self.meta)

if __name__ == '__main__': unittest.main()
