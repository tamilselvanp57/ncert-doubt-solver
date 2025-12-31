import json
from pathlib import Path
import chromadb
from backend.embeddings.embedder import embed_texts

BASE_DIR = Path(__file__).resolve().parents[2]

def build_index_for_class(class_id: int):
    chunks_dir = BASE_DIR / f"data/class_{class_id}/chunks"
    
    chunk_files = list(chunks_dir.glob("*.jsonl"))
    if not chunk_files:
        print(f"No chunk files found in {chunks_dir}")
        return
    
    print(f"Found {len(chunk_files)} chunk files for class {class_id}")
    
    client = chromadb.PersistentClient(
        path=str(BASE_DIR / f"data/class_{class_id}/vector_db")
    )
    collection = client.get_or_create_collection(name=f"class_{class_id}_ncert")

    documents, metadatas, ids = [], [], []
    
    total_chunks = 0
    for path in chunk_files:
        with path.open(encoding="utf-8") as f:
            for line_num, line in enumerate(f, 1):
                rec = json.loads(line.strip())
                documents.append(rec["text"])
                metadatas.append(rec["metadata"])
                ids.append(rec["id"])
                total_chunks += 1
    
    if not documents:
        print("No valid chunks found!")
        return
    
    print(f"Processing {len(documents)} chunks...")
    embeddings = embed_texts(documents)
    
    collection.add(
        ids=ids,
        documents=documents,
        metadatas=metadatas,
        embeddings=embeddings,
    )
    print(f"✅ Indexed {len(documents)} chunks for class {class_id}")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--class_id", type=int, required=True)
    args = parser.parse_args()
    build_index_for_class(args.class_id)
