# Smart Librarian – AI Book Recommender with RAG & Tool Calling

Un chatbot AI care recomandă cărți în funcție de interesele utilizatorului folosind OpenAI GPT + RAG (ChromaDB), completat cu un rezumat detaliat obținut printr-un tool separat. Proiectul include interfață interactivă Streamlit, Text-to-Speech, Speech-to-Text și generare de imagine.

## 📅 Cerințe minime
- Python 3.10+ (testat cu 3.11 / 3.13)
- Un cont OpenAI cu API key valid (pentru GPT + DALL·E)
- Microfon activ pentru voice input (opțional)

## ⚡ Instalare rapidă

1. Clonează proiectul:
```bash
git clone https://github.com/<user>/smart-librarian-ai.git
cd smart-librarian-ai
```

2. Creează un mediu virtual:
```bash
python -m venv venv
source venv/bin/activate    # macOS/Linux
venv\Scripts\activate.bat  # Windows
```

3. Instalează toate dependențele:
```bash
pip install -r requirements.txt
```

4. Creează fișierul `.env` în folderul principal:
```bash
OPENAI_API_KEY=sk-XXXXXXXXXXXXXXXXXXXXXXXX
```

> **IMPORTANT**: Nu urca acest fișier pe GitHub. Este deja ignorat prin `.gitignore`.

## 📖 Structura proiectului
```
smart-librarian-ai/
├── app.py                   # Interfața Streamlit
├── rag_loader.py           # Încarcă vectorii în ChromaDB
├── book_summaries.md       # Fișierul cu 40+ rezumate scurte
├── summary_tool.py         # Rezumate detaliate accesibile local
├── .env                    # Cheia OpenAI (nu se urcă)
├── requirements.txt        # Toate dependențele
```

## 🔄 Pasul 1: Încarcă baza de date

Rulează acest script pentru a popula ChromaDB cu rezumatele:
```bash
python rag_loader.py
```
Vezi în terminal titlurile cărților indexate.

## 🔄 Pasul 2: Pornește aplicația
```bash
streamlit run app.py
```
Aplicația se va deschide automat la:
```
http://localhost:8501
```

## 🎤 Voice Mode (opțional)
- Activează checkbox-ul „🎤 Voice Mode”
- Apasă „Vorbește acum” → spune întrebarea în română

## 🎧 Text to Speech (opțional)
- Activează „🎧 Citește cu voce recomandarea”
- Răspunsul și rezumatul vor fi citite cu voce tare

## 🌟 Generare imagine (opțional)
- Activează „🌟 Generează imagine pentru carte”
- Se va afișa o imagine AI simbolică generată cu DALL·E 3

## 🔧 Funcționalități incluse
- ✅ GPT 4o pentru traducere, recomandare conversațională
- ✅ RAG cu ChromaDB și vectori OpenAI (text-embedding-3-small)
- ✅ Funcție `get_summary_by_title(title)` pentru detalii
- ✅ Audio input + output (SpeechRecognition + pyttsx3)
- ✅ DALL·E 3 pentru generare imagine AI

## 💡 Exemplu de întrebări
- `Vreau o carte despre magie și prietenie`
- `Ce recomanzi pentru cineva care iubește povești de război?`
- `Vreau ceva despre copilărie și identitate`

## 🔐 Notă securitate
Nu urca `.env` sau cheia OpenAI pe GitHub. Ai deja:
```
.gitignore
.env
```

## 🎓 Realizat pentru: Assignment - Essentials of LLM (RAG + Tool Calling)
