"""
transcript.py
-------------
WHAT THIS FILE DOES:
    - Connects to YouTube
    - Downloads the video transcript (captions/subtitles)
    - Returns transcript as plain text
"""

from langchain_community.document_loaders import YoutubeLoader

# ── Function from your original code line 54-61 ───────────────────────────────
def extract_transcript(link: str) -> str:
    """
    Input  : YouTube URL
    Output : Transcript text

    FROM YOUR CODE Line 54-61 (Screenshot 2)
    """
    loader = YoutubeLoader.from_youtube_url(link)
    docs   = loader.load()
    return docs[0].page_content
