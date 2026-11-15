"""Render a .pptx with headless LibreOffice at 192 dpi (1 px = 1 reference
pixel) and paste a crop of it next to the same crop of the reference.

    python3 compare_with_reference.py deck.pptx reference.jpg out.png [x0 y0 x1 y1]
"""
import os
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw

REF_W, REF_H = 2576, 1438


def strip_glue(pptx, out):
    """Copy of the deck with the connector glue references removed.

    PowerPoint draws every connector from its stored coordinates.  LibreOffice
    instead re-routes glued connectors itself and does not know the custom
    connection sites of freeform shapes, so it would draw those lines somewhere
    else.  Rendering the glue-less copy shows the stored geometry, i.e. what
    PowerPoint shows on opening the file."""
    import re
    import zipfile

    with zipfile.ZipFile(pptx) as zin, zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename.startswith("ppt/slides/slide") and item.filename.endswith(".xml"):
                data = re.sub(rb"<a:(stCxn|endCxn)[^>]*/>", b"", data)
            zout.writestr(item, data)


def render(pptx, dpi=192):
    soffice = os.environ.get("SOFFICE", "libreoffice").split()
    with tempfile.TemporaryDirectory() as tmp:
        plain = os.path.join(tmp, os.path.basename(pptx))
        strip_glue(pptx, plain)
        pptx = plain
        subprocess.run(soffice + ["--headless", "--convert-to", "pdf", "--outdir", tmp, pptx], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        base = os.path.join(tmp, os.path.splitext(os.path.basename(pptx))[0])
        subprocess.run(["pdftoppm", "-png", "-r", str(dpi), "-singlefile", base + ".pdf", base], check=True)
        return Image.open(base + ".png").convert("RGB").copy()


def main():
    pptx, ref_path, out = sys.argv[1:4]
    box = tuple(int(v) for v in sys.argv[4:8]) if len(sys.argv) >= 8 else (0, 0, REF_W, REF_H)
    ren = render(pptx)
    ren.save(os.path.splitext(pptx)[0] + ".png")  # full-slide render, 192 dpi
    ref = Image.open(ref_path).convert("RGB").resize((REF_W, REF_H), Image.LANCZOS)
    full = Image.new("RGB", (REF_W, REF_H), "white")
    full.paste(ren, (0, 0))  # render is 2560 x 1440: same px grid as the reference (px / 192)
    a, b = ref.crop(box), full.crop(box)
    gap = 30
    sheet = Image.new("RGB", (a.width * 2 + gap, a.height + 44), "white")
    sheet.paste(a, (0, 44))
    sheet.paste(b, (a.width + gap, 44))
    d = ImageDraw.Draw(sheet)
    d.text((8, 12), "REFERENCE", fill=(0, 0, 0))
    d.text((a.width + gap + 8, 12), "PPTX (LibreOffice render)", fill=(0, 0, 0))
    sheet.save(out)
    print("wrote", out, sheet.size)


if __name__ == "__main__":
    main()
