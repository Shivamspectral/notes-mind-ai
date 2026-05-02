import streamlit as st
from rag_engine import process_file, search, ask_gemini

st.set_page_config(
    page_title="NotesMind AI",
    page_icon="🧠",
    layout="centered",
    initial_sidebar_state="expanded"
)

# ── CUSTOM CSS ──────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,300&display=swap');

html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp { background: #0a0a0f; color: #e8e6f0; }
.block-container { padding-top: 2rem !important; max-width: 800px !important; }
#MainMenu, footer, header { visibility: hidden; }
.stDeployButton { display: none; }

.hero-wrap { text-align: center; padding: 2.5rem 0 1.5rem; }
.hero-badge {
    display: inline-block;
    background: rgba(139,92,246,0.15); border: 1px solid rgba(139,92,246,0.35);
    color: #a78bfa; font-size: 11px; font-weight: 500;
    letter-spacing: 0.12em; text-transform: uppercase;
    padding: 6px 16px; border-radius: 100px; margin-bottom: 1.2rem;
}
.hero-title {
    font-family: 'Syne', sans-serif;
    font-size: clamp(2.2rem, 5vw, 3.4rem); font-weight: 800;
    line-height: 1.05; letter-spacing: -0.03em; color: #f0eeff; margin: 0 0 0.8rem;
}
.hero-title span {
    background: linear-gradient(135deg, #a78bfa 0%, #60a5fa 50%, #34d399 100%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;
}
.hero-sub {
    font-size: 1rem; font-weight: 300; color: #7c7a8f;
    max-width: 500px; margin: 0 auto 1.5rem; line-height: 1.7;
}

.section-label {
    font-family: 'Syne', sans-serif; font-size: 11px; font-weight: 600;
    letter-spacing: 0.12em; text-transform: uppercase;
    color: #4a4860; margin-bottom: 1rem; display: block;
}

.steps-row { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin: 0.5rem 0 2rem; }
.step-card {
    background: rgba(255,255,255,0.02); border: 1px solid rgba(255,255,255,0.06);
    border-radius: 14px; padding: 1.2rem 1rem; text-align: center;
}
.step-icon { font-size: 1.5rem; margin-bottom: 0.6rem; display: block; }
.step-title { font-family: 'Syne', sans-serif; font-size: 0.82rem; font-weight: 700; color: #c4c0d8; margin-bottom: 4px; }
.step-desc { font-size: 0.75rem; color: #4a4860; line-height: 1.5; }

.features-strip { display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px; margin: 0 0 2rem; }
.feature-item {
    display: flex; align-items: flex-start; gap: 10px;
    background: rgba(255,255,255,0.02); border: 1px solid rgba(255,255,255,0.05);
    border-radius: 12px; padding: 0.9rem 1rem;
}
.feature-icon {
    width: 32px; height: 32px; border-radius: 8px;
    background: rgba(139,92,246,0.15);
    display: flex; align-items: center; justify-content: center;
    font-size: 14px; flex-shrink: 0;
}
.feature-title { font-size: 0.82rem; font-weight: 500; color: #c4c0d8; margin-bottom: 2px; }
.feature-desc { font-size: 0.72rem; color: #4a4860; line-height: 1.4; }

.upload-label {
    font-family: 'Syne', sans-serif; font-size: 0.75rem; font-weight: 600;
    letter-spacing: 0.1em; text-transform: uppercase; color: #5c5a72;
    margin-bottom: 0.5rem; display: block;
}
[data-testid="stFileUploader"] {
    background: rgba(255,255,255,0.02) !important;
    border: 1.5px dashed rgba(139,92,246,0.25) !important; border-radius: 16px !important;
}
[data-testid="stFileUploader"]:hover {
    border-color: rgba(139,92,246,0.55) !important;
    background: rgba(139,92,246,0.04) !important;
}
[data-testid="stFileUploaderDropzone"] { background: transparent !important; padding: 2rem !important; }

.success-pill {
    display: inline-flex; align-items: center; gap: 8px;
    background: rgba(52,211,153,0.1); border: 1px solid rgba(52,211,153,0.25);
    color: #34d399; font-size: 13px; font-weight: 500;
    padding: 8px 18px; border-radius: 100px; margin: 1rem 0;
}

.stats-row { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin: 1.2rem 0; }
.stat-card {
    background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.07);
    border-radius: 12px; padding: 1rem; text-align: center;
}
.stat-num { font-family: 'Syne', sans-serif; font-size: 1.5rem; font-weight: 700; color: #a78bfa; line-height: 1; margin-bottom: 4px; }
.stat-label { font-size: 11px; font-weight: 500; letter-spacing: 0.08em; text-transform: uppercase; color: #4a4860; }

.fancy-divider { display: flex; align-items: center; gap: 16px; margin: 1.5rem 0 1rem; }
.fancy-divider::before, .fancy-divider::after {
    content: ''; flex: 1; height: 1px;
    background: linear-gradient(90deg, transparent, rgba(139,92,246,0.2), transparent);
}
.fancy-divider span {
    font-family: 'Syne', sans-serif; font-size: 11px; font-weight: 600;
    letter-spacing: 0.12em; text-transform: uppercase; color: #4a4860;
}

[data-testid="stChatMessage"] {
    background: rgba(255,255,255,0.025) !important;
    border: 1px solid rgba(255,255,255,0.06) !important;
    border-radius: 14px !important; padding: 1rem 1.25rem !important; margin-bottom: 0.75rem !important;
}
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
    background: rgba(139,92,246,0.08) !important; border-color: rgba(139,92,246,0.18) !important;
}
[data-testid="stChatInput"] {
    background: rgba(255,255,255,0.03) !important;
    border: 1.5px solid rgba(139,92,246,0.25) !important; border-radius: 14px !important;
}

.stButton > button {
    background: transparent !important; border: 1px solid rgba(139,92,246,0.3) !important;
    color: #a78bfa !important; border-radius: 10px !important;
    font-family: 'DM Sans', sans-serif !important; font-size: 13px !important;
    font-weight: 400 !important; text-align: left !important; width: 100% !important;
    transition: all 0.2s ease !important;
}
.stButton > button:hover {
    background: rgba(139,92,246,0.1) !important; border-color: rgba(139,92,246,0.5) !important;
}

[data-testid="stSidebar"] {
    background: #0d0d15 !important; border-right: 1px solid rgba(255,255,255,0.05) !important;
}
[data-testid="stExpander"] {
    background: rgba(255,255,255,0.02) !important;
    border: 1px solid rgba(255,255,255,0.07) !important; border-radius: 12px !important;
}

::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(139,92,246,0.3); border-radius: 4px; }
</style>
""", unsafe_allow_html=True)

# ── SESSION STATE ─────────────────────────────────────────────────────────────
for key, val in [("chunks", None), ("index", None), ("chat_history", []), ("processed_file", None)]:
    if key not in st.session_state:
        st.session_state[key] = val

# ── HERO ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-wrap">
    <div class="hero-badge">✦ RAG-Powered · Gemini 2.5</div>
    <h1 class="hero-title">Your Notes,<br><span>Instantly Answered</span></h1>
    <p class="hero-sub">Upload any study material — PDF, Word, PowerPoint, or text — and get precise answers in seconds. No hallucinations. Only your content.</p>
</div>
""", unsafe_allow_html=True)

# ── HOW IT WORKS ──────────────────────────────────────────────────────────────
st.markdown('<span class="section-label">⚡ How it works</span>', unsafe_allow_html=True)
st.markdown("""
<div class="steps-row">
    <div class="step-card">
        <span class="step-icon">📄</span>
        <div class="step-title">1. Upload</div>
        <div class="step-desc">Drop your notes file. PDF, DOCX, PPTX or TXT — all supported.</div>
    </div>
    <div class="step-card">
        <span class="step-icon">🧠</span>
        <div class="step-title">2. AI Indexes</div>
        <div class="step-desc">Your document is chunked, embedded and stored in a vector index.</div>
    </div>
    <div class="step-card">
        <span class="step-icon">💬</span>
        <div class="step-title">3. Ask Away</div>
        <div class="step-desc">Ask anything in plain English. Answers come straight from your notes.</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── FEATURES ─────────────────────────────────────────────────────────────────
st.markdown('<span class="section-label">✦ Why NotesMind</span>', unsafe_allow_html=True)
st.markdown("""
<div class="features-strip">
    <div class="feature-item">
        <div class="feature-icon">🎯</div>
        <div>
            <div class="feature-title">Grounded Answers Only</div>
            <div class="feature-desc">Never makes things up. If it's not in your notes, it says so.</div>
        </div>
    </div>
    <div class="feature-item">
        <div class="feature-icon">⚡</div>
        <div>
            <div class="feature-title">Instant Retrieval</div>
            <div class="feature-desc">FAISS vector search finds relevant sections in milliseconds.</div>
        </div>
    </div>
    <div class="feature-item">
        <div class="feature-icon">📁</div>
        <div>
            <div class="feature-title">Any File Format</div>
            <div class="feature-desc">Works with PDF, Word docs, PowerPoint slides and plain text.</div>
        </div>
    </div>
    <div class="feature-item">
        <div class="feature-icon">🔒</div>
        <div>
            <div class="feature-title">Private by Design</div>
            <div class="feature-desc">Your document is processed in memory. Nothing is stored.</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── UPLOAD ────────────────────────────────────────────────────────────────────
st.markdown('<span class="upload-label">📎  Upload your document</span>', unsafe_allow_html=True)

uploaded_file = st.file_uploader(
    "Drop your file here",
    type=["pdf", "txt", "docx", "pptx"],
    label_visibility="collapsed"
)

if uploaded_file:
    if uploaded_file.name != st.session_state.processed_file:
        with st.spinner("Analyzing your document..."):
            file_bytes = uploaded_file.read()
            chunks, index = process_file(file_bytes, uploaded_file.name)
            st.session_state.chunks = chunks
            st.session_state.index = index
            st.session_state.chat_history = []
            st.session_state.processed_file = uploaded_file.name

        st.markdown(f"""
        <div class="success-pill">
            ✓  <strong>{uploaded_file.name}</strong>  ·  ready to answer questions
        </div>
        """, unsafe_allow_html=True)

        word_count = sum(len(c.split()) for c in chunks)
        st.markdown(f"""
        <div class="stats-row">
            <div class="stat-card"><div class="stat-num">{len(chunks)}</div><div class="stat-label">Chunks Indexed</div></div>
            <div class="stat-card"><div class="stat-num">{word_count:,}</div><div class="stat-label">Words Processed</div></div>
            <div class="stat-card"><div class="stat-num">{uploaded_file.name.split('.')[-1].upper()}</div><div class="stat-label">File Format</div></div>
        </div>
        """, unsafe_allow_html=True)

    else:
        st.markdown(f"""
        <div class="success-pill">✓  <strong>{uploaded_file.name}</strong>  ·  loaded</div>
        """, unsafe_allow_html=True)

    # ── SUGGESTED QUESTIONS ──────────────────────────────────────────────────
    if not st.session_state.chat_history:
        st.markdown('<div class="fancy-divider"><span>Try asking</span></div>', unsafe_allow_html=True)
        st.markdown('<p style="font-family:Syne,sans-serif; font-size:11px; font-weight:600; letter-spacing:0.1em; text-transform:uppercase; color:#4a4860; margin-bottom:0.7rem;">Tap a question to get started</p>', unsafe_allow_html=True)

        suggestions = [
            "📌  Summarize the key topics in this document",
            "📖  What are the main concepts explained here?",
            "🔍  What definitions are given in these notes?",
            "📝  List the most important points from this document",
        ]
        cols = st.columns(2)
        for i, suggestion in enumerate(suggestions):
            with cols[i % 2]:
                if st.button(suggestion, key=f"sug_{i}"):
                    question = suggestion.split("  ", 1)[1]
                    st.session_state.chat_history.append({"role": "user", "content": question})
                    with st.spinner("Searching your notes..."):
                        relevant_chunks = search(st.session_state.index, st.session_state.chunks, question)
                        answer = ask_gemini(relevant_chunks, question)
                    st.session_state.chat_history.append({"role": "assistant", "content": answer})
                    st.rerun()

# ── CHAT ──────────────────────────────────────────────────────────────────────
if st.session_state.chunks:
    st.markdown('<div class="fancy-divider"><span>Conversation</span></div>', unsafe_allow_html=True)

    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    question = st.chat_input("Ask anything from your notes...")

    if question:
        st.session_state.chat_history.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.markdown(question)
        with st.chat_message("assistant"):
            with st.spinner("Searching your notes..."):
                relevant_chunks = search(st.session_state.index, st.session_state.chunks, question)
                answer = ask_gemini(relevant_chunks, question)
                st.markdown(answer)
        st.session_state.chat_history.append({"role": "assistant", "content": answer})

else:
    st.markdown("""
    <div style="text-align:center; padding:1.5rem 0; color:#2e2c40; font-size:0.85rem;
    font-style:italic; border-top:1px solid rgba(255,255,255,0.04); margin-top:1rem;">
        ↑  Upload a document above to unlock the chat
    </div>
    """, unsafe_allow_html=True)

# ── SIDEBAR ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="padding:0.5rem 0 1.5rem;">
        <p style="font-family:'Syne',sans-serif; font-size:1.1rem; font-weight:800; color:#a78bfa; margin:0 0 4px;">🧠 NotesMind AI</p>
        <p style="font-size:11px; color:#3a3850; margin:0; letter-spacing:0.05em; text-transform:uppercase;">RAG-powered study assistant</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    if st.session_state.processed_file:
        st.markdown(f"""
        <div style="background:rgba(52,211,153,0.08); border:1px solid rgba(52,211,153,0.2);
        border-radius:10px; padding:0.8rem 1rem; margin-bottom:1rem;">
            <p style="font-size:11px; text-transform:uppercase; letter-spacing:0.08em; color:#34d399; margin:0 0 4px; font-weight:600;">Active Document</p>
            <p style="font-size:13px; color:#a0f0d0; margin:0; word-break:break-all;">{st.session_state.processed_file}</p>
            <p style="font-size:11px; color:#2e7a5e; margin:4px 0 0;">{len(st.session_state.chunks)} chunks · {len(st.session_state.chat_history)//2} questions asked</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<p style="font-family:Syne,sans-serif; font-size:11px; font-weight:600; letter-spacing:0.1em; text-transform:uppercase; color:#4a4860; margin-bottom:0.6rem;">Supported Formats</p>', unsafe_allow_html=True)
    for fmt, icon, desc in [
        ("PDF", "📄", "Textbooks, lecture slides"),
        ("DOCX", "📝", "Word documents"),
        ("PPTX", "📊", "Presentation slides"),
        ("TXT", "🗒️", "Plain text notes"),
    ]:
        st.markdown(f"""
        <div style="display:flex; align-items:center; gap:10px; padding:8px 0; border-bottom:1px solid rgba(255,255,255,0.04);">
            <span style="font-size:14px;">{icon}</span>
            <div>
                <span style="font-size:12px; font-weight:600; color:#a78bfa; font-family:'Syne',sans-serif;">{fmt}</span>
                <span style="font-size:11px; color:#3a3850; margin-left:6px;">{desc}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    with st.expander("💡 Tips for best results"):
        st.markdown("""
- Ask **specific questions** for precise answers
- Use **topic names** from your notes directly  
- Ask for **summaries** of specific chapters
- Try **"explain X in simple terms"**
- Ask **"list all definitions"** for quick review
        """)

    with st.expander("⚙️ How RAG works"):
        st.markdown("""
**Retrieval-Augmented Generation** means the AI only answers from your document:

1. Document is split into chunks
2. Each chunk is converted to a vector embedding
3. Your question is also embedded
4. Most similar chunks are retrieved
5. Gemini generates answer using only those chunks
        """)

    st.markdown("<br>", unsafe_allow_html=True)

    if st.session_state.chat_history:
        if st.button("🗑️ Clear conversation"):
            st.session_state.chat_history = []
            st.rerun()

    st.markdown("""
    <div style="margin-top:2rem; padding-top:1rem; border-top:1px solid rgba(255,255,255,0.04);">
        <p style="font-size:10px; color:#2e2c40; line-height:1.6;">
            Answers grounded in your document only.<br>
            Nothing stored on any server.<br><br>
            Built with Streamlit · Gemini 2.5 · FAISS
        </p>
    </div>
    """, unsafe_allow_html=True)