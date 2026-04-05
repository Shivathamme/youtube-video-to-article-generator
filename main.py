import os
import streamlit as st
from dotenv import load_dotenv

# ── Load .env file (your Gemini API key) ─────────────────────────────────────
load_dotenv()

# ── Import all our separate files ────────────────────────────────────────────
from chains     import smart_summarizer, webpage_chain
from save_files import save_website_files


# ─────────────────────────────────────────────────────────────────────────────
#  PAGE SETUP
# ─────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title = "Video → Article",
    page_icon  = "🎬",
    layout     = "centered"
)


# ─────────────────────────────────────────────────────────────────────────────
#  HEADER
# ─────────────────────────────────────────────────────────────────────────────
st.title("🎬 Video → Article Generator")
st.caption("Paste a YouTube URL → Get a Medium-ready article + full webpage")
st.divider()


# ─────────────────────────────────────────────────────────────────────────────
#  API KEY CHECK
#  Checks if your .env file has GOOGLE_API_KEY
#  If not → shows error and stops
# ─────────────────────────────────────────────────────────────────────────────
api_key = os.environ.get("GOOGLE_API_KEY", "")

if not api_key or api_key == "your_gemini_api_key_here":
    st.error("""
⚠️ **Gemini API key not found!**

Create a `.env` file in your project folder and add:
```
GOOGLE_API_KEY=your_actual_key_here
```
Get your free key at → https://aistudio.google.com/app/apikey
""")
    st.stop()


# ─────────────────────────────────────────────────────────────────────────────
#  STEP 1 — YouTube URL Input
# ─────────────────────────────────────────────────────────────────────────────
st.subheader("📎 Step 1 — Paste YouTube URL")

youtube_url = st.text_input(
    label            = "YouTube URL",
    placeholder      = "https://www.youtube.com/watch?v=...",
    label_visibility = "collapsed"
)

generate_btn = st.button(
    label               = "🚀 Generate Article & Webpage",
    use_container_width = True
)

st.markdown("<br>", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────────
#  GENERATION PIPELINE
#  Runs when user clicks the Generate button
# ─────────────────────────────────────────────────────────────────────────────
if generate_btn:

    # Validate URL was entered
    if not youtube_url.strip():
        st.warning("⚠️ Please enter a YouTube URL first.")
        st.stop()

    st.divider()
    st.subheader("⏳ Generating...")

    # Progress bar + status message
    progress = st.progress(0)
    status   = st.empty()

    try:

        # ── Step 1: Generate Article ──────────────────────────────────────────
        # smart_summarizer from chains.py automatically picks:
        #   → base_summarizer for short videos (one shot)
        #   → long_summarizer for long videos  (agent + chunks)
        status.write("✍️  Step 1 of 3 — Writing article from transcript...")
        progress.progress(15)

        article = smart_summarizer.invoke(youtube_url.strip())

        progress.progress(50)
        status.write("✅ Article written!")

        # ── Step 2: Build Webpage ─────────────────────────────────────────────
        # webpage_chain from chains.py
        # Sends article → Gemini → gets back HTML + CSS + JS
        status.write("🌐 Step 2 of 3 — Building HTML webpage...")
        progress.progress(60)

        webpage_response = webpage_chain.invoke({'article_content': article})

        progress.progress(80)
        status.write("✅ Webpage built!")

        # ── Step 3: Save Files ────────────────────────────────────────────────
        # save_website_files from save_files.py
        # Saves index.html, style.css, script.js, website.zip to output/
        status.write("💾 Step 3 of 3 — Saving files to output/ folder...")
        progress.progress(90)

        zip_path = save_website_files(webpage_response)

        progress.progress(100)

        # Clear progress UI
        progress.empty()
        status.empty()

        # Save results to session so they stay after button click
        st.session_state["article"]          = article
        st.session_state["webpage_response"] = webpage_response
        st.session_state["zip_path"]         = zip_path

        st.success("🎉 Done! Your article and webpage are ready below.")

    except Exception as e:
        progress.empty()
        status.empty()
        st.error(f"❌ Something went wrong:\n\n`{str(e)}`")


# ─────────────────────────────────────────────────────────────────────────────
#  RESULTS SECTION
#  Shows after generation is complete
#  Stays on screen even after clicking buttons
# ─────────────────────────────────────────────────────────────────────────────
if "article" in st.session_state:

    st.divider()
    st.subheader("📥 Step 2 — Download Your Files")

    # Two download buttons side by side
    col1, col2 = st.columns(2)

    # Download Article as markdown file
    with col1:
        st.download_button(
            label               = "📝 Download Article (.md)",
            data                = st.session_state["article"],
            file_name           = "article.md",
            mime                = "text/markdown",
            use_container_width = True
        )

    # Download full website as zip
    with col2:
        zip_path = st.session_state["zip_path"]
        if os.path.exists(zip_path):
            with open(zip_path, "rb") as f:
                st.download_button(
                    label               = "📦 Download Website (.zip)",
                    data                = f.read(),
                    file_name           = "website.zip",
                    mime                = "application/zip",
                    use_container_width = True
                )

    st.markdown("<br>", unsafe_allow_html=True)
    st.divider()

    # ── Tabs: Article Text | Webpage Preview ─────────────────────────────────
    st.subheader("👀 Step 3 — Preview Results")

    tab1, tab2 = st.tabs(["📝 Article Text", "🌐 Webpage Preview"])

    # Tab 1: Show the written article
    with tab1:
        st.markdown(st.session_state["article"])

    # Tab 2: Show live HTML preview of the webpage
    with tab2:
        webpage_response = st.session_state["webpage_response"]

        if "--html--" in webpage_response:
            html_content = webpage_response.split("--html--")[1]
            st.components.v1.html(html_content, height=700, scrolling=True)
        else:
            st.info("HTML preview not available.")