
import os
import time
import requests
import streamlit as st
from dotenv import load_dotenv
from prompts import get_prompt

# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = "gemini-3.5-flash"

API_URL = (
    f"https://generativelanguage.googleapis.com/v1beta/"
    f"models/{MODEL}:generateContent"
)

st.set_page_config(
    page_title="AI Writing Studio",
    page_icon="✍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "selected_tool" not in st.session_state:
    st.session_state.selected_tool = "Blog Writer"

if "generated_text" not in st.session_state:
    st.session_state.generated_text = ""

if "output_tool" not in st.session_state:
    st.session_state.output_tool = ""

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #f5f5ff;
}

#MainMenu, footer {
    visibility: hidden;
}

/* SIDEBAR BACKGROUND */

[data-testid="stSidebar"] {
    background: linear-gradient(
        160deg,
        #17132f 0%,
        #241b45 55%,
        #302052 100%
    );
}

[data-testid="stSidebar"] .block-container {
    padding-top: 0.8rem !important;
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 0.5rem !important;
}

[data-testid="stSidebar"] * {
    color: #ffffff;
}

/* SIDEBAR BRANDING */

.sidebar-brand {
    padding: 8px 0 12px 0;
}

.brand-icon {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 48px;
    height: 48px;
    border-radius: 15px;
    font-size: 27px;
    background: linear-gradient(
        135deg,
        #8b5cf6,
        #d946ef,
        #f59e0b
    );
    box-shadow: 0 5px 22px rgba(168, 85, 247, 0.4);
    margin-bottom: 13px;
}

.sidebar-title {
    font-size: 23px;
    font-weight: 800;
    letter-spacing: 0.2px;
    line-height: 1.3;
    background: linear-gradient(
        90deg,
        #ffffff 0%,
        #ffe69a 43%,
        #e9b7ff 100%
    );
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    filter: drop-shadow(0 2px 8px rgba(203, 164, 255, 0.2));
    margin-bottom: 8px;
}

.sidebar-subtitle {
    color: #d2c6f3;
    font-size: 12px;
    letter-spacing: 0.35px;
    margin-bottom: 15px;
}

.brand-line {
    width: 100%;
    max-width: 230px;
    height: 4px;
    border-radius: 10px;
    background: linear-gradient(
        90deg,
        #fbbf24,
        #e879f9,
        #a78bfa
    );
    box-shadow: 0 0 12px rgba(192, 132, 252, 0.35);
    margin-bottom: 18px;
}

/* SIDEBAR SECTION HEADINGS */

.sidebar-section {
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 0.6px;
    margin-top: 25px;
    margin-bottom: 13px;
    color: #e5d7ff;
}

.sidebar-features {
    font-size: 13px;
    line-height: 2.15;
    color: #e5e0f5;
}

/* NAVIGATION BUTTONS */

[data-testid="stSidebar"] .stButton > button {
    width: 100%;
    min-height: 48px;
    border: 1px solid rgba(255,255,255,0.13);
    border-radius: 12px;
    background: rgba(255,255,255,0.07);
    color: #ffffff;
    font-weight: 600;
    text-align: left;
    transition: all 0.2s ease;
}

[data-testid="stSidebar"] .stButton > button:hover {
    background: linear-gradient(
        90deg,
        #6845d5,
        #9364ef
    );
    border-color: #c4a8ff;
    transform: translateX(3px);
}

/* SIDEBAR FOOTER */

.sidebar-footer {
    margin-top: 30px;
    padding-top: 15px;
    border-top: 1px solid rgba(255,255,255,0.18);
    color: #d2c6f3;
    font-size: 12px;
}

/* HERO SECTION */

.hero {
    background: linear-gradient(
        110deg,
        #382276 0%,
        #6944d2 55%,
        #936bf2 100%
    );
    padding: 42px 40px;
    border-radius: 22px;
    color: white;
    margin-bottom: 38px;
    box-shadow: 0 12px 30px rgba(83, 55, 160, 0.16);
}

.hero h1 {
    color: white;
    font-size: 34px;
    font-weight: 800;
    margin-bottom: 15px;
}

.hero p {
    color: #f1edff;
    font-size: 15px;
    line-height: 1.7;
    margin-bottom: 0;
}

/* MAIN PAGE HEADINGS */

.section-heading {
    color: #211b43;
    font-size: 23px;
    font-weight: 800;
    margin-bottom: 8px;
}

.tool-description {
    color: #6f6b80;
    font-size: 14px;
    line-height: 1.7;
    margin-bottom: 22px;
}

/* SELECTED TOOL PANEL */

