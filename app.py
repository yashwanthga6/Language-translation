import streamlit as st
from deep_translator import GoogleTranslator

# ---------- Page Config ----------
st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌐",
    layout="centered"
)

# ---------- Language List ----------
# deep-translator gives us Google's supported languages as a dict {name: code}
LANGUAGES = GoogleTranslator().get_supported_languages(as_dict=True)
LANG_NAMES = sorted(LANGUAGES.keys())

# ---------- Header ----------
st.title("🌐 Language Translation Tool")
st.write("Type text, pick your source & target languages, and translate instantly.")

st.divider()

# ---------- Language Selectors ----------
col1, col2 = st.columns(2)

with col1:
    source_lang = st.selectbox(
        "Source Language",
        options=["auto (Detect Language)"] + LANG_NAMES,
        index=0
    )

with col2:
    default_target_index = LANG_NAMES.index("hindi") if "hindi" in LANG_NAMES else 0
    target_lang = st.selectbox(
        "Target Language",
        options=LANG_NAMES,
        index=default_target_index
    )

# ---------- Text Input ----------
input_text = st.text_area(
    "Enter text to translate",
    height=150,
    placeholder="Type or paste your text here..."
)

# ---------- Translate Button ----------
translate_clicked = st.button("Translate 🔁", type="primary", use_container_width=True)

# ---------- Translation Logic ----------
if translate_clicked:
    if not input_text.strip():
        st.warning("Please enter some text to translate.")
    else:
        try:
            source_code = "auto" if source_lang.startswith("auto") else LANGUAGES[source_lang]
            target_code = LANGUAGES[target_lang]

            with st.spinner("Translating..."):
                translated_text = GoogleTranslator(
                    source=source_code,
                    target=target_code
                ).translate(input_text)

            st.divider()
            st.subheader("Translated Text")
            st.text_area(
                "Result",
                value=translated_text,
                height=150,
                label_visibility="collapsed"
            )

            # Copy-friendly code block (has a built-in copy icon in Streamlit)
            st.code(translated_text, language=None)

            st.success("Translation complete!")

        except Exception as e:
            st.error(f"Something went wrong: {e}")

# ---------- Footer ----------
st.divider()
st.caption("Made by Yashwanth")