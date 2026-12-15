#!/usr/bin/env python3
"""Ambil katalog Web Service & data Panduan dari bundle UI Neo Feeder 4.x, lalu render ke Markdown.

Halaman `#/webservice` dan `#/panduan-feeder` butuh login, tetapi isinya statis di bundle JS
publik (`/assets/index-*.js`). Skrip ini hanya MEM-PARSE bundle itu (tidak menjalankannya).

  python3 scripts/katalog_ws.py extract https://feeder.kampus.ac.id  out/      # unduh + ekstrak
  python3 scripts/katalog_ws.py extract path/ke/index-XXXX.js        out/      # dari file lokal
  python3 scripts/katalog_ws.py render  out/ws-catalog.json          references/katalog-ws-v4

Hasil `extract`: ws-catalog.json (daftar fungsi WS, contoh request/response sudah dianonimkan)
dan panduan.json (tahap alur input, kamus menu, ringkasan kategori WS).
"""
import json
import re
import sys
import urllib.request
from pathlib import Path

PII = {  # kunci data pribadi -> nilai contoh (bentuk & tipe dipertahankan)
    'nama_mahasiswa': 'MAHASISWA CONTOH', 'nm_pd': 'MAHASISWA CONTOH',
    'nama_ibu_kandung': 'IBU CONTOH', 'nama_ayah': 'AYAH CONTOH', 'nama_wali': 'WALI CONTOH',
    'nik': '3273012345678901', 'nik_ayah': '3273012345678902', 'nik_ibu': '3273012345678903',
    'nisn': '0012345678', 'nim': '2301010001', 'npwp': '123456789012345',
    'email': 'contoh@example.ac.id', 'telepon': '081234567890', 'handphone': '081234567890',
    'tempat_lahir': 'Kota Contoh', 'jalan': 'Jl. Contoh No. 1', 'dusun': 'Contoh',
    'kelurahan': 'Contoh', 'rt': '1', 'rw': '1', 'kode_pos': '12345',
}


# ---------- parser literal objek JavaScript (tanpa eksekusi) ----------
class JsLiteral:
    def __init__(self, src, pos):
        self.s, self.p = src, pos

    def ws(self):
        while self.p < len(self.s) and self.s[self.p] in ' \n\t\r':
            self.p += 1

    def value(self):
        self.ws()
        s, c = self.s, self.s[self.p]
        if c == '[':
            self.p += 1
            out = []
            while True:
                self.ws()
                if s[self.p] == ']':
                    self.p += 1
                    return out
                out.append(self.value())
                self.ws()
                if s[self.p] == ',':
                    self.p += 1
        if c == '{':
            self.p += 1
            out = {}
            while True:
                self.ws()
                if s[self.p] == '}':
                    self.p += 1
                    return out
                k = self.key()
                self.ws()
                if s[self.p] == '(':  # method shorthand: lewati badan fungsi
                    self.skip_function()
                    out[k] = None
                else:
                    assert s[self.p] == ':', s[self.p - 40:self.p + 40]
                    self.p += 1
                    out[k] = self.value()
                self.ws()
                if s[self.p] == ',':
                    self.p += 1
        if c in '`"\'':
            q, self.p, buf = c, self.p + 1, []
            while s[self.p] != q:
                if s[self.p] == '\\':
                    nx = s[self.p + 1]
                    buf.append({'n': '\n', 't': '\t'}.get(nx, nx))
                    self.p += 2
                    continue
                buf.append(s[self.p])
                self.p += 1
            self.p += 1
            return ''.join(buf)
        for lit, val in (('!0', True), ('!1', False), ('null', None), ('void 0', None)):
            if s.startswith(lit, self.p):
                self.p += len(lit)
                return val
        m = re.compile(r'-?(\d+\.?\d*|\.\d+)(e[+-]?\d+)?').match(s, self.p)
        if m:
            self.p = m.end()
            t = m.group(0)
            return float(t) if ('.' in t or 'e' in t) else int(t)
        m = re.compile(r'[A-Za-z_$][\w$]*').match(s, self.p)  # referensi variabel
        if m:
            self.p = m.end()
            return {'$ref': m.group(0)}
        raise ValueError('tak terduga di %d: %r' % (self.p, s[self.p:self.p + 60]))

    def key(self):
        if self.s[self.p] in '`"\'':
            return self.value()
        m = re.compile(r'[A-Za-z_$][\w$]*|\d+').match(self.s, self.p)
        self.p = m.end()
        return m.group(0)

    def skip_function(self):
        depth, q = 0, None
        while True:
            c = self.s[self.p]
            if q:
                if c == '\\':
                    self.p += 1
                elif c == q:
                    q = None
            elif c in '`"\'':
                q = c
            elif c == '{':
                depth += 1
            elif c == '}':
                depth -= 1
                if depth == 0:
                    self.p += 1
                    return
            self.p += 1


def anonymize(o):
    if isinstance(o, dict):
        return {k: (PII[k] if k in PII and isinstance(v, str) and v else anonymize(v)) for k, v in o.items()}
    if isinstance(o, list):
        return [anonymize(v) for v in o]
    return o