.workspace-panel {
    background: white;
    border: 1px solid #e8e5f2;
    border-radius: 18px;
    padding: 25px;
    margin-top: 15px;
    margin-bottom: 25px;
    box-shadow: 0 5px 18px rgba(39, 28, 79, 0.045);
}

.workspace-title {
    color: #282044;
    font-size: 25px;
    font-weight: 750;
    margin-bottom: 8px;
}

/* INPUT FIELDS */

.stTextInput input,
.stTextArea textarea,
.stSelectbox div[data-baseweb="select"] {
    border-radius: 10px !important;
    border-color: #dcd7ec !important;
}

.stTextInput label,
.stTextArea label,
.stSelectbox label,
.stSlider label {
    color: #292344 !important;
    font-weight: 600 !important;
}

/* MAIN BUTTONS */

.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(
        90deg,
        #6845d5,
        #9063ed
    );
    color: white;
    border: none;
    border-radius: 10px;
    min-height: 45px;
    font-weight: 650;
    transition: all 0.2s ease;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    color: white;
    border: none;
    box-shadow: 0 5px 15px rgba(104, 69, 213, 0.25);
    transform: translateY(-2px);
}

/* OUTPUT PANEL */

.output-panel {
    background: white;
    border: 1px solid #e7e2f2;
    border-radius: 16px;
    padding: 22px;
    margin-top: 20px;
}

