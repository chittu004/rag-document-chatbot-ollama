import os
from uuid import uuid4
from typing import List, Iterable, Tuple

from PyPDF2 import PdfReader
from qdrant_client import QdrantClient, models
from fastembed.embedding import TextEmbedding

# ----------------------------------
# CONFIG
# ----------------------------------
PDF_DIR = "pdfs"
COLLECTION_NAME = "documents"
VECTOR_NAME = "embedding"

CHUNK_SIZE = 800
CHUNK_OVERLAP = 120
BATCH_SIZE = 256

QDRANT_HOST = "localhost"
QDRANT_PORT = 6333

# ----------------------------------
# HELPERS
# ----------------------------------

def collection_exists(client, name: str) -> bool:
    try:
        cols = client.get_collections()
        return any(c.name == name for c in cols.collections)
    except:
        return False

def split_text(text: str, size: int, overlap: int) -> List[str]:
    text = " ".join(text.split())
    chunks = []
    i = 0
    n = len(text)
    while i < n:
        end = min(i + size, n)
        chunk = text[i:end]
        if len(chunk.strip()) > 50:
            chunks.append(chunk)
        if end == n:
            break
        i = max(end - overlap, 0)
    return chunks

def iter_pdf_chunks(pdf_path: str) -> Iterable[Tuple[str, int, str]]:
    file_name = os.path.basename(pdf_path)
    reader = PdfReader(pdf_path)
    for page_num, page in enumerate(reader.pages, start=1):
        txt = page.extract_text() or ""
        for chunk in split_text(txt, CHUNK_SIZE, CHUNK_OVERLAP):
            yield file_name, page_num, chunk

# ----------------------------------
# MAIN
# ----------------------------------

def main():
    client = QdrantClient(host=QDRANT_HOST, port=QDRANT_PORT)
    embedder = TextEmbedding()

    # Load chunks
    all_records = []
    for fname in os.listdir(PDF_DIR):
        if fname.lower().endswith(".pdf"):
            for rec in iter_pdf_chunks(os.path.join(PDF_DIR, fname)):
                all_records.append(rec)

    if not all_records:
        print("No valid text found.")
        return

    # First batch to detect dimension
    first_batch = all_records[:min(len(all_records), BATCH_SIZE)]
    first_texts = [x[2] for x in first_batch]
    first_vectors = [vec for vec in embedder.embed(first_texts)]
    dim = len(first_vectors[0])

    # Create collection if needed
    if not collection_exists(client, COLLECTION_NAME):
        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config={
                VECTOR_NAME: models.VectorParams(
                    size=dim,
                    distance=models.Distance.COSINE
                )
            }
        )

    total = 0

    def upsert_batch(records, vectors):
        nonlocal total
        points = []
        for (file_name, page_num, text), vec in zip(records, vectors):
            points.append(
                models.PointStruct(
                    id=str(uuid4()),
                    vector={VECTOR_NAME: vec},
                    payload={
                        "text": text,
                        "file_name": file_name,
                        "page_number": page_num
                    }
                )
            )
        client.upsert(collection_name=COLLECTION_NAME, points=points)
        total += len(points)

    upsert_batch(first_batch, first_vectors)

    # Remaining
    idx = len(first_batch)
    while idx < len(all_records):
        batch = all_records[idx:idx+BATCH_SIZE]
        texts = [x[2] for x in batch]
        vectors = [vec for vec in embedder.embed(texts)]
        upsert_batch(batch, vectors)
        idx += BATCH_SIZE

    print(f"Ingestion completed: {total} chunks added.")


if __name__ == "__main__":
    main()