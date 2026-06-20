import os 
import requests
from bs4 import BeautifulSoup
from tavily import TavilyClient
from dotenv import load_dotenv
from langchain.tools import tool
from rich import print

load_dotenv()

# Setup Tavily Client
tavily = TavilyClient(api_key=os.getenv("Tavily_API_KEY"))

@tool
def web_search(query: str) -> str:
    """Search the web for recent and reliable information on a topic. Returns Titles, URLs and snippets."""
    results = tavily.search(query=query, max_results=5)
    out = []
    for r in results['results']:
        out.append(
            f"Title: {r['title']}\nURL: {r['url']}\nSnippet: {r['content'][:300]}\n"
        )
    # Fixed: Placed the .join() logic outside of the string quotes correctly
    return "\n-----------\n".join(out)
   
@tool
def scrape_url(url: str) -> str:
    """Search and return clean text content from a given URL for deeper reading."""
    try:
        resp = requests.get(url, timeout=8, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(resp.text, "html.parser")
        
        # Decompose elements that carry noise
        for tag in soup(["script", "style", "nav", "footer"]):
            tag.decompose()
            
        return soup.get_text(separator=" ", strip=True)[:3000]
    except Exception as e:
        return f"Could not scrape URL: {str(e)}"

# Fixed: Wrapped test runner inside a main block so it doesn't execute during imports
if __name__ == "__main__":
    print(scrape_url.invoke("https://www.cricbuzz.com/profiles/1413/virat-kohli"))