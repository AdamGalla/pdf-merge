import os
import fitz  # pip install pymupdf
import numpy as np

# Change the working directory
os.chdir('./pdfs/SNS')

def extract_headers(doc,
                    percentile=90,
                    top_pct=0.25,
                    min_chars=3,
                    skip_first=False):
    """
    Return a TOC list [(level, text, page), …] by measuring *bbox height*,
    not PDF font size.

    percentile   treat lines taller than this global percentile as candidates
    top_pct      additionally require that the line's vertical mid-point
                  lies in the top_pct fraction of the page height
    min_chars    ignore tiny fragments such as footnote markers
    skip_first   skip first candidate (useful if page 1 has a title you
                  dont want as TOC level 1)
    """
    # Pass 1 ─ gather every line’s physical height
    line_heights = []
    line_info    = []        # keep (height, y_mid, text, page_no) for pass 2

    for p_no, page in enumerate(doc, start=1):
        ph = page.rect.height
        for block in page.get_text("dict")["blocks"]:
            if block.get("type") != 0:                      # skip images
                continue
            for line in block["lines"]:
                # compute the physical height of this *line*
                spans = line["spans"]
                if not spans:
                    continue
                h = max(s["bbox"][3] - s["bbox"][1] for s in spans)
                y_mid = 0.5 * (spans[0]["bbox"][1] + spans[0]["bbox"][3])
                txt = "".join(s["text"] for s in spans).strip()
                if len(txt) >= min_chars:
                    line_heights.append(h)
                    line_info.append((h, y_mid / ph, txt, p_no))

    if not line_heights:
        return []

    # global threshold based on the chosen percentile
    height_cut = np.percentile(line_heights, percentile)

    toc, skipped = [], False
    for h, y_rel, txt, p_no in line_info:
        if h >= height_cut and y_rel <= top_pct:
            if skip_first and not skipped:
                skipped = True
                continue
            toc.append((1, txt, p_no))

    return toc

def extract_bookmarks(filepath: str):
    doc = fitz.open(filepath)
    toc = extract_headers(doc, skip_first=True)
    if toc:
        doc.set_toc(toc)  # type: ignore
        output_dir = "WB"
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, os.path.basename(filepath))
        doc.save(output_path)
        print(f"Success extracting bookmarks for file: {filepath}")
    else:
        print(f"No headers found for file: {filepath}")


for file in os.listdir():
    if file.endswith(".pdf"):
        extract_bookmarks(file)