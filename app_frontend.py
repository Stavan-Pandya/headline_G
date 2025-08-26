import streamlit as st
from src.model import generate_headline

# ------------------- Page Config -------------------
st.set_page_config(
    page_title="AI Headline Generator",
    page_icon="📰",
    layout="centered"
)

# ------------------- Custom CSS -------------------
st.markdown(
    """
    <style>
        .main {
            background-color: #000000;
            padding: 2rem;
            color: #ffffff;
        }
        .headline-box {
            background: linear-gradient(135deg, #00f5d4, #00bbf9);
            padding: 1.5rem;
            border-radius: 15px;
            box-shadow: 0px 4px 20px rgba(0,255,200,0.4);
            margin-top: 1.5rem;
            text-align: center;
        }
        .headline-text {
            font-size: 1.8rem;
            font-weight: 700;
            color: #000000;
        }
        .stTextArea textarea {
            background-color: #111111 !important;
            color: #ffffff !important;
            border: 1px solid #00f5d4 !important;
            border-radius: 10px;
        }
        .stButton button {
            background: linear-gradient(90deg, #00f5d4, #00bbf9);
            color: #000000;
            font-weight: 600;
            border-radius: 12px;
            padding: 0.6rem 1.2rem;
            font-size: 1.1rem;
            transition: 0.3s;
        }
        .stButton button:hover {
            background: linear-gradient(90deg, #00bbf9, #00f5d4);
            transform: scale(1.05);
        }
        .footer {
            margin-top: 3rem;
            font-size: 0.85rem;
            color: #888888;
            text-align: center;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# ------------------- App Title -------------------
st.title("⚡ AI Headline Generator")
st.markdown("Turn long **articles** into short, **catchy headlines** powered by AI ✨")

# ------------------- User Input -------------------
article = st.text_area("📝 Paste your article here:", height=250)

if st.button("🚀 Generate Headline"):
    if article.strip():
        with st.spinner("⚡ Creating a killer headline..."):
            headline = generate_headline(article)

        st.markdown(
            f"""
            <div class="headline-box">
                <p class="headline-text">✨ {headline}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        # Download option
        st.download_button(
            label="📥 Save Headline",
            data=headline,
            file_name="headline.txt",
            mime="text/plain"
        )
    else:
        st.warning("⚠️ Please paste an article before generating a headline.")

# ------------------- Footer -------------------
st.markdown("<div class='footer'>🔥 Built with AI & Streamlit • Headline_G Project</div>", unsafe_allow_html=True)
