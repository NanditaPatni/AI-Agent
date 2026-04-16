from langchain_community.tools import WikipediaQueryRun, DuckDuckGoSearchRun
from langchain_community.utilities import WikipediaAPIWrapper
from datetime import datetime

# Search tool
search_tool = DuckDuckGoSearchRun()

# Wikipedia tool
wiki_tool = WikipediaQueryRun(
    api_wrapper=WikipediaAPIWrapper(top_k_results=1)
)

# Save tool
def save_to_txt(data: str):
    filename = f"research_{datetime.now().strftime('%H%M%S')}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(data)
    return f"Saved to {filename}"

class SaveTool:
    def run(self, data):
        return save_to_txt(data)

save_tool = SaveTool()