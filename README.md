# CodeAlpha_LanguageTranslator

🌐 **Language Translation Tool** — Task 1 of the CodeAlpha Artificial Intelligence Internship.

A simple, clean web app that translates text between languages in real time, built with **Streamlit** and **deep-translator** (powered by Google Translate).

## Features
- Enter any text and translate it instantly
- Choose a specific source language or use **Auto-Detect**
- Choose from 100+ target languages
- Built-in copy button for the translated result
- Clean, minimal UI — no API key required

## Tech Stack
- Python
- [Streamlit](https://streamlit.io/) — UI framework
- [deep-translator](https://github.com/nidhaloff/deep-translator) — translation engine (wraps Google Translate, free, no API key)

## How to Run Locally

1. Clone this repository
   ```bash
   git clone https://github.com/<your-username>/CodeAlpha_LanguageTranslator.git
   cd CodeAlpha_LanguageTranslator
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Run the app
   ```bash
   streamlit run app.py
   ```

4. The app will open in your browser at `http://localhost:8501`

## Demo
Enter text → pick source/target language → click **Translate** → get instant results.

## Author
**Yashwanth** — CodeAlpha Artificial Intelligence Intern

## Internship
This project was completed as part of the **CodeAlpha AI Internship Program**.
🔗 [www.codealpha.tech](https://www.codealpha.tech)
