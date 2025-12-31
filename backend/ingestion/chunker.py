import json
import os
from pathlib import Path
from langchain_text_splitters import TokenTextSplitter
import argparse

BASE_DIR = Path(__file__).resolve().parents[2]

CHUNK_SIZE = 400
CHUNK_OVERLAP = 50

def build_metadata(class_id: int, source_name: str):
    subject = source_name.split('_')[0].capitalize()
    return {
        "class": class_id,
        "subject": subject,
        "chapter": "Unknown",
        "language": "English",
        "page": -1,
        "source": source_name,
    }

def chunk_file(class_id: int, txt_path: Path, out_dir: Path):
    try:
        text = txt_path.read_text(encoding="utf-8")
        splitter = TokenTextSplitter(chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP)
        chunks = splitter.split_text(text)

        records = []
        for i, chunk in enumerate(chunks):
            if len(chunk.strip()) > 20:  # Skip tiny chunks
                meta = build_metadata(class_id, txt_path.name)
                rec = {
                    "id": f"{txt_path.stem}_chunk_{i}",
                    "text": chunk.strip(),
                    "metadata": meta,
                }
                records.append(rec)

        if records:
            out_path = out_dir / (txt_path.stem + "_chunks.jsonl")
            with out_path.open("w", encoding="utf-8") as f:
                for rec in records:
                    f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            print(f"Saved {len(records)} chunks -> {out_path}")
        else:
            print(f"No valid chunks from {txt_path.name}")
    except Exception as e:
        print(f"⚠️ Skipped {txt_path}: {e}")

def chunk_for_class(class_id: int):
    in_dir = BASE_DIR / f"data/class_{class_id}/extracted_text"
    out_dir = BASE_DIR / f"data/class_{class_id}/chunks"
    out_dir.mkdir(parents=True, exist_ok=True)

    txt_count = 0
    for txt_file in in_dir.glob("*.txt"):
        chunk_file(class_id, txt_file, out_dir)
        txt_count += 1
    
    print(f"✅ Processed {txt_count} text files for class {class_id}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--class_id", type=int, required=True)
    args = parser.parse_args()
    chunk_for_class(args.class_id)