def load_bundle(arg):
    if arg.startswith('http'):
        base = arg.split('#')[0].rstrip('/')
        req = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=60).read().decode('utf-8')
        html = req(base + '/')
        js = re.search(r'/assets/index-[\w-]+\.js', html)
        if not js:
            sys.exit('bundle index-*.js tidak ditemukan di halaman utama')
        return req(base + js.group(0))
    return Path(arg).read_text(encoding='utf-8')


def extract(arg, outdir):
    src = load_bundle(arg)
    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    ws_comp = src.index('name:`WebserviceDocIndex`')
    var = re.compile(r'wsList:([\w$]+)').search(src, ws_comp).group(1)
    catalog = JsLiteral(src, src.index(',%s=[' % var) + len(var) + 2).value()
    catalog = anonymize(catalog)
    (out / 'ws-catalog.json').write_text(json.dumps(catalog, ensure_ascii=False, indent=1), encoding='utf-8')
    pg = src.index('name:`PanduanFeeder`')
    data = JsLiteral(src, src.index('return{', pg) + 6).value()
    keep = {k: data[k] for k in ('flowSteps', 'menuCategories', 'wsSummaryMeta') if k in data}
    (out / 'panduan.json').write_text(json.dumps(keep, ensure_ascii=False, indent=1), encoding='utf-8')
    ver = '?'
    if arg.startswith('http'):  # endpoint publik tanpa login: versi aplikasi & database
        try:
            d = json.loads(urllib.request.urlopen(urllib.request.Request(
                arg.split('#')[0].rstrip('/') + '/ws/user/app_detail', headers={'User-Agent': 'Mozilla/5.0'}), timeout=30).read())
            ver = '%s (db %s)' % (d.get('app_version'), d.get('db_version'))
        except Exception:
            pass
    print('fungsi WS: %d | tahap: %d | kategori menu: %d | versi: %s' % (
        len(catalog), len(keep.get('flowSteps', [])), len(keep.get('menuCategories', [])), ver))


# ---------- render Markdown ----------
CATEGORY_NAMES = {
    'AUTH': 'Autentikasi & Sistem', 'MHS': 'Mahasiswa', 'DOSEN': 'Dosen & Pengajar',
    'PERKULIAHAN': 'Kelas & Perkuliahan', 'NILAI': 'Nilai & Evaluasi', 'KURIKULUM': 'Kurikulum & Mata Kuliah',
    'AKTIVITAS': 'Aktivitas & MBKM', 'REKAP': 'Rekapitulasi & Export', 'REFERENSI': 'Data Referensi / Master',
    'LAINNYA': 'Lainnya', 'GENERIC': 'Generic CRUD (tidak tampil di katalog UI)',
}
ORDER = ['AUTH', 'MHS', 'DOSEN', 'PERKULIAHAN', 'NILAI', 'KURIKULUM', 'AKTIVITAS', 'REKAP', 'REFERENSI', 'LAINNYA', 'GENERIC']


def is_placeholder(item):
    txt = json.dumps(item['sampleResponse'], ensure_ascii=False)
    return 'Contoh Data' in txt or '"uuid-baru"' in txt


def render(json_path, outdir):
    items = json.loads(Path(json_path).read_text(encoding='utf-8'))
    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    for cat in ORDER:
        rows = sorted((x for x in items if x['category'] == cat), key=lambda x: x['act'])
        if not rows:
            continue
        lines = ['# Katalog WS Neo Feeder 4.x — %s (%d fungsi)' % (CATEGORY_NAMES.get(cat, cat), len(rows)), '',
                 'Dihasilkan `scripts/katalog_ws.py render` dari katalog halaman `#/webservice`. Contoh data',
                 'pribadi sudah dianonimkan. **Contoh di katalog adalah ilustrasi pembuat UI, bukan hasil',
                 'panggilan nyata** — bila ditandai ⚠ placeholder, bentuk responsnya jangan dipercaya; untuk',
                 'kolom dan kunci respons yang terverifikasi lihat `../skema-data.md`.', '']
        for x in rows:
            lines += ['## `%s`' % x['act'], '',
                      '%s  ' % x['description'],
                      'Folder katalog: %s' % x.get('folder', '-'), '']
            if x.get('notes'):
                lines += ['> Catatan katalog: %s' % x['notes'], '']
            if x.get('parameters'):
                lines += ['| Parameter | Tipe | Keterangan |', '|---|---|---|']
                lines += ['| `%s` | %s | %s |' % (p['name'], p.get('type', ''), p.get('desc', '').replace('|', '\\|')) for p in x['parameters']]
                lines.append('')
            lines += ['Contoh request:', '```json', json.dumps(x['sampleRequest'], ensure_ascii=False, indent=2), '```']
            tag = ' ⚠ placeholder' if is_placeholder(x) else ''
            lines += ['Contoh respons%s:' % tag, '```json', json.dumps(x['sampleResponse'], ensure_ascii=False, indent=2), '```', '']
        (out / ('%s.md' % cat.lower())).write_text('\n'.join(lines), encoding='utf-8')
    print('render selesai ->', out)


if __name__ == '__main__':
    if len(sys.argv) != 4 or sys.argv[1] not in ('extract', 'render'):
        sys.exit(__doc__)
    (extract if sys.argv[1] == 'extract' else render)(sys.argv[2], sys.argv[3])
