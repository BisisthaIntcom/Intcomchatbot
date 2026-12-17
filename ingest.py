"""
Ingest Intcom Systems corpus into ChromaDB.
Run once (or re-run to refresh):  python ingest.py
"""
import hashlib
import re
import sys
import chromadb

# Config must be imported first so GEMINI_API_KEY is set via dotenv
from config import CHROMA_DIR, COLLECTION_NAME, GEMINI_API_KEY
from embedder import GeminiEmbedder
from intcom_corpus import CORPUS


def _chunk(text: str, max_chars: int = 1500, overlap: int = 150) -> list[str]:
    text = re.sub(r"\s+", " ", text).strip()
    if len(text) <= max_chars:
        return [text]
    chunks, start = [], 0
    while start < len(text):
        end = min(start + max_chars, len(text))
        if end < len(text):
            last_period = text.rfind(". ", start, end)
            if last_period > start + max_chars // 2:
                end = last_period + 1
        chunk = text[start:end].strip()
        if len(chunk) > 50:
            chunks.append(chunk)
        if end >= len(text):
            break
        start = max(start + 1, end - overlap)
    return chunks


def _make_id(doc_id: str, chunk_i: int) -> str:
    return hashlib.md5(f"{doc_id}::{chunk_i}".encode()).hexdigest()[:20]


def main():
    if not GEMINI_API_KEY:
        print("ERROR: GEMINI_API_KEY not set. Check TPF .env path in config.py")
        sys.exit(1)

    CHROMA_DIR.mkdir(parents=True, exist_ok=True)
    client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    ef = GeminiEmbedder(task_type="RETRIEVAL_DOCUMENT")

    col = client.get_or_create_collection(
        name=COLLECTION_NAME,
        embedding_function=ef,
        metadata={"hnsw:space": "cosine"},
    )

    ids, docs, metas = [], [], []
    for entry in CORPUS:
        for i, chunk in enumerate(_chunk(entry["text"])):
            ids.append(_make_id(entry["id"], i))
            docs.append(chunk)
            metas.append({
                "doc_id": entry["id"],
                "topic":  entry["topic"],
                "chunk":  i,
                "source": "intcomsystems.com",
            })

    # Upsert in batches of 50 (Gemini rate limits)
    batch_size = 50
    total = 0
    for i in range(0, len(ids), batch_size):
        b_ids   = ids[i:i + batch_size]
        b_docs  = docs[i:i + batch_size]
        b_metas = metas[i:i + batch_size]
        col.upsert(ids=b_ids, documents=b_docs, metadatas=b_metas)
        total += len(b_ids)
        print(f"  Upserted {total}/{len(ids)} chunks …")

    print(f"\nDone. Collection '{COLLECTION_NAME}' now has {col.count()} chunks.")


if __name__ == "__main__":
    main()
