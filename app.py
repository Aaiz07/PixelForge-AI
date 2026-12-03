
import streamlit as st
from pathlib import Path
from datetime import datetime
from PIL import Image

from utils.image_generator import generate_image


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="PixelForge AI | Creative Studio",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "gallery" not in st.session_state:
    st.session_state.gallery = []

if "generation_count" not in st.session_state:
    st.session_state.generation_count = 0


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background:
        radial-gradient(ellipse at 5% 0%, #38205b 0%, transparent 35%),
        radial-gradient(ellipse at 95% 15%, #51213f 0%, transparent 30%),
        #11111b;
    color: #f5f1ff;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2rem;
    max-width: 1450px;
}

section[data-testid="stSidebar"] {
    background: #191827;
    border-right: 1px solid #343044;
}

.hero {
    padding: 35px;
    border-radius: 24px;
    background: linear-gradient(
        120deg,
        #402269,
        #773a86,
        #a44370
    );
    border: 1px solid #9d68b8;
    margin-bottom: 25px;
}

.hero h1 {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 48px;
    font-weight: 700;
    margin: 0;
    color: white;
}

.hero p {
    color: #f1dffb;
    font-size: 16px;
    margin-top: 10px;
}

.eyebrow {
    color: #f5c4ff;
    letter-spacing: 2px;
    font-size: 12px;
    font-weight: 700;
}

.section-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 25px;
    font-weight: 700;
    color: white;
}

