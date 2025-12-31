from backend.vector_db.db_loader import load_collection

def test_query(class_id: int, query: str):
    coll = load_collection(class_id)
    result = coll.query(
        query_texts=[query],
        n_results=3,
    )
    for doc, meta in zip(result["documents"][0], result["metadatas"][0]):
        print("----")
        print(meta)
        print(doc[:400], "...\n")

if __name__ == "__main__":
    test_query(10, "What is Ohm's law?")
