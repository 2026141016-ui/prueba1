"""Verifica evidencia del respaldo de Sketchware sin modificarlo."""
import argparse
import hashlib
import json
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = {'project', 'data/file', 'data/view', 'data/logic', 'data/project_config'}


def validar_metadatos(meta):
    if not all(isinstance(meta.get(k), str) and meta[k] for k in ('aplicacion', 'paquete', 'version_original')):
        raise ValueError('Metadatos incompletos')
    if not re.fullmatch(r'[0-9a-f]{64}', meta.get('sha256', '')):
        raise ValueError('SHA-256 invalido')
    if not isinstance(meta.get('bytes'), int) or meta['bytes'] <= 0:
        raise ValueError('Tamano invalido')
    if not isinstance(meta.get('entradas'), int) or meta['entradas'] < len(REQUIRED):
        raise ValueError('Numero de entradas invalido')
    if not isinstance(meta.get('componentes'), list) or not meta['componentes']:
        raise ValueError('Componentes ausentes')
    keys = [(c['pantalla'], c['id']) for c in meta['componentes']]
    if len(keys) != len(set(keys)):
        raise ValueError('Componentes duplicados')
    return meta


def verificar(ruta, meta):
    validar_metadatos(meta)
    contenido = ruta.read_bytes()
    if len(contenido) != meta['bytes'] or hashlib.sha256(contenido).hexdigest() != meta['sha256']:
        raise ValueError('El archivo no coincide con el respaldo registrado')
    with zipfile.ZipFile(ruta) as archivo:
        nombres = archivo.namelist()
        if len(nombres) != meta['entradas'] or not REQUIRED.issubset(nombres):
            raise ValueError('Estructura SWB incompleta')
        if len(nombres) != len(set(nombres)):
            raise ValueError('Entradas ZIP duplicadas')
        if archivo.testzip() is not None:
            raise ValueError('Error de integridad CRC')
    return {'sha256': meta['sha256'], 'entradas': len(nombres), 'bytes': len(contenido)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('swb', nargs='?', type=Path)
    args = parser.parse_args()
    try:
        meta = validar_metadatos(json.loads((ROOT/'evidencias/proyecto.json').read_text(encoding='utf-8')))
        print(f"Metadatos: {meta['aplicacion']} v{meta['version_original']} ({meta['paquete']})")
        if args.swb:
            result = verificar(args.swb, meta)
            print('Respaldo original: SHA-256 y CRC correctos; entradas:', result['entradas'])
            print(result['sha256'])
        else:
            print('Metadatos publicos validos. Para verificar el archivo SWB, indique su ruta.')
    except (OSError, ValueError, KeyError, TypeError, zipfile.BadZipFile) as error:
        parser.exit(1, f'Error: {error}\n')

if __name__ == '__main__':
    main()
