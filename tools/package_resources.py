#!/usr/bin/env python3
"""Package the shared font and CA from the validated resource archive."""
import argparse, hashlib
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

FILES = ('fonts/DejaVuSans.ttf', 'fonts/DejaVu-LICENSE.txt',
         'catalog/ca-bundle.crt', 'catalog/CA-COPYRIGHT.txt')
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('validated_zip', type=Path)
p.add_argument('output', type=Path)
a = p.parse_args()
with ZipFile(a.validated_zip) as source:
    files = {name: source.read('UniversalGuideFinalTest/' + name) for name in FILES}
files['LICENSE'] = (Path(__file__).resolve().parents[1] / 'LICENSE').read_bytes()
files['catalog/GPL-2.txt'] = Path('/usr/share/common-licenses/GPL-2').read_bytes()
with ZipFile(a.output, 'x', ZIP_DEFLATED, compresslevel=9) as out:
    for name, data in sorted(files.items()):
        info = ZipInfo('UniversalGuide/' + name, (1980, 1, 1, 0, 0, 0))
        info.create_system = 3
        info.external_attr = 0o100644 << 16
        info.compress_type = ZIP_DEFLATED
        out.writestr(info, data, compress_type=ZIP_DEFLATED, compresslevel=9)
print(a.output, hashlib.sha256(a.output.read_bytes()).hexdigest())
