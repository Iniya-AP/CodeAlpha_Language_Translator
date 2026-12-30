import io
from deep_translator import GoogleTranslator, MyMemoryTranslator
from gtts import gTTS
import streamlit as st

st.set_page_config(
    page_title="Language Translation Tool", page_icon="🌐", layout="centered"
)

st.title("🌐 Language Translation Tool")
st.caption("CodeAlpha AI Internship — Task 1")

languages = {
    "Auto Detect": "auto",
    "English": "en",
    "Tamil": "ta",
    "Hindi": "hi",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Japanese": "ja",
}

mymemory_codes = {
    "en": "en-GB",
    "ta": "ta-IN",
    "hi": "hi-IN",
    "es": "es-ES",
    "fr": "fr-FR",
    "de": "de-DE",
    "ja": "ja-JP",
}

col1, col2 = st.columns(2)
with col1:
  source_lang = st.selectbox("From Language", list(languages.keys()), index=1)
with col2:
  target_options = [lang for lang in languages.keys() if lang != "Auto Detect"]
  target_lang = st.selectbox("To Language", target_options, index=1)

input_text = st.text_area(
    "Enter text to translate",
    height=130,
    placeholder="Inga ungal text-ah type pannunga...",
)

if st.button("Translate", type="primary"):
  if not input_text.strip():
    st.warning("முதல்ல ஏதாவது டெக்ஸ்ட் டைப் பண்ணுங்க!")
  else:
    try:
      src_code = languages[source_lang]
      tgt_code = languages[target_lang]

      try:
        translated_text = GoogleTranslator(
            source=src_code, target=tgt_code
        ).translate(input_text)
        if not translated_text:
          raise ValueError("Empty translation")
      except Exception:
        mm_src = "en-GB" if src_code == "auto" else mymemory_codes.get(src_code, src_code)
        mm_tgt = mymemory_codes.get(tgt_code, tgt_code)
        translated_text = MyMemoryTranslator(
            source=mm_src, target=mm_tgt
        ).translate(input_text)

      st.subheader("Translated Text")
      st.success(translated_text)
      st.code(translated_text, language=None)

      # Optional: Audio / Text-to-Speech
      try:
        tts = gTTS(text=translated_text, lang=tgt_code)
        audio_fp = io.BytesIO()
        tts.write_to_fp(audio_fp)
        audio_fp.seek(0)
        st.audio(audio_fp, format="audio/mp3")
      except Exception:
        st.info("Audio generation skip aagiduchu, text translation ready!")

    except Exception as e:
      st.error(f"ஏதோ பிழை வந்துருக்கு: {e}")