import os
from pathlib import Path
from pypdf import PdfReader
import argparse

BASE_DIR = Path(__file__).resolve().parents[2]  # project root

def extract_text_for_class(class_id: int):
    pdf_dir = BASE_DIR / f"data/class_{class_id}/pdfs"
    out_dir = BASE_DIR / f"data/class_{class_id}/extracted_text"
    out_dir.mkdir(parents=True, exist_ok=True)

    # Handle subfolders like pdfs/science/, pdfs/maths/
    pdf_count = 0
    skipped_count = 0
    
    for root, dirs, files in os.walk(pdf_dir):
        for pdf_file in [f for f in files if f.endswith('.pdf')]:
            pdf_path = Path(root) / pdf_file
            
            try:
                reader = PdfReader(pdf_path)
                all_text = []
                
                for page_num, page in enumerate(reader.pages, start=1):
                    text = page.extract_text() or ""
                    all_text.append(f"[PAGE {page_num}]\n{text}\n")
                
                # Use subject folder name in output filename
                subject = Path(root).name
                out_filename = f"{subject}_{Path(pdf_file).stem}.txt"
                out_path = out_dir / out_filename
                out_path.write_text("\n".join(all_text), encoding="utf-8")
                print(f"✅ Saved {out_path}")
                pdf_count += 1
                
            except Exception as e:
                print(f"⚠️ Skipped {pdf_path}: {str(e)[:100]}...")
                skipped_count += 1
    
    print(f"✅ Extracted {pdf_count} PDFs for class {class_id} (skipped {skipped_count})")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--class_id", type=int, required=True)
    args = parser.parse_args()
    extract_text_for_class(args.class_id)
