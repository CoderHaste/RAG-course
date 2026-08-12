import streamlit as st

from llm_service import ask_ai
from resume_service import extract_resume_text
from resume_prompt import build_resume_analysis_prompt


st.set_page_config(
    page_title="Day 3 AI Resume Analyzer",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom styling
st.markdown(
    """
    <style>
        .main {
            padding-top: 1.5rem;
        }

        .app-header {
            padding: 0.25rem 0 1.25rem 0;
        }
        .app-header h1 {
            margin-bottom: 0.15rem;
        }
        .app-header p {
            color: #6b7280;
            font-size: 1.05rem;
            margin-top: 0;
        }

        /* Section labels */
        .section-label {
            font-weight: 600;
            font-size: 1.05rem;
            margin-bottom: 0.35rem;
            display: flex;
            align-items: center;
            gap: 0.4rem;
        }

        /* Card-like containers */
        .step-card {
            background: rgba(49, 51, 63, 0.03);
            border: 1px solid rgba(49, 51, 63, 0.08);
            border-radius: 12px;
            padding: 1.1rem 1.2rem 0.6rem 1.2rem;
            margin-bottom: 1rem;
        }

        /* Sidebar */
        section[data-testid="stSidebar"] {
            border-right: 1px solid rgba(49, 51, 63, 0.1);
        }
        .sidebar-title {
            font-weight: 700;
            font-size: 1.1rem;
            margin-bottom: 0.4rem;
        }
        .flow-step {
            background: rgba(49, 51, 63, 0.04);
            border-radius: 8px;
            padding: 0.4rem 0.6rem;
            margin-bottom: 0.35rem;
            font-size: 0.85rem;
        }
        .sidebar-caption {
            color: #6b7280;
            font-size: 0.85rem;
        }

        /* Result panel */
        .result-panel {
            border: 1px solid rgba(49, 51, 63, 0.1);
            border-radius: 14px;
            padding: 1.5rem 1.6rem;
            background: rgba(46, 160, 67, 0.04);
        }

        .app-footer {
            text-align: center;
            color: #9ca3af;
            font-size: 0.8rem;
            padding-top: 1.5rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# Header
st.markdown(
    """
    <div class="app-header">
        <h1>📄 Day 3: AI Resume Analyzer</h1>
        <p>Upload a resume, optionally add a job description, and get AI-powered resume feedback.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# Sidebar
with st.sidebar:
    st.markdown('<div class="sidebar-title">ℹ️ About This App</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="sidebar-caption">This app demonstrates a real AI application '
        'architecture:</div>',
        unsafe_allow_html=True,
    )

    st.write("")
    for step in ["User Interface", "Resume Processing", "Prompt Engineering", "LLM", "AI Report"]:
        st.markdown(f'<div class="flow-step">{step}</div>', unsafe_allow_html=True)

    st.divider()

    st.subheader("💡 Tips")
    st.markdown(
        """
        - Upload a clean **PDF, TXT, or DOCX** resume
        - Add a job description for better matching
        - Don't upload sensitive personal data in class demos
        """
    )

    st.divider()
    st.caption("Educational demo, not a hiring system")

# Resume input
col1, col2 = st.columns(2, gap="large")

with col1:
    st.markdown('<div class="section-label">📤 Resume</div>', unsafe_allow_html=True)
    with st.container(border=True):
        uploaded_file = st.file_uploader(
            "Upload your resume",
            type=["pdf", "txt", "docx"],
            label_visibility="collapsed",
        )
        st.caption("— or —")
        manual_resume_text = st.text_area(
            "Or paste resume text manually",
            height=180,
            placeholder="Paste resume text here if you do not want to upload a file...",
            label_visibility="collapsed",
        )

with col2:
    st.markdown('<div class="section-label">🎯 Job Description <span style="font-weight:400;color:#9ca3af;font-size:0.85rem;">(optional)</span></div>', unsafe_allow_html=True)
    with st.container(border=True):
        job_description = st.text_area(
            "Optional: Paste a job description for matching",
            height=268,
            placeholder="Paste job description here for tailored, role-specific feedback...",
            label_visibility="collapsed",
        )

# Extracts resume text
resume_text = ""

if uploaded_file is not None:
    try:
        resume_text = extract_resume_text(uploaded_file)
    except Exception as error:
        st.error(f"Could not extract resume text: {error}")

elif manual_resume_text.strip():
    resume_text = manual_resume_text.strip()

if resume_text:
    status_col1, status_col2 = st.columns([3, 1])
    with status_col1:
        st.success(f"✅ Resume loaded · {len(resume_text):,} characters extracted")
    with st.expander("🔍 Preview extracted resume text"):
        st.text(resume_text[:5000])

# Analyze
st.write("")
_, center, _ = st.columns([1, 1, 1])
with center:
    analyze_button = st.button("✨ Analyze Resume", type="primary", use_container_width=True)

if analyze_button:
    if not resume_text.strip():
        st.warning("Please upload a resume or paste resume text first.")
    else:
        # Limit text size for beginner lab stability.
        resume_text_for_ai = resume_text[:15000]
        job_description_for_ai = job_description[:8000]

        prompt = build_resume_analysis_prompt(
            resume_text=resume_text_for_ai,
            job_description=job_description_for_ai,
        )

        messages = [
            {
                "role": "system",
                "content": (
                    "You are a helpful, honest, and practical career coach. "
                    "You help users improve resumes using only the information provided."
                ),
            },
            {
                "role": "user",
                "content": prompt,
            },
        ]

        with st.spinner("Analyzing resume..."):
            ai_response = ask_ai(messages)

        st.markdown("---")
        st.markdown('<div class="section-label">📊 AI Resume Analysis</div>', unsafe_allow_html=True)
        with st.container(border=True):
            st.markdown(ai_response)

        st.download_button(
            label="⬇️ Download Resume Analysis",
            data=ai_response,
            file_name="resume_analysis.md",
            mime="text/markdown",
        )

# Footer
st.markdown("---")