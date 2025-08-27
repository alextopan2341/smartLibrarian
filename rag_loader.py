import chromadb
from chromadb.utils.embedding_functions import OpenAIEmbeddingFunction
from dotenv import load_dotenv
import os

# 1. Încarcă cheia OpenAI din .env
load_dotenv()
openai_api_key = os.getenv("CHROMA_OPENAI_API_KEY")

# 2. Creează clientul Chroma
client = chromadb.Client()

# 3. Creează funcția de embedding (nu mai e nevoie să trimiți cheia explicit)
embedding_fn = OpenAIEmbeddingFunction(
    model_name="text-embedding-3-small"
)

# 4. Creează/încarcă colecția
collection = client.get_or_create_collection("book_summaries", embedding_function=embedding_fn)

# 5. Încarcă fișierul cu rezumate și procesează
def load_book_summaries(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    summaries = content.split("## Title:")
    docs = []

    for block in summaries:
        block = block.strip()
        if not block:
            continue
        lines = block.split("\n", 1)
        if len(lines) < 2:
            continue
        title = lines[0].strip()
        summary = lines[1].strip()
        docs.append((title, summary))

    return docs

# 6. Populează colecția
docs = load_book_summaries("book_summaries.md")

client.delete_collection("book_summaries")
collection = client.get_or_create_collection("book_summaries", embedding_function=embedding_fn)

for i, (title, summary) in enumerate(docs):
    collection.add(
        documents=[summary],
        metadatas=[{"title": title}],
        ids=[f"book_{i}"]
    )

print(f"✅ {len(docs)} documente au fost adăugate în colecția 'book_summaries'.")

# 7. Afișează toate documentele salvate – DEBUG
all_docs = collection.get()

print("\n📚 Documente în colecție (pentru verificare):")
for i in range(len(all_docs["documents"])):
    print(f"\n📖 ID: {all_docs['ids'][i]}")
    print(f"Title: {all_docs['metadatas'][i]['title']}")
    print(f"Summary (truncat): {all_docs['documents'][i][:100]}...")
