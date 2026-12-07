#!/usr/bin/env python3
"""Package the validated font and pinned Mozilla CA bundle."""
import argparse, hashlib
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

FILES = ('fonts/DejaVuSans.ttf', 'fonts/DejaVu-LICENSE.txt')
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('validated_zip', type=Path)
p.add_argument('output', type=Path)
a = p.parse_args()
with ZipFile(a.validated_zip) as source:
    files = {name: source.read('UniversalGuideFinalTest/' + name) for name in FILES}
files['LICENSE'] = (Path(__file__).resolve().parents[1] / 'LICENSE').read_bytes()
ca = Path(__file__).resolve().parents[1] / 'resources/catalog'
bundle = (ca / 'cacert-2026-12-03.pem').read_bytes()
if hashlib.sha256(bundle).hexdigest() != 'e356a5219f234da64b8589947e3a6f1ed9fc0906358c8d354d804bf3c0ff2f12': raise ValueError('CA bundle checksum mismatch')
files['catalog/ca-bundle.crt'] = bundle
for name in ('CA-SOURCE.txt', 'MPL-2.0.txt'): files['catalog/' + name] = (ca/name).read_bytes()
with ZipFile(a.output, 'x', ZIP_DEFLATED, compresslevel=9) as out:
    for name, data in sorted(files.items()):
        info = ZipInfo('UniversalGuide/' + name, (1980, 1, 1, 0, 0, 0))
        info.create_system = 3
        info.external_attr = 0o100644 << 16
        info.compress_type = ZIP_DEFLATED
        out.writestr(info, data, compress_type=ZIP_DEFLATED, compresslevel=9)
print(a.output, hashlib.sha256(a.output.read_bytes()).hexdigest())
