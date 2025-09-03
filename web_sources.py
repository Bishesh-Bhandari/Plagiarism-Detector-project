import requests
from bs4 import BeautifulSoup

def fetch_web_text(url):
    """Fetches and cleans text from a given URL."""
    try:
        res = requests.get(url, timeout=5)
        soup = BeautifulSoup(res.text, "html.parser")

        # Extract svisible text
        paragraphs = soup.find_all("p")
        content = " ".join(p.text for p in paragraphs)
        return content.strip()
    except Exception as e:
        return f"Error fetching content: {e}"
