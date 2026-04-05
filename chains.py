from langchain_core.runnables   import RunnablePassthrough, RunnableLambda, RunnableBranch
from langchain_core.output_parsers import StrOutputParser

from llm        import llm
from transcript import extract_transcript
from prompts    import summarizer_prompt, web_dev_template
from agent      import recursive_summarize

# ── Helper: check if transcript is long or short ──────────────────────────────
# FROM YOUR CODE Line 179-182 (Screenshot 4)
def estimate_transcript_length(link: str) -> bool:
    """
    Returns True  → transcript is LONG  (1000+ words) → use long_summarizer
    Returns False → transcript is SHORT              → use base_summarizer
    """
    transcript = extract_transcript(link)
    return len(transcript.split()) >= 1000


# ── Chain 1: base_summarizer (Screenshot 2, Line 94-95) ──────────────────────
# For SHORT transcripts — sends full transcript to Gemini in one shot
base_summarizer = (
    RunnablePassthrough()
    | RunnableLambda(extract_transcript)
    | summarizer_prompt
    | llm
    | StrOutputParser()
)


# ── Chain 2: long_summarizer (Screenshot 4, Line 173) ────────────────────────
# For LONG transcripts — uses agent to chunk and summarize recursively
long_summarizer = (
    RunnablePassthrough()
    | RunnableLambda(extract_transcript)
    | RunnableLambda(recursive_summarize)
)


# ── Chain 3: smart_summarizer (Screenshot 4, Lines 184-189) ──────────────────
# Automatically picks base_summarizer or long_summarizer
# based on transcript length
smart_summarizer = RunnableBranch(
    # If transcript >= 1000 words → use long_summarizer
    (RunnableLambda(estimate_transcript_length), long_summarizer),
    # Else → use base_summarizer
    base_summarizer
)


# ── Chain 4: webpage_chain (Screenshot 5, Lines 226-228) ─────────────────────
# Takes article text → generates full HTML/CSS/JS webpage
webpage_chain = web_dev_template | llm | StrOutputParser()
