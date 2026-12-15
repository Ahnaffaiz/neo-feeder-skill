#!/usr/bin/env python3
"""Periksa nama `act` Neo Feeder yang dipakai sebuah kode SIAKAD terhadap katalog.

Nama aksi yang tidak dikenal membuat request Neo Feeder MENGGANTUNG (bukan error), jadi
salah ketik baru ketahuan saat sinkronisasi macet. Skrip ini memindai kode sumber (PHP, JS,
TS, Python, Blade, dll.) dan melaporkan:

  TIDAK ADA      — tidak ada di katalog v4 maupun daftar terverifikasi 3.1 (pasti salah)
  HANYA-V4       — ada di katalog v4.0.0 tetapi belum terverifikasi pada instalasi 3.1
  OK             — terverifikasi

  python3 scripts/cek_aksi.py /path/ke/siakad              # ringkasan
  python3 scripts/cek_aksi.py /path/ke/siakad --semua      # tampilkan juga yang OK

Hanya membaca file; tidak memanggil Feeder.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXT = {'.php', '.js', '.ts', '.tsx', '.jsx', '.vue', '.py', '.go', '.java', '.kt', '.cs', '.rb', '.json', '.yml', '.yaml'}
SKIP = {'vendor', 'node_modules', 'storage', 'public', 'dist', 'build', 'bootstrap', 'coverage', 'graphify-out'}
VERB = r'(?:Get|Insert|Update|Delete|Salin|Hitung|Export|Restore|Resync|Klaim|Detail)'
PATTERNS = [
    re.compile(r'''["']?act["']?\s*(?:=>|:|=)\s*["'](%s[A-Za-z0-9]*)["']''' % VERB),   # 'act' => 'X', act: "X"
    re.compile(r'''["'](%s[A-Z][A-Za-z0-9]+)["']''' % VERB),                            # string lepas 'GetListMahasiswa'
]


def known():
    v4 = {x['act'] for x in json.loads((ROOT / 'assets/ws-catalog-v4.0.0.json').read_text(encoding='utf-8'))}
    aksi = (ROOT / 'references/aksi.md').read_text(encoding='utf-8')
    v31 = set(re.findall(r'^\| `([A-Za-z0-9]+)`', aksi, re.M))
    return v4, v31


def scan(base):
    hits = {}
    for f in Path(base).rglob('*'):
        if not f.is_file() or f.suffix not in EXT or SKIP & set(f.parts) or any(x.startswith('.') for x in f.parts[len(Path(base).parts):]):
            continue
        try:
            text = f.read_text(encoding='utf-8', errors='ignore')
        except OSError:
            continue
        # string lepas hanya dihitung di file yang memang berurusan dengan Feeder
        pats = PATTERNS if re.search(r'feeder|["\']act["\']', text, re.I) else PATTERNS[:1]
        for i, line in enumerate(text.splitlines(), 1):
            for p in pats:
                for m in p.finditer(line):
                    hits.setdefault(m.group(1), []).append('%s:%d' % (f, i))
    return hits


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    v4, v31 = known()
    hits = scan(sys.argv[1])
    rows = {'TIDAK ADA': [], 'HANYA-V4': [], 'OK': []}
    for act, where in sorted(hits.items()):
        status = 'OK' if act in v31 else ('HANYA-V4' if act in v4 else 'TIDAK ADA')
        rows[status].append((act, where))
    for status in ('TIDAK ADA', 'HANYA-V4') + (('OK',) if '--semua' in sys.argv else ()):
        print('== %s (%d)' % (status, len(rows[status])))
        for act, where in rows[status]:
            print('  %-45s %s%s' % (act, where[0], '  (+%d lagi)' % (len(where) - 1) if len(where) > 1 else ''))
    print('\nCatatan: string yang kebetulan berawalan Get/Insert/... tetapi bukan aksi Feeder ikut '
          'tertangkap di TIDAK ADA; periksa lokasinya sebelum menyimpulkan.')
    sys.exit(1 if rows['TIDAK ADA'] else 0)


if __name__ == '__main__':
    main()