/* PAGE SPACING */

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown("""
    <div class="sidebar-brand">
        <div class="brand-icon">✍️</div>
        <div class="sidebar-title">AI WRITING STUDIO</div>
        <div class="sidebar-subtitle">
            Your ideas, beautifully written.
        </div>
        <div class="brand-line"></div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="sidebar-section">YOUR CREATIVE TOOLS</div>',
        unsafe_allow_html=True
    )

    tools = [
        ("✍️", "Blog Writer"),
        ("✉️", "Email Writer"),
        ("💻", "Code Explainer"),
        ("📱", "Social Media Post")
    ]

    for emoji, tool_name in tools:
        if st.button(
            f"{emoji}  {tool_name}",
            key=f"nav_{tool_name}",
            use_container_width=True
        ):
            st.session_state.selected_tool = tool_name
            st.rerun()

    st.markdown(
        '<div class="sidebar-section">✨ FEATURES</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="sidebar-features">
        • AI-powered generation<br>
        • Custom creativity control<br>
        • Ready-to-download content<br>
        • Beginner-friendly tools
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="sidebar-footer">
        Powered by Google Gemini AI
    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# MAIN HERO SECTION
# --------------------------------------------------

st.markdown("""
<div class="hero">
    <h1>✦ Create Something Amazing</h1>
    <p>
        Your intelligent writing partner. Generate blogs,
        professional emails, code explanations and social
        media content in seconds.
    </p>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# DYNAMIC WORKSPACE
# --------------------------------------------------

st.markdown(
    '<div class="section-heading">Explore Your Creative Workspace</div>',
    unsafe_allow_html=True
)

selected_tool = st.session_state.selected_tool

tool_information = {
    "Blog Writer": {
        "emoji": "✍️",
        "description": (
            "Create informative and engaging blogs with attractive "
            "titles, introductions, headings and conclusions."
        )
    },
    "Email Writer": {
        "emoji": "✉️",
        "description": (
            "Write clear, polite and professional emails for "
            "college, workplace and everyday communication."
        )
    },
    "Code Explainer": {
        "emoji": "💻",
        "description": (
            "Understand programming code step by step with "
            "simple explanations, important concepts and examples."
        )
    },
    "Social Media Post": {
        "emoji": "📱",
        "description": (
            "Create engaging social media content with attractive "
            "openings, relevant captions, hashtags and calls to action."
        )
    }
}

info = tool_information[selected_tool]

st.markdown(
    f"""
    <div class="workspace-panel">
        <div class="workspace-title">
            {info["emoji"]} {selected_tool}
        </div>
        <div class="tool-description">
            {info["description"]}
        </div>
    </div>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# TOOL-SPECIFIC INPUTS
# --------------------------------------------------

topic = ""
details = ""

with st.form(key=f"form_{selected_tool}"):

    if selected_tool == "Blog Writer":

        topic = st.text_input(
            "Blog Topic",
            placeholder="Example: Benefits of Artificial Intelligence"
        )

        details = st.text_area(
            "Keywords / Additional Details",
            placeholder="Example: Education, healthcare, business...",
            height=120
        )

    elif selected_tool == "Email Writer":

        topic = st.text_input(
            "Email Purpose",
            placeholder="Example: Request for two days leave"
        )

        details = st.text_area(
            "Additional Details",
            placeholder="Example: Personal work, class teacher, dates...",
            height=120
        )

    elif selected_tool == "Code Explainer":

        language = st.selectbox(
            "Programming Language",
            [
                "Python",
                "Java",
                "C",
                "C++",
                "JavaScript",
                "Other"
            ]
        )

        if language == "Other":
            language = st.text_input(
                "Enter Programming Language",
                placeholder="Enter the language name"
            )

        topic = st.text_area(
            "Paste Your Code",
            placeholder="Paste your programming code here...",
            height=200
        )

        details = language

    elif selected_tool == "Social Media Post":

        topic = st.selectbox(
            "Select Platform",
            [
                "LinkedIn",
                "Instagram",
                "Facebook",
                "X (Twitter)"
            ]
        )

        details = st.text_area(
            "Post Details",
            placeholder="Example: Importance of AI learning for students...",
            height=120
        )

    temperature = st.slider(
        "Creativity Level",
        min_value=0.0,
        max_value=1.0,
        value=0.7,
        step=0.1,
        help="Lower values give more focused responses. Higher values allow more creativity."
    )

    generate = st.form_submit_button(
        "✨ Generate Content",
        use_container_width=True
    )


# --------------------------------------------------
# GEMINI CONTENT GENERATION
# --------------------------------------------------

if generate:

    if not API_KEY:
        st.error(
            "Gemini API key not found. Please check your .env file."
        )

    elif not topic.strip():
        st.warning("Please enter the required topic or content.")

    elif not details.strip():
        st.warning("Please provide the additional details.")

    else:

        prompt = get_prompt(selected_tool, topic, details)

        payload = {
            "contents": [
                {
                    "parts": [
                        {"text": prompt}
                    ]
                }
            ],
            "generationConfig": {
                "temperature": temperature
            }
        }

        headers = {
            "Content-Type": "application/json"
        }

        params = {
            "key": API_KEY
        }

        transient_errors = [429, 500, 502, 503, 504]
        success = False

        with st.spinner("✨ Creating your content with Gemini AI..."):

            for attempt in range(3):

                try:
                    response = requests.post(
                        API_URL,
                        headers=headers,
                        params=params,
                        json=payload,
                        timeout=90
                    )

                    if response.status_code == 200:

                        result = response.json()
                        candidates = result.get("candidates", [])

                        if candidates:
                            generated_text = (
                                candidates[0]
                                .get("content", {})
                                .get("parts", [{}])[0]
                                .get("text", "")
                            )

                            if generated_text.strip():
                                st.session_state.generated_text = generated_text
                                st.session_state.output_tool = selected_tool
                                success = True
                                break

                        st.error(
                            "Gemini did not return text. "
                            "Please try a different input."
                        )
                        break

                    elif response.status_code in transient_errors:

                        if attempt < 2:
                            time.sleep(2 ** (attempt + 1))
                        else:
                            st.error(
                                f"Gemini is temporarily unavailable "
                                f"(HTTP {response.status_code}). "
                                "Please try again later."
                            )

                    else:
                        try:
                            error_message = response.json().get(
                                "error", {}
                            ).get("message", response.text)
                        except ValueError:
                            error_message = response.text

                        st.error(
                            f"Gemini API error ({response.status_code}): "
                            f"{error_message}"
                        )
                        break

                except requests.exceptions.Timeout:
                    if attempt < 2:
                        time.sleep(2 ** (attempt + 1))
                    else:
                        st.error(
                            "The request timed out. Please try again."
                        )

                except requests.exceptions.RequestException as error:
                    if attempt < 2:
                        time.sleep(2 ** (attempt + 1))
                    else:
                        st.error(f"Connection error: {error}")

                except (ValueError, KeyError, IndexError) as error:
                    st.error(
                        f"Could not process Gemini's response: {error}"
                    )
                    break

        if success:
            st.success("Your content has been generated successfully!")


# --------------------------------------------------
# GENERATED OUTPUT
# --------------------------------------------------

if (
    st.session_state.generated_text
    and st.session_state.output_tool == selected_tool
):

    st.markdown("---")

    st.markdown(
        '<div class="section-heading">Your Generated Content</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="output-panel">',
        unsafe_allow_html=True
    )

    st.markdown(st.session_state.generated_text)

    st.markdown("</div>", unsafe_allow_html=True)

    st.download_button(
        label="⬇️ Download Your Content",
        data=st.session_state.generated_text,
        file_name=f"{selected_tool.lower().replace(' ', '_')}.txt",
        mime="text/plain",
        use_container_width=True
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center; color:#858096; font-size:12px;">
        AI Writing Studio &nbsp;|&nbsp; Powered by Google Gemini AI
    </div>
    """,
    unsafe_allow_html=True
)
