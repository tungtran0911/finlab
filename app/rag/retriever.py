from sentence_transformers import SentenceTransformer
import faiss
import json
from pathlib import Path

class Retriever:
    def __init__(self, index_path="app/rag/index.faiss", meta_path="app/rag/meta.json"):
        """Khởi tạo retriever với FAISS index"""
        self.model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
        
        if not Path(index_path).exists() or not Path(meta_path).exists():
            raise FileNotFoundError("Index files not found. Run 'make build-index' first.")
        
        self.index = faiss.read_index(index_path)
        self.meta = json.load(open(meta_path, encoding="utf-8"))

    def retrieve(self, query, k=4):
        """Tìm kiếm các chunks liên quan đến query"""
        q = self.model.encode([query], normalize_embeddings=True)
        D, I = self.index.search(q, k)
        hits = []
        for rank, i in enumerate(I[0]):
            m = self.meta[str(i)]
            hits.append({
                "rank": rank+1, 
                "source": m["source"], 
                "preview": m["preview"],
                "score": float(D[0][rank])
            })
        return hits
