import streamlit as st
import groq
import base64
import io
from PIL import Image
import time

# ============================================================
#  PAGE CONFIG
# ============================================================
st.set_page_config(
    page_title="AI Vision Roast System – Saad Khattak",
    page_icon="🔥",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ============================================================
#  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 ← paste karo yahan
# ============================================================
GROQ_API_KEY = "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"   # gsk_xxxx...

# ============================================================
#  CUSTOM CSS  – dark cinematic theme
# ============================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Rajdhani:wght@400;600;700&family=Space+Mono&display=swap');

/* ── root variables ── */
:root {
  --fire: #ff4136;
  --amber: #ff851b;
  --neon: #39ff14;
  --teal: #00d4aa;
  --dark: #0a0a0f;
  --card: #12121a;
  --border: #2a2a3a;
  --text: #e8e8f0;
  --muted: #7a7a9a;
}

/* ── global reset ── */
html, body, [class*="css"] {
  font-family: 'Rajdhani', sans-serif;
  background: var(--dark) !important;
  color: var(--text) !important;
}

/* animated gradient background */
.stApp {
  background: radial-gradient(ellipse at 20% 20%, #1a0a0f 0%, #0a0a0f 40%),
              radial-gradient(ellipse at 80% 80%, #0a0f1a 0%, transparent 60%) !important;
  min-height: 100vh;
}

/* ── hide streamlit chrome ── */
#MainMenu, footer, header {visibility: hidden;}
.block-container {padding-top: 1rem !important; max-width: 1200px;}

/* ── HERO HEADER ── */
.hero {
  text-align: center;
  padding: 2.5rem 1rem 1.5rem;
  position: relative;
}
.hero::before {
  content: '';
  position: absolute;
  top: 0; left: 50%; transform: translateX(-50%);
  width: 600px; height: 3px;
  background: linear-gradient(90deg, transparent, var(--fire), var(--amber), transparent);
  border-radius: 2px;
}
.hero-title {
  font-family: 'Bebas Neue', sans-serif;
  font-size: clamp(3rem, 8vw, 6rem);
  letter-spacing: 0.08em;
  background: linear-gradient(135deg, var(--fire) 0%, var(--amber) 50%, #ffdd00 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  line-height: 1;
  margin: 0;
  filter: drop-shadow(0 0 30px rgba(255,65,54,0.5));
  animation: flicker 4s infinite;
}
@keyframes flicker {
  0%,95%,100% { opacity: 1; }
  96% { opacity: 0.85; }
  97% { opacity: 1; }
  98% { opacity: 0.9; }
}
.hero-subtitle {
  font-family: 'Space Mono', monospace;
  font-size: 0.85rem;
  letter-spacing: 0.3em;
  color: var(--teal);
  text-transform: uppercase;
  margin: 0.5rem 0 0;
}
.hero-name {
  display: inline-block;
  margin-top: 0.8rem;
  padding: 0.3rem 1.2rem;
  border: 1px solid var(--fire);
  border-radius: 2px;
  font-family: 'Space Mono', monospace;
  font-size: 0.75rem;
  color: var(--amber);
  letter-spacing: 0.2em;
  background: rgba(255,65,54,0.08);
}

/* ── STAT PILLS ── */
.stats-row {
  display: flex;
  justify-content: center;
  gap: 1rem;
  flex-wrap: wrap;
  margin: 1.5rem 0;
}
.stat-pill {
  padding: 0.4rem 1rem;
  border-radius: 100px;
  font-size: 0.75rem;
  font-weight: 700;
  letter-spacing: 0.1em;
  text-transform: uppercase;
}
.pill-fire  { background: rgba(255,65,54,0.15); border: 1px solid var(--fire); color: var(--fire); }
.pill-teal  { background: rgba(0,212,170,0.12); border: 1px solid var(--teal); color: var(--teal); }
.pill-neon  { background: rgba(57,255,20,0.1);  border: 1px solid var(--neon); color: var(--neon); }
.pill-amber { background: rgba(255,133,27,0.12);border: 1px solid var(--amber);color: var(--amber);}

/* ── CARDS ── */
.card {
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 1.5rem;
  margin-bottom: 1rem;
  position: relative;
  overflow: hidden;
}
.card::before {
  content: '';
  position: absolute;
  top: 0; left: 0; right: 0;
  height: 2px;
  background: linear-gradient(90deg, var(--fire), var(--amber));
}
.card-title {
  font-family: 'Bebas Neue', sans-serif;
  font-size: 1.4rem;
  letter-spacing: 0.1em;
  color: var(--amber);
  margin: 0 0 0.8rem;
}

/* ── ROAST OUTPUT ── */
.roast-box {
  background: linear-gradient(135deg, #0d1f0d 0%, #0a1a0f 100%);
  border: 2px solid var(--neon);
  border-radius: 12px;
  padding: 1.8rem;
  position: relative;
  box-shadow: 0 0 30px rgba(57,255,20,0.15), inset 0 0 30px rgba(57,255,20,0.03);
}
.roast-box::before {
  content: '🔥 ROAST GENERATED';
  position: absolute;
  top: -0.6rem; left: 1.2rem;
  background: var(--neon);
  color: #000;
  font-family: 'Space Mono', monospace;
  font-size: 0.65rem;
  font-weight: 700;
  padding: 0.1rem 0.6rem;
  border-radius: 4px;
  letter-spacing: 0.1em;
}
.roast-text {
  font-family: 'Rajdhani', sans-serif;
  font-size: 1.25rem;
  font-weight: 600;
  line-height: 1.7;
  color: #d4ffcc;
}

/* ── FEATURE TAGS ── */
.feature-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
  gap: 0.75rem;
  margin: 1rem 0;
}
.feature-item {
  background: rgba(255,255,255,0.03);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 0.8rem;
  text-align: center;
  font-size: 0.85rem;
  font-weight: 600;
  transition: border-color 0.2s;
}
.feature-item:hover { border-color: var(--amber); }
.feature-icon { font-size: 1.5rem; display: block; margin-bottom: 0.3rem; }

/* ── INFO BOXES ── */
.info-box {
  background: rgba(0,212,170,0.06);
  border-left: 3px solid var(--teal);
  border-radius: 0 8px 8px 0;
  padding: 0.8rem 1rem;
  margin: 0.5rem 0;
  font-size: 0.9rem;
}

/* ── DIVIDER ── */
.fire-divider {
  text-align: center;
  color: var(--muted);
  font-size: 0.75rem;
  letter-spacing: 0.3em;
  text-transform: uppercase;
  margin: 1.5rem 0;
  position: relative;
}
.fire-divider::before, .fire-divider::after {
  content: '';
  position: absolute;
  top: 50%;
  width: 35%;
  height: 1px;
  background: linear-gradient(90deg, transparent, var(--border));
}
.fire-divider::before { left: 0; }
.fire-divider::after  { right: 0; background: linear-gradient(270deg, transparent, var(--border)); }

/* ── STREAMLIT WIDGETS OVERRIDE ── */
.stButton > button {
  background: linear-gradient(135deg, var(--fire), var(--amber)) !important;
  color: white !important;
  border: none !important;
  border-radius: 8px !important;
  padding: 0.7rem 2rem !important;
  font-family: 'Bebas Neue', sans-serif !important;
  font-size: 1.2rem !important;
  letter-spacing: 0.15em !important;
  width: 100% !important;
  cursor: pointer !important;
  transition: all 0.2s !important;
  box-shadow: 0 4px 20px rgba(255,65,54,0.4) !important;
}
.stButton > button:hover {
  transform: translateY(-2px) !important;
  box-shadow: 0 8px 30px rgba(255,65,54,0.6) !important;
}
.stSelectbox > div > div {
  background: var(--card) !important;
  border-color: var(--border) !important;
  color: var(--text) !important;
}
.stFileUploader {
  background: rgba(255,65,54,0.04) !important;
  border: 2px dashed var(--fire) !important;
  border-radius: 10px !important;
  padding: 1rem !important;
}
.stSpinner > div { border-top-color: var(--fire) !important; }
</style>
""", unsafe_allow_html=True)

# ============================================================
#  HERO SECTION
# ============================================================
st.markdown("""
<div class="hero">
  <div class="hero-title">AI Vision Roast</div>
  <div class="hero-subtitle">Powered by LLaMA 3 Vision · Groq Ultra-Fast Inference</div>
  <div class="hero-name">👤 SAAD KHATTAK &nbsp;|&nbsp; NAVTTC BATCH 3 &nbsp;|&nbsp; TRAINER: FAIZA GHAFFAR</div>
</div>

<div class="stats-row">
  <span class="stat-pill pill-fire">🔥 AI Powered</span>
  <span class="stat-pill pill-teal">⚡ Groq Inference</span>
  <span class="stat-pill pill-neon">🦙 LLaMA 3.2 Vision</span>
  <span class="stat-pill pill-amber">🎯 Real-Time Roast</span>
  <span class="stat-pill pill-fire">🌐 SaaS Ready</span>
</div>
""", unsafe_allow_html=True)

# ============================================================
#  FEATURES OVERVIEW
# ============================================================
st.markdown("""
<div class="card">
  <div class="card-title">⚡ System Features</div>
  <div class="feature-grid">
    <div class="feature-item"><span class="feature-icon">📸</span>Image Upload & Preview</div>
    <div class="feature-item"><span class="feature-icon">🧠</span>AI Vision Analysis</div>
    <div class="feature-item"><span class="feature-icon">😂</span>Savage Roast Engine</div>
    <div class="feature-item"><span class="feature-icon">🌶️</span>Roast Intensity Levels</div>
    <div class="feature-item"><span class="feature-icon">🌍</span>Multi-Language Support</div>
    <div class="feature-item"><span class="feature-icon">📋</span>Copy Roast Instantly</div>
    <div class="feature-item"><span class="feature-icon">⚡</span>Ultra-Fast Groq API</div>
    <div class="feature-item"><span class="feature-icon">🎨</span>Dark Cinematic UI</div>
  </div>
</div>
""", unsafe_allow_html=True)

# ============================================================
#  MAIN LAYOUT
# ============================================================
col_left, col_right = st.columns([1, 1], gap="large")

# ── LEFT COLUMN – Controls ──────────────────────────────────
with col_left:
    st.markdown('<div class="card"><div class="card-title">🎛️ Roast Controls</div>', unsafe_allow_html=True)

    # Roast intensity
    intensity = st.selectbox(
        "🌶️ Roast Intensity",
        ["Mild 😄 (Fun & Friendly)",
         "Medium 🔥 (Savage but Fair)",
         "Extreme 💀 (No Mercy)"],
        index=1
    )

    # Language
    language = st.selectbox(
        "🌍 Roast Language",
        ["English", "Urdu / Roman Urdu", "Hinglish (Mix)"],
        index=0
    )

    # Style
    style = st.selectbox(
        "🎭 Roast Style",
        ["Comedy Standup 🎤",
         "Shakespearean Drama 🎭",
         "Rap Battle 🎵",
         "Corporate Meeting 💼",
         "Desi Uncle Mode 👴"],
        index=0
    )

    st.markdown('</div>', unsafe_allow_html=True)

    # ── About Project Card ──
    st.markdown("""
    <div class="card">
      <div class="card-title">📋 Project Info</div>
      <div class="info-box">🏫 <b>Program:</b> NAVTTC Batch 3</div>
      <div class="info-box">👤 <b>Student:</b> Saad Khattak</div>
      <div class="info-box">👩‍🏫 <b>Trainer:</b> Faiza Ghaffar</div>
      <div class="info-box">🤖 <b>Model:</b> LLaMA 3.2 Vision (Groq)</div>
      <div class="info-box">🛠️ <b>Stack:</b> Python · Streamlit · Groq API</div>
    </div>
    """, unsafe_allow_html=True)

# ── RIGHT COLUMN – Upload & Roast ──────────────────────────
with col_right:
    st.markdown('<div class="card"><div class="card-title">📸 Upload Your Image</div>', unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "Drag & drop or browse",
        type=["jpg", "jpeg", "png", "webp"],
        label_visibility="collapsed"
    )

    if uploaded_file:
        image = Image.open(uploaded_file)
        st.image(image, caption="📸 Image Preview", use_container_width=True)

    st.markdown('</div>', unsafe_allow_html=True)

    # Generate button
    roast_btn = st.button("🔥 GENERATE ROAST NOW", use_container_width=True)

# ============================================================
#  ROAST GENERATION LOGIC
# ============================================================
st.markdown('<div class="fire-divider">── AI Processing Zone ──</div>', unsafe_allow_html=True)

if roast_btn:
    if not uploaded_file:
        st.error("⚠️ Pehle image upload karo! Bina image ke roast nahi hogi 😄")
    elif GROQ_API_KEY == "paste_your_groq_api_key_here":
        st.error("⚠️ app.py mein GROQ_API_KEY paste karo pehle!")
    else:
        # Build prompt based on settings
        intensity_map = {
            "Mild 😄 (Fun & Friendly)": "mild and friendly, keep it light and funny",
            "Medium 🔥 (Savage but Fair)": "medium savage, be funny but respectful",
            "Extreme 💀 (No Mercy)": "extremely savage and brutal, no mercy, maximum roast"
        }
        style_map = {
            "Comedy Standup 🎤": "in the style of a comedy standup set",
            "Shakespearean Drama 🎭": "in Shakespearean old English dramatic style",
            "Rap Battle 🎵": "as a rap battle diss track with rhymes",
            "Corporate Meeting 💼": "as if presenting in a corporate board meeting",
            "Desi Uncle Mode 👴": "like a Pakistani desi uncle giving life advice"
        }
        lang_map = {
            "English": "in English",
            "Urdu / Roman Urdu": "in Roman Urdu (Urdu written in English letters)",
            "Hinglish (Mix)": "in Hinglish (mix of Hindi/Urdu and English)"
        }

        intensity_prompt = intensity_map[intensity]
        style_prompt = style_map[style]
        lang_prompt = lang_map[language]

        prompt = f"""You are an AI Roast Master. Look at this image carefully and roast whatever you see {intensity_prompt}.
Write the roast {style_prompt} and {lang_prompt}.
Be creative, funny, and specific to what you actually see in the image.
Keep roast between 80-150 words. Make it memorable and hilarious!"""

        # Convert image to base64
        img_buffer = io.BytesIO()
        image = Image.open(uploaded_file)
        if image.mode != "RGB":
            image = image.convert("RGB")
        image.save(img_buffer, format="JPEG")
        img_b64 = base64.b64encode(img_buffer.getvalue()).decode()

        with st.spinner("🔥 AI Roast Engine warming up..."):
            try:
                client = groq.Groq(api_key=GROQ_API_KEY)

                response = client.chat.completions.create(
                    model="meta-llama/llama-4-scout-17b-16e-instruct",
                    messages=[
                        {
                            "role": "user",
                            "content": [
                                {
                                    "type": "image_url",
                                    "image_url": {
                                        "url": f"data:image/jpeg;base64,{img_b64}"
                                    }
                                },
                                {
                                    "type": "text",
                                    "text": prompt
                                }
                            ]
                        }
                    ],
                    max_tokens=400,
                    temperature=0.9
                )

                roast_text = response.choices[0].message.content

                # Display roast
                st.markdown(f"""
                <div class="roast-box">
                  <div class="roast-text">{roast_text}</div>
                </div>
                """, unsafe_allow_html=True)

                # Copy button
                st.code(roast_text, language=None)
                st.success("✅ Roast taiyaar hai! Upar se copy kar sakte ho 📋")

                # Stats
                word_count = len(roast_text.split())
                col1, col2, col3 = st.columns(3)
                col1.metric("📝 Words", word_count)
                col2.metric("🌶️ Intensity", intensity.split()[0])
                col3.metric("⚡ Model", "LLaMA 4")

            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
                st.info("💡 Check karo: Groq API key sahi hai? Internet connected hai?")

# ============================================================
#  FOOTER
# ============================================================
st.markdown("""
<div style="text-align:center; padding: 2rem 0 1rem; color: #4a4a6a; font-size: 0.75rem; font-family: 'Space Mono', monospace; letter-spacing: 0.15em;">
  🔥 AI VISION ROAST SYSTEM &nbsp;·&nbsp; SAAD KHATTAK &nbsp;·&nbsp; NAVTTC BATCH 3 &nbsp;·&nbsp; 2026<br>
  <span style="color: #ff4136;">Built with ❤️ using Streamlit + Groq + LLaMA Vision</span>
</div>
""", unsafe_allow_html=True)