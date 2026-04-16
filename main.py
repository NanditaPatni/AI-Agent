from dotenv import load_dotenv
from langchain_groq import ChatGroq
from tools import search_tool, wiki_tool

load_dotenv()

llm = ChatGroq(
    model="llama-3.1-8b-instant"
)

def run_agent(query):
    print("\nThinking...\n")

    context = ""

    # Wikipedia
    try:
        wiki_result = wiki_tool.run(query)
        if wiki_result:
            context += wiki_result + "\n\n"
    except:
        pass

    # Search fallback
    if not context:
        try:
            search_result = search_tool.run(query)
            if search_result:
                context += search_result + "\n\n"
        except:
            pass

    # ✅ FINAL FIXED PROMPT (always structured + correct)
    final_prompt = f"""
You are a smart and accurate AI assistant.

Answer ONLY the given question. Do NOT change topic.

Return strictly in this format:

Summary:
(1-2 lines answering the question directly)

Key Points:
- point 1
- point 2
- point 3

Detailed Explanation:
(short explanation)

Question:
{query}

Context:
{context}
"""

    response = llm.invoke(final_prompt)
    return response.content