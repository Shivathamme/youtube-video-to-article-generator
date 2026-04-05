from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain.agents         import create_agent
from langchain.agents.middleware import SummarizationMiddleware

from llm     import llm
from prompts import system_prompt


# ── Function 1: Split long text into chunks (Screenshot 3, Lines 113-118) ────
def get_text_chunks(text, chunk_size=5000, chunk_overlap=200):
    """
    Splits long transcript into smaller overlapping chunks.

    chunk_size    = 5000 chars per chunk
    chunk_overlap = 200 chars overlap between chunks
                    (so context is not lost between chunks)
    """
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", ".", " ", ""],   # priority order
    )
    return splitter.split_text(text)


# ── Function 2: Create Agent (Screenshot 3, Lines 120-132) ───────────────────
def get_agent():
    """
    Creates a LangChain Agent with SummarizationMiddleware.

    SummarizationMiddleware:
        trigger=("tokens", 1000) → summarize when hits 1000 tokens
        keep=("tokens", 200)     → keep last 200 tokens fresh
    """
    agent = create_agent(
        model=llm,
        tools=[],                    # NO tools — summarization ONLY
        system_prompt=system_prompt,
        middleware=[
            SummarizationMiddleware(
                model=llm,
                trigger=("tokens", 1000),   # summarize when hits 1000 tokens
                keep=("tokens", 200),        # preserve last 200 tokens verbatim
            ),
        ],
    )
    return agent


# ── Function 3: Recursive summarize (Screenshot 3, Lines 134-170) ────────────
def recursive_summarize(text: str) -> str:
    """
    Input  : Full long transcript text
    Output : Complete article text

    Process:
        1. Split transcript into chunks
        2. Feed each chunk to agent one by one
        3. Agent keeps a running summary
        4. Final summary = complete article
    """
    agent   = get_agent()
    chunks  = get_text_chunks(text)
    running_summary = ""

    for chunk in chunks:
        response = agent.invoke({
            "messages": [
                {
                    "role": "user",
                    "content": f"""You are summarizing technical content.

Current summary:
{running_summary}

New content:
{chunk}

While summarizing the text in the form of article strictly follow
**CRITICAL INSTRUCTIONS**:
- **IGNORE** Introductory notes like welcome, In this video
- **IGNORE** all channel names, "subscribe", "like", "comment", "follow", "check description"
- **IGNORE** marketing phrases: "my course", "my discord", "affiliate links", "sponsors"
- **FOCUS ONLY** on technical content, code, tutorials, actionable insights

**MANDATORY ARTICLE STRUCTURE** (exact Medium/LinkedIn format):
- Write in **first-person professional tone**
- Use **bold subheadings**, **numbered lists**.
- Include **code snippets** for technical videos
- Make **Actionable Steps** copy-paste ready
- End with **short summary of the article**
"""
                }
            ]
        })
        # Update running summary with latest response
        running_summary = response["messages"][-1].content

    return running_summary
