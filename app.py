import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os
import chromadb
from chromadb.utils.embedding_functions import OpenAIEmbeddingFunction
from generate_summary_tool import get_summary_by_title
import speech_recognition as sr
import pyttsx3

# Îlncarcă variabilele din .env
load_dotenv()

# Setup OpenAI + Chroma
openai_api_key = os.getenv("OPENAIAPI_KEY")
client = OpenAI(api_key=openai_api_key)
chroma_client = chromadb.Client()
embedding_fn = OpenAIEmbeddingFunction(model_name="text-embedding-3-small")
collection = chroma_client.get_or_create_collection("book_summaries", embedding_function=embedding_fn)

# Funcție de căutare pe multiple teme
def search_books_multi(query):
    keywords = [kw.strip().lower() for kw in query.replace("themes:", "").split(",")]
    found = {}

    for keyword in keywords:
        results = collection.query(query_texts=[f"Themes: {keyword}"], n_results=3)

        if results["metadatas"] and results["metadatas"][0]:
            for i, meta in enumerate(results["metadatas"][0]):
                title = meta["title"]
                if title not in found:
                    found[title] = results["documents"][0][i]

    return list(found.items())

# Funcție pentru recunoaștere vocală
@st.cache_resource(show_spinner=False)
def recognize_speech():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        with st.spinner("🎤 Ascult... vorbeste acum..."):
            audio = recognizer.listen(source, timeout=5)
        try:
            text = recognizer.recognize_google(audio, language="ro-RO")
            return text
        except sr.UnknownValueError:
            return "Nu am înțeles. Te rog încearcă din nou."
        except sr.RequestError as e:
            return f"Eroare la serviciul de recunoaștere: {e}"

# Funcție pentru redare Text to Speech
def speak_text(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 160)
    engine.say(text)
    engine.runAndWait()

# Funcție pentru generare imagine reprezentativă
@st.cache_data(show_spinner=False)
def generate_image(prompt):
    try:
        image_response = client.images.generate(
            model="dall-e-3",
            prompt=prompt,
            size="512x512",
            quality="standard",
            n=1
        )
        return image_response.data[0].url
    except Exception as e:
        print(f"[EROARE IMAGE GENERATION] {e}")
        return None

# Interfață Streamlit
st.set_page_config(page_title="Smart Librarian AI")
st.title("📚 Smart Librarian - AI Book Recommender")
st.markdown("Pune o întrebare legată de o temă, gen sau idee literară.")

use_voice = st.checkbox("🎤 Activează Voice Mode")
use_tts = st.checkbox("🎧 Citește cu voce recomandarea")
show_image = st.checkbox("🌟 Generează imagine pentru carte")

if use_voice:
    if st.button("🎤 Vorbește acum"):
        user_input = recognize_speech()
        st.text_input("Ce fel de carte cauți?", value=user_input, key="spoken")
else:
    user_input = st.text_input("Ce fel de carte cauți?")

if st.button("Recomandă-mi o carte") and user_input:

    with st.spinner("🤖 Generez recomandarea..."):
        # 1. Traduce întrebarea folosind GPT
        try:
            translation_response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "Translate the following Romanian book-related question into a list of English themes. Format: 'Themes: magic, war, friendship'. Use lowercase only."},
                    {"role": "user", "content": user_input}
                ]
            )
            translated_query = translation_response.choices[0].message.content.strip().lower()
            st.markdown(f"**🌐 Tradus de GPT:** `{translated_query}`")
        except Exception as e:
            st.error("❌ A apărut o eroare la traducerea întrebării. Verifică conexiunea sau cheia API.")
            st.stop()

        # 2. Căută potriviri în Chroma
        results = search_books_multi(translated_query)

        if not results:
            st.warning("Nu am găsit potriviri în baza de date. Generez recomandare AI.")
            try:
                fallback_response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                        {"role": "system", "content": "Ești un bibliotecar AI care recomandă cărți."},
                        {"role": "user", "content": f"Recomandă o carte despre: {user_input}"}
                    ]
                )
                fallback_text = fallback_response.choices[0].message.content
                st.markdown("**🤖 Recomandare AI:**")
                st.write(fallback_text)
                if use_tts:
                    speak_text(fallback_text)
            except Exception as e:
                st.error("❌ GPT nu a putut genera o recomandare momentan.")
            st.stop()

        # 3. Selectăm prima carte potrivită
        matched_title = results[0][0]

        prompt = f"Recomandă o carte pentru cineva care caută: '{user_input}'. Recomandarea este: '{matched_title}'."
        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "Ești un bibliotecar AI care recomandă cărți în mod conversațional."},
                    {"role": "user", "content": prompt}
                ]
            )
            recommendation_text = response.choices[0].message.content
            st.success("🤖 Recomandarea AI:")
            st.markdown(recommendation_text)
            if use_tts:
                speak_text(recommendation_text)

            if show_image:
                image_prompt = f"Book cover or symbolic scene representing the book titled '{matched_title}'."
                image_url = generate_image(image_prompt)
                if image_url:
                    st.image(image_url, caption=f"Imagine generată pentru {matched_title}")
                else:
                    st.warning("Nu s-a putut genera imaginea.")

        except Exception as e:
            st.error("❌ GPT nu a putut genera recomandarea.")
            st.stop()

        # 4. Afișăm rezumatul complet din tool
        full_summary = get_summary_by_title(matched_title)
        st.markdown("**📖 Rezumat complet:**")
        st.info(full_summary)
        if use_tts:
            speak_text(full_summary)

else:
    st.caption("Introdu o întrebare de tipul: *Vreau o carte despre prietenie și magie*.")