div.stButton > button {
    background: linear-gradient(90deg, #a855f7, #ec4899);
    color: white;
    border: none;
    border-radius: 12px;
    min-height: 48px;
    font-weight: 700;
    transition: 0.2s;
}

div.stButton > button:hover {
    border: 1px solid white;
    color: white;
    transform: translateY(-2px);
}

div.stDownloadButton > button {
    background: #29243b;
    color: white;
    border: 1px solid #76519b;
    border-radius: 10px;
}

div[data-baseweb="input"] input,
div[data-baseweb="textarea"] textarea {
    background-color: #211d31;
    color: white;
}

div[data-baseweb="select"] > div {
    background-color: #211d31;
    color: white;
}

.metric-card {
    background: #211d31;
    border: 1px solid #443455;
    border-radius: 15px;
    padding: 18px;
    text-align: center;
}

.metric-number {
    font-size: 27px;
    font-weight: 700;
    color: #e8a6ff;
}

.metric-label {
    color: #b9abc9;
    font-size: 13px;
}

div[data-testid="stImage"] img {
    border-radius: 15px;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SIDEBAR - CUSTOMER-FACING SETTINGS ONLY
# --------------------------------------------------

with st.sidebar:

    st.markdown("""
    <h1 style="font-family:Space Grotesk;color:#e5b2ff;">
        🎨 PixelForge
    </h1>
    <p style="color:#aaa0bb;">Your AI creative studio</p>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### 🖌️ Creation Settings")

    style = st.selectbox(
        "Art style",
        [
            "Realistic Photography",
            "Cinematic",
            "Anime",
            "Digital Art",
            "3D Render",
            "Fantasy Art",
            "Cyberpunk",
            "Watercolor"
        ]
    )

    mood = st.selectbox(
        "Visual mood",
        [
            "Vibrant",
            "Dreamy",
            "Dark and dramatic",
            "Peaceful",
            "Mysterious",
            "Futuristic"
        ]
    )

    st.divider()

    st.markdown("""
    <div style="padding:12px 0;">
        <p style="color:#b9abc9;font-size:13px;">
            ✨ Create something extraordinary.
        </p>
        <p style="color:#8e849e;font-size:11px;">
            PixelForge AI • Version 1.0
        </p>
    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# HERO SECTION
# --------------------------------------------------

st.markdown("""
<div class="hero">
    <div class="eyebrow">GENERATIVE AI IMAGE STUDIO</div>
    <h1>Imagine it. Create it. ✨</h1>
    <p>
        Transform your ideas into beautiful AI-generated artwork.
        Describe your imagination and let PixelForge bring it to life.
    </p>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# METRICS
# --------------------------------------------------

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-number">
            {st.session_state.generation_count}
        </div>
        <div class="metric-label">
            Images generated this session
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-number">✨</div>
        <div class="metric-label">Creative possibilities</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-number">∞</div>
        <div class="metric-label">Imagine without limits</div>
    </div>
    """, unsafe_allow_html=True)


st.write("")


# --------------------------------------------------
# IMAGE GENERATION FORM
# --------------------------------------------------

st.markdown(
    '<div class="section-title">✨ Create your masterpiece</div>',
    unsafe_allow_html=True
)

with st.form("generation_form"):

    prompt = st.text_area(
        "Describe the image you want to create",
        placeholder=(
            "Example: A futuristic city floating above the clouds, "
            "golden sunset, cinematic lighting, incredible details..."
        ),
        height=130
    )

    negative_prompt = st.text_input(
        "Additional instructions (optional)",
        placeholder="Example: no text, no watermark, no blurry details"
    )

    generate_button = st.form_submit_button(
        "✨ Generate My Image",
        use_container_width=True
    )


# --------------------------------------------------
# IMAGE GENERATION
# --------------------------------------------------

if generate_button:

    if not prompt.strip():

        st.warning("Please enter an image description first.")

    else:

        final_prompt = (
            f"{prompt.strip()}. "
            f"Art style: {style}. "
            f"Visual mood: {mood}."
        )

        if negative_prompt.strip():
            final_prompt += (
                f" Additional instructions: "
                f"{negative_prompt.strip()}."
            )

        output_dir = Path("generated_images")
        output_dir.mkdir(exist_ok=True)

        filename = datetime.now().strftime(
            "pixelforge_%Y%m%d_%H%M%S.jpg"
        )

        output_path = output_dir / filename

        try:

            with st.spinner(
                "🎨 PixelForge is creating your artwork..."
            ):

                image_path = generate_image(
                    final_prompt,
                    str(output_path)
                )

            st.session_state.generation_count += 1

            st.session_state.gallery.insert(
                0,
                {
                    "path": image_path,
                    "prompt": final_prompt,
                    "style": style,
                    "time": datetime.now().strftime(
                        "%d %b %Y, %I:%M %p"
                    )
                }
            )

            st.success("Your artwork is ready!")

        except Exception as error:

            st.error(f"Generation failed: {error}")


# --------------------------------------------------
# LATEST GENERATED IMAGE
# --------------------------------------------------

if st.session_state.gallery:

    latest = st.session_state.gallery[0]

    st.divider()

    st.markdown(
        '<div class="section-title">🖼️ Your latest creation</div>',
        unsafe_allow_html=True
    )

    image = Image.open(latest["path"])

    left, right = st.columns([1.5, 1])

    with left:

        st.image(
            image,
            use_container_width=True
        )

    with right:

        st.markdown("### Artwork Details")

        st.write("**Style:**", latest["style"])

        st.write("**Created:**", latest["time"])

        st.write("**Prompt:**")

        st.info(latest["prompt"])

        with open(latest["path"], "rb") as file:

            image_bytes = file.read()

        st.download_button(
            "⬇️ Download Image",
            data=image_bytes,
            file_name=Path(latest["path"]).name,
            mime="image/jpeg",
            use_container_width=True
        )


# --------------------------------------------------
# GENERATION GALLERY
# --------------------------------------------------

if len(st.session_state.gallery) > 1:

    st.divider()

    st.markdown(
        '<div class="section-title">🎭 Your creation gallery</div>',
        unsafe_allow_html=True
    )

    gallery_items = st.session_state.gallery[1:]

    cols = st.columns(3)

    for index, item in enumerate(gallery_items):

        with cols[index % 3]:

            st.image(
                item["path"],
                use_container_width=True
            )

            st.caption(item["style"])

            with open(item["path"], "rb") as file:

                st.download_button(
                    "⬇️ Download",
                    data=file.read(),
                    file_name=Path(item["path"]).name,
                    mime="image/jpeg",
                    key=f"download_{index}"
                )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.markdown("""
<div style="text-align:center;color:#a99bb9;padding:20px;">
    <h3 style="color:#e5b2ff;">PixelForge AI 🎨</h3>
    Crafted with creativity and AI.
    <br><br>
    Turning imagination into reality.
</div>
""", unsafe_allow_html=True)
