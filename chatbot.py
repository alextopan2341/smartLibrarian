from openai import OpenAI
from dotenv import load_dotenv
import chromadb
from chromadb.utils.embedding_functions import OpenAIEmbeddingFunction
import os

# 1. Setup
load_dotenv()
openai_api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=openai_api_key)

chroma_client = chromadb.Client()
embedding_fn = OpenAIEmbeddingFunction(model_name="text-embedding-3-small")
collection = chroma_client.get_or_create_collection("book_summaries", embedding_function=embedding_fn)

# 2. Funcție de căutare permisivă
def search_books_multi(query):
    keywords = [kw.strip() for kw in query.replace("Themes:", "").split(",")]
    found = {}

    for keyword in keywords:
        print(f"\n🔎 Caut pentru: {keyword}")
        results = collection.query(query_texts=[f"Themes: {keyword}"], n_results=2)

        if results["metadatas"] and results["metadatas"][0]:
            for i, meta in enumerate(results["metadatas"][0]):
                title = meta["title"]
                if title not in found:
                    found[title] = results["documents"][0][i]

    return list(found.items())

# 3. CLI loop
print("📚 Bun venit la Smart Librarian! Pune o întrebare (Ctrl+C pentru ieșire).")

while True:
    try:
        user_input = input("\n👤 Tu: ")

        # 4. Tradu întrebarea în teme
        translation_response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "Translate the following book-related question into an English theme list like 'Themes: magic, friendship, courage'. Use only English."},
                {"role": "user", "content": user_input}
            ]
        )

        translated_query = translation_response.choices[0].message.content.strip()
        print(f"🌐 Traducere GPT: {translated_query}")

        # 5. Caută în Chroma folosind fiecare keyword
        results = search_books_multi(translated_query)

        if not results:
            print("❌ Nu am găsit nicio potrivire în Chroma. Întreb GPT direct...")

            fallback_response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "Ești un bibliotecar AI care recomandă cărți pe baza descrierii."},
                    {"role": "user", "content": f"Recomandă o carte despre: {user_input}"}
                ]
            )

            print(f"\n🤖 Recomandare directă GPT: {fallback_response.choices[0].message.content}")
            continue

        # 6. Selectăm prima carte potrivită
        matched_title = results[0][0]

        prompt = f"Recomandă o carte pentru cineva care caută: '{user_input}'. Recomandarea este: '{matched_title}'."
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "Ești un bibliotecar AI care recomandă cărți în mod conversațional."},
                {"role": "user", "content": prompt}
            ]
        )

        print(f"\n🤖 Smart Librarian: {response.choices[0].message.content}")
        print(f"\n📘 Detalii complete pentru „{matched_title}”:")
        from generate_summary_tool import get_summary_by_title
        print(get_summary_by_title(matched_title))

    except KeyboardInterrupt:
        print("\n👋 La revedere!")
        break
