from sentence_transformers import SentenceTransformer

_model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")

def embed_texts(texts: list[str]):
    return _model.encode(texts, convert_to_numpy=True).tolist()
