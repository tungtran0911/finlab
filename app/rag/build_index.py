from sentence_transformers import SentenceTransformer
import faiss
import os
import json
from pathlib import Path

KB_DIR = "app/rag/kb"
INDEX_PATH = "app/rag/index.faiss"
META_PATH = "app/rag/meta.json"

def load_docs():
    """Load tài liệu từ thư mục kb"""
    docs = []
    kb_path = Path(KB_DIR)
    if not kb_path.exists():
        print(f"Thư mục {KB_DIR} không tồn tại")
        return docs
    
    for fn in os.listdir(KB_DIR):
        if fn.lower().endswith((".md",".txt")):
            with open(os.path.join(KB_DIR, fn), "r", encoding="utf-8", errors="ignore") as f:
                text = f.read()
            docs.append({"id": fn, "text": text})
    return docs

def chunk(text, size=800, overlap=120):
    """Chia text thành các chunks"""
    chunks = []
    i = 0
    while i < len(text):
        chunks.append(text[i:i+size])
        i += max(size-overlap, 1)
    return chunks

def build():
    """Build FAISS index từ tài liệu"""
    docs = load_docs()
    if not docs:
        print("Không có tài liệu để build index")
        return
    
    print(f"Loading model...")
    model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    
    chunks, meta = [], {}
    for d in docs:
        cs = chunk(d["text"])
        for c in cs:
            meta[len(chunks)] = {"source": d["id"], "preview": c[:200]}
            chunks.append(c)
    
    print(f"Encoding {len(chunks)} chunks...")
    embs = model.encode(chunks, normalize_embeddings=True, convert_to_numpy=True)
    
    print("Building FAISS index...")
    index = faiss.IndexFlatIP(embs.shape[1])
    index.add(embs)
    
    # Tạo thư mục nếu chưa có
    Path(INDEX_PATH).parent.mkdir(parents=True, exist_ok=True)
    
    faiss.write_index(index, INDEX_PATH)
    json.dump(meta, open(META_PATH,"w",encoding="utf-8"))
    print(f"Built index on {len(chunks)} chunks.")

if __name__ == "__main__":
    build()
