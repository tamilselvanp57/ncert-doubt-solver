from pathlib import Path
import chromadb

BASE_DIR = Path(__file__).resolve().parents[2]

def load_collection(class_id: int):
    client = chromadb.PersistentClient(
        path=str(BASE_DIR / f"data/class_{class_id}/vector_db")
    )
    return client.get_collection(name=f"class_{class_id}_ncert")
