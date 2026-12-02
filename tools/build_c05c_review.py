#!/usr/bin/env python3
"""Build a review-only PDF from the pinned native CloudShop slide generators.
No lab execution, no secrets, no network fetches. Run on a trusted workstation.
Requires Python, python-pptx==1.0.2, PyMuPDF, Pillow, LibreOffice.
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile

import fitz
from PIL import Image, ImageDraw
from pptx import Presentation
import pptx

PLAN = 'teaching/consolidation/C05C_EXPORT_PLAN.json'
DAYS = [(1, 74), (75, 162), (163, 248)]
PRIVATE = ('GUIDE_FA.md', 'SCRIPT_FR.md', 'CORRECTION_FR.md', 'PREP_LAB.md',
           'QCM_C04E_8_CORRECTION_FR.md', 'QCM_CORRECTION_FR.md')

def need(ok, msg):
    if not ok:
        raise ValueError(msg)

def git_blob(data):
    return hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()

def pinned(root, rel, pin):
    p = (root / rel).resolve()
    need(p.is_relative_to(root) and p.is_file(), 'Invalid source: ' + rel)
    raw = p.read_bytes()
    need(git_blob(raw) == pin, 'Source pin mismatch: ' + rel)
    compile(raw, str(p), 'exec')
    return p

def slide_id(text):
    return [int(x) for x in re.findall(r'(?<!\w)S(\d{1,3})(?!\d)', text)]

def validate_plan(plan):
    units = plan['units']
    ids = [n for u in units for n in range(u['slides']['first'], u['slides']['last'] + 1)]
    need(len(units) == 28 and ids == list(range(1, 249)), 'Invalid 28-unit/248-slide plan')
    need(len({u['id'] for u in units}) == 28, 'Duplicate unit ID')
    for u in units:
        need(u['expected_count'] == u['slides']['last'] - u['slides']['first'] + 1, 'Unit count mismatch')
    return units

def check_pptx(path, ids):
    with zipfile.ZipFile(path) as z:
        need(z.testzip() is None, 'PPTX CRC failure')
        need(not any(re.fullmatch(r'ppt/notesSlides/notesSlide\d+\.xml', n) for n in z.namelist()), 'Unexpected private speaker notes')
        need(not any(n.startswith('ppt/comments/') for n in z.namelist()), 'Unexpected comments')
    p = Presentation(path)
    need(len(p.slides) == len(ids), 'PPTX slide count mismatch')
    need(abs(p.slide_width / p.slide_height - 16/9) < .001, 'Unexpected slide aspect')
    records = []
    for slide, n in zip(p.slides, ids):
        footer, texts, bounds = [], [], []
        for sh in slide.shapes:
            if sh.has_text_frame and sh.text.strip():
                texts.append(sh.text)
                if sh.top >= .90 * p.slide_height:
                    footer.extend(slide_id(sh.text))
                if sh.left < 0 or sh.top < 0 or sh.left + sh.width > p.slide_width or sh.top + sh.height > p.slide_height:
                    bounds.append(sh.name)
        need(footer == [n], 'PPTX footer ID mismatch S%02d: %s' % (n, footer))
        need(not any(x.lower() in '\n'.join(texts).lower() for x in PRIVATE), 'Private resource reference in S%02d' % n)
        records.append({'slide': 'S%02d' % n, 'shapes': len(slide.shapes), 'text_shapes': len(texts),
                        'pptx_textbox_bounds_warning': '; '.join(bounds), 'visual_review': 'PENDING_HUMAN'})
    return records

def check_pdf(doc, ids, records):
    need(len(doc) == len(ids), 'PDF page count mismatch')
    for page, n, rec in zip(doc, ids, records):
        need(abs(page.rect.width / page.rect.height - 16/9) < .005, 'PDF aspect mismatch')
        footer = page.get_text(clip=fitz.Rect(0, page.rect.height * .90, page.rect.width, page.rect.height))
        need(n in slide_id(footer), 'PDF footer ID missing S%02d' % n)
        content = page.get_text()
        need(len(content.strip()) > 40, 'Unexpected blank page S%02d' % n)
        need(not any(x.lower() in content.lower() for x in PRIVATE), 'Private reference in PDF S%02d' % n)
        rec['pdf_text_chars'] = len(content)
        rec['pdf_links'] = len(page.get_links())

def build(root, out, office):
    need(pptx.__version__ == '1.0.2', 'python-pptx 1.0.2 required')
    plan = json.loads((root / PLAN).read_text(encoding='utf-8'))
    units = validate_plan(plan)
    pins = {}
    for u in units:
        for rel, pin in [(u['source'], u['source_git_blob'])] + [(d['path'], d['git_blob']) for d in u['dependencies']]:
            need(pins.get(rel, pin) == pin, 'Conflicting source pins')
            pins[rel] = pin
    for rel, pin in pins.items():
        pinned(root, rel, pin)
    need(len(pins) == 29, 'Expected 29 distinct source files')
    need(not out.exists() and not out.is_relative_to(root), 'Output must be a new directory outside the source tree')
    out.mkdir(parents=True)
    merged = fitz.open()
    rows, toc = [], []
    for u in units:
        unit = out / 'units' / u['id']
        unit.mkdir(parents=True)
        ids = list(range(u['slides']['first'], u['slides']['last'] + 1))
        subprocess.run([sys.executable, str(root / u['source']), str(unit)] + [str(root / d['path']) for d in u['dependencies']], cwd=unit, check=True, timeout=120)
        decks = list(unit.glob('*.pptx'))
        need(len(decks) == 1, 'Expected one PPTX per unit')
        rec = check_pptx(decks[0], ids)
        svgs = sorted(unit.glob('S*.svg'), key=lambda p: int(p.stem[1:]))
        need([int(p.stem[1:]) for p in svgs] == ids, 'SVG ID mismatch')
        for svg in svgs:
            ET.parse(svg)
        subprocess.run([office, '-env:UserInstallation=' + (out/'lo-profile').as_uri(), '--headless', '--convert-to', 'pdf', '--outdir', str(unit), str(decks[0])], check=True, timeout=180, capture_output=True)
        pdf = decks[0].with_suffix('.pdf')
        need(pdf.is_file(), 'LibreOffice produced no PDF')
        with fitz.open(pdf) as doc:
            check_pdf(doc, ids, rec)
            if ids[0] in [x[0] for x in DAYS]:
                toc.append([1, 'Jour %d' % (1 + [x[0] for x in DAYS].index(ids[0])), len(merged) + 1])
            toc.append([2, u['id'] + ' — S%02d–S%02d' % (ids[0], ids[-1]), len(merged) + 1])
            merged.insert_pdf(doc)
        for row in rec:
            row['unit'] = u['id']
        rows.extend(rec)
        print('UNIT_OK', u['id'], ids[0], ids[-1], flush=True)
    need(len(merged) == 248, 'Merged page count mismatch')
    merged.set_toc(toc)
    merged.set_metadata({'title': 'Kubernetes — CloudShop — Support de formation', 'subject': 'Version de relecture, validation des TP en cours', 'author': '', 'creator': 'CloudShop C05c'})
    target = out / 'Kubernetes_Support_de_formation_RELECTURE.pdf'
    merged.save(target, garbage=4, deflate=True)
    merged.close()
    review = out / 'visual_review'
    review.mkdir()
    with fitz.open(target) as doc:
        check_pdf(doc, list(range(1, 249)), rows)
        for start in range(0, len(doc), 8):
            canvas = Image.new('RGB', (1320, 1536), '#e6ebef')
            draw = ImageDraw.Draw(canvas)
            for i in range(start, min(start + 8, len(doc))):
                p = doc[i]
                pix = p.get_pixmap(matrix=fitz.Matrix(640/p.rect.width, 640/p.rect.width), alpha=False)
                im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
                x, y = 10 + ((i-start) % 2)*655, 10 + ((i-start)//2)*380
                canvas.paste(im, (x, y+17))
                draw.text((x+4, y+1), 'S%02d' % (i+1), fill='#172b3b')
            canvas.save(review / ('S%02d-S%02d.png' % (start+1, min(start+8,len(doc)))))
    with (out / 'review_inventory.csv').open('w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0])); writer.writeheader(); writer.writerows(rows)
    report = {'status':'RENDERED_PENDING_VISUAL_REVIEW', 'slides':len(rows), 'units':len(units), 'pinned_sources':len(pins), 'pdf_sha256':hashlib.sha256(target.read_bytes()).hexdigest(), 'visual_review':'PENDING_HUMAN', 'runtime_tp':'NOT_TESTED'}
    (out / 'build_result.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(report), flush=True)
    return target

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source-root', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    p.add_argument('--soffice', default=shutil.which('soffice') or shutil.which('libreoffice'))
    args = p.parse_args()
    need(args.soffice, 'LibreOffice executable missing')
    build(args.source_root.resolve(), args.output.resolve(), args.soffice)

if __name__ == '__main__':
    main()
