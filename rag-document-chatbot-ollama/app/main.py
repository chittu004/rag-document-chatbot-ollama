import html
import re
from string import Template

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from qdrant_client import QdrantClient
from fastembed.embedding import TextEmbedding
import requests

# ----------------------------------
# CONFIG
# ----------------------------------
COLLECTION_NAME = "documents"
QDRANT_HOST = "localhost"
QDRANT_PORT = 6333

VECTOR_NAME = "embedding"
TOP_K = 8   # FASTEST good-quality retrieval

OLLAMA_URL = "http://localhost:11434"
OLLAMA_MODEL = "gemma3:4b"  # FASTEST high-quality model

OLLAMA_OPTIONS = {
    "num_ctx": 2048,
    "temperature": 0.2,
    "top_p": 0.9,
    "num_predict": 700   # adjust for more/less detail
}

# ----------------------------------
# INIT
# ----------------------------------
app = FastAPI()

client = QdrantClient(host=QDRANT_HOST, port=QDRANT_PORT)
embedder = TextEmbedding()   # FASTEST embedding engine

# ----------------------------------
# PROMPT
# ----------------------------------
PROMPT_TMPL = Template("""
You are a helpful assistant. Use ALL the context below to answer fully.

Write a DETAILED multi-paragraph response.

Context:
${context}

Question:
${question}

Answer:
""")

# ----------------------------------
# SEARCH + LLM
# ----------------------------------
def get_answer(question: str):

    # FastEmbed embedding (super fast)
    qvec = next(embedder.embed([question]))

    # Qdrant search
    try:
        res = client.query_points(
            collection_name=COLLECTION_NAME,
            query=qvec,
            using=VECTOR_NAME,
            with_payload=True,
            limit=TOP_K,
        )
        hits = res.points
    except Exception as e:
        return f"Qdrant error: {e}", []

    if not hits:
        return "No relevant info found.", []

    context = ""
    refs = []
    seen = set()

    for hit in hits:
        p = hit.payload
        txt = p.get("text", "")
        fn = p.get("file_name", "?")
        pg = p.get("page_number", "?")

        context += txt + "\n\n"
        ref = f"{fn} - Page {pg}"
        if ref not in seen:
            seen.add(ref)
            refs.append(ref)

    prompt = PROMPT_TMPL.substitute(context=context, question=question)

    # Call Ollama
    try:
        response = requests.post(
            f"{OLLAMA_URL}/api/generate",
            json={
                "model": OLLAMA_MODEL,
                "prompt": prompt,
                "stream": False,
                "options": OLLAMA_OPTIONS
            },
            timeout=120
        )
        response.raise_for_status()
        answer = response.json().get("response", "")
    except Exception as e:
        answer = f"LLM error: {e}"

    return answer, refs

# ----------------------------------
# HTML UI
# ----------------------------------
html_template = Template("""
<!DOCTYPE html>
<html>
<head>
<title>RAG Chatbot</title>
<style>
body { font-family: Arial; padding: 30px; }
input[type=text] { width: 60%; padding: 8px; }
input[type=submit] { padding: 8px 16px; }
pre { background: #f4f4f4; padding: 15px; }
</style>
</head>
<body>
<h2>RAG Chatbot</h2>
<form method="post">
<input type="text" name="question" placeholder="Ask a question..." />
<input type="submit" value="Ask" />
</form>
$result
</body>
</html>
""")

# ----------------------------------
# ROUTES
# ----------------------------------
@app.get("/", response_class=HTMLResponse)
async def home():
    return html_template.substitute(result="")

@app.post("/", response_class=HTMLResponse)
async def ask(request: Request):
    form = await request.form()
    q = form.get("question", "").strip()

    if not q:
        return html_template.substitute(result="<p>Please ask something.</p>")

    answer, refs = get_answer(q)

    answer_html = html.escape(answer).replace("\n", "<br>")
    ref_html = "; ".join(refs)

    result_block = f"<h3>Answer:</h3><pre>{answer_html}</pre>"
    result_block += f"<p><b>References:</b> {ref_html}</p>"

    return html_template.substitute(result=result_block)