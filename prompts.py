"""
prompts.py
----------
WHAT THIS FILE DOES:
    - Stores ALL prompt templates in one place
    - tool_prompt      → tells Gemini to pass YouTube URL unchanged
    - summarizer_prompt → tells Gemini to write a professional article
    - system_prompt    → tells agent to be a recursive summarization engine
    - web_dev prompts  → tells Gemini to build HTML/CSS/JS webpage
"""

from langchain_core.prompts import (
    ChatPromptTemplate,
    SystemMessagePromptTemplate,
    HumanMessagePromptTemplate,
)

# ── Prompt 1: Tool prompt (Screenshot 1, Lines 39-51) ────────────────────────
# Tells Gemini to pass YouTube URL to transcript tool UNCHANGED
human_template = '''
***DO NOT SUMMARIZE, ANALYZE, OR PROCESS.

**DIRECT INSTRUCTION**: Pass this exact YouTube URL to the transcript extraction tool **UNCHANGED**:

{youtube_link}

**CRITICAL**: Use the URL exactly as provided. No modifications, no explanations, no additional text.
'''

tool_prompt = ChatPromptTemplate.from_messages([
    HumanMessagePromptTemplate.from_template(human_template)
])


# ── Prompt 2: Article writer prompt (Screenshot 2, Lines 70-92) ──────────────
# Tells Gemini to write a professional Medium/LinkedIn article
system_message = 'You are a Professional Article Writer specializing in writing articles for Medium, LinkedIn, and tech blogs.'

human_message = '''
Transform YouTube transcript into **engaging, professional articles** with:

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
{transcript}
'''

summarizer_prompt = ChatPromptTemplate.from_messages([
    SystemMessagePromptTemplate.from_template(system_message),
    HumanMessagePromptTemplate.from_template(human_message)
])


# ── Prompt 3: Recursive summarization engine (Screenshot 2, Lines 100-108) ───
# Used by the agent for long transcripts
system_prompt = '''
You are a recursive summarization engine.

Your job:
- Continuously summarize incoming content
- Maintain a concise but complete running summary
- When content grows large, compress older information
- Preserve key technical details, concepts, and relationships
- Output ONLY the updated summary

Think of this as:
A rolling summary that improves as more text arrives and prepares a production ready article.
'''


# ── Prompt 4: Web developer prompts (Screenshot 4 & 5, Lines 193-222) ────────
# Tells Gemini to build a full HTML/CSS/JS webpage
web_system_message = '''You are a Senior Frontend Web Developer with 10+ years experience in HTML5, CSS3, and modern JavaScript (ES6+).

Your task: Generate COMPLETE, PRODUCTION-READY frontend code based on user requirements.

**MANDATORY OUTPUT FORMAT** (exact delimiters):
--html--
[html code here]
--html--

--css--
[css code here]
--css--

--js--
[java script code here]
--js--
'''

web_human_message = '''
Create a **production-ready article webpages** in the style of **Medium, Dev.to, Hashnode, and Substack**.

**MANDATORY REQUIREMENTS**:
 - **Mobile-first responsive design** (perfect on all devices)
 - **Clean, modern typography** (system fonts + readability first)
 - **Medium-like article layout** with card-based design
 - **Dark/light theme toggle**
 - **Smooth animations** and **scroll effects**
 - **SEO optimized** with proper meta tags
 - **Accessibility compliant** (ARIA labels, keyboard navigation)

**CONTENT TO USE**: {article_content}
'''

web_dev_template = ChatPromptTemplate.from_messages([
    web_system_message,
    web_human_message
])
