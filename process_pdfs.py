import sys
import fitz  # PyMuPDF
from pathlib import Path
import json
from statistics import mean
from langdetect import detect
import os
def extract_title(page):
    blocks = page.get_text("dict")["blocks"]
    candidates = []
    for block in blocks:
        if "lines" in block:
            for line in block["lines"]:
                for span in line["spans"]:
                    text = span["text"].strip()
                    if len(text) > 3:
                        candidates.append({
                            "text": text,
                            "size": span["size"],
                            "bold": "bold" in span.get("font", "").lower()
                        })
    candidates.sort(key=lambda x: (x["size"], x["bold"]), reverse=True)
    return candidates[0]["text"] if candidates else ""

def extract_all_spans(doc):
    spans = []
    for page_num, page in enumerate(doc):
        blocks = page.get_text("dict")["blocks"]
        for block in blocks:
            if "lines" in block:
                for line in block["lines"]:
                    for span in line["spans"]:
                        text = span["text"].strip()
                        if len(text) <= 3:
                            continue
                        try:
                            lang = detect(text)
                        except:
                            lang = "unknown"

                        spans.append({
                            "text": text,
                            "size": span["size"],
                            "font": span.get("font", ""),
                            "bold": "bold" in span.get("font", "").lower(),
                            "lang": lang,
                            "page": page_num + 1
                        })
    return spans

def classify_headings(spans, title_text):
    # Estimate body font size using longer spans
    body_texts = [s["size"] for s in spans if len(s["text"]) > 30]
    body_mean = mean(body_texts) if body_texts else 10.0

    headings = []
    for span in spans:
        text = span["text"]
        size = span["size"]
        bold = span["bold"]
        lang = span["lang"]
        page = span["page"]

        if text == title_text:
            continue
        if len(text) > 100 or text.endswith("."):
            continue

        if size >= body_mean + 4 and bold:
            level = "H1"
        elif size >= body_mean + 2 and bold:
            level = "H2"
        elif size >= body_mean + 1:
            level = "H3"
        else:
            continue

        headings.append({
            "heading": text,
            "level": level,
            "page": page,
            "lang": lang
        })

    return headings

def process_pdf(pdf_path):
    doc = fitz.open(pdf_path)
    title = extract_title(doc[0])
    spans = extract_all_spans(doc)
    headings = classify_headings(spans, title)

    return {
        "title": title,
        "outline": headings
    }

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 input.py <path_to_pdf>")
        return

    pdf_path = sys.argv[1]
    result = process_pdf(pdf_path)

    # Create output folder if it doesn't exist
    # Save to: Challenge_1a/sample_dataset/outputs/your_file.json
    output_dir = Path("sample_dataset") / "outputs"
    os.makedirs(output_dir, exist_ok=True)

    output_filename = Path(pdf_path).stem + ".json"
    output_path = output_dir / output_filename


    # Write JSON to the output file
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)

    print(f" Output written to {output_path}")


if __name__ == "__main__":
    main()

