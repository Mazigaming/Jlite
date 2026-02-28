"""
Internet access module - fetch data, search, query APIs
Full access to web resources
"""
import urllib.request
import urllib.parse
import json
import re

def fetch_url(url, timeout=10):
    """Fetch URL and return content"""
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36'}
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=timeout) as response:
            return response.read().decode('utf-8', errors='ignore')
    except Exception as e:
        return f"Error fetching {url}: {e}"

def google_search(query, num_results=5):
    """Search Google for query"""
    try:
        # Using DuckDuckGo instant answer API (no key needed)
        url = f"https://api.duckduckgo.com/?q={urllib.parse.quote(query)}&format=json"
        response = fetch_url(url)
        data = json.loads(response)
        
        results = {
            "query": query,
            "abstract": data.get("AbstractText", ""),
            "abstract_url": data.get("AbstractURL", ""),
            "related_topics": []
        }
        
        # Get related topics if available
        for topic in data.get("RelatedTopics", [])[:3]:
            if "Text" in topic:
                results["related_topics"].append({
                    "title": topic.get("Text", ""),
                    "url": topic.get("FirstURL", "")
                })
        
        return results
    except Exception as e:
        return f"Search error: {e}"

def fetch_github_raw(repo, path, branch="main"):
    """Fetch raw file from GitHub"""
    try:
        url = f"https://raw.githubusercontent.com/{repo}/{branch}/{path}"
        content = fetch_url(url)
        return content
    except Exception as e:
        return f"Error fetching from GitHub: {e}"

def query_api(url, method="GET", data=None):
    """Generic API query"""
    try:
        if method == "GET":
            response = fetch_url(url)
        else:
            req = urllib.request.Request(
                url,
                data=json.dumps(data).encode('utf-8') if data else None,
                headers={'Content-Type': 'application/json'},
                method=method
            )
            with urllib.request.urlopen(req, timeout=10) as resp:
                response = resp.read().decode('utf-8')
        
        return json.loads(response)
    except Exception as e:
        return f"API error: {e}"

def get_weather(location):
    """Get weather for location (using wttr.in)"""
    try:
        url = f"https://wttr.in/{urllib.parse.quote(location)}?format=j1"
        data = query_api(url)
        if isinstance(data, dict) and "current_condition" in str(data):
            return data
        return "Could not fetch weather"
    except Exception as e:
        return f"Weather error: {e}"

def get_hacker_news_top(limit=5):
    """Get top Hacker News stories"""
    try:
        url = "https://hacker-news.firebaseio.com/v0/topstories.json"
        story_ids = query_api(url)[:limit]
        
        stories = []
        for story_id in story_ids:
            story_url = f"https://hacker-news.firebaseio.com/v0/item/{story_id}.json"
            story = query_api(story_url)
            if story:
                stories.append({
                    "title": story.get("title", ""),
                    "url": story.get("url", ""),
                    "score": story.get("score", 0)
                })
        
        return stories
    except Exception as e:
        return f"HN error: {e}"

def lookup_documentation(package, query):
    """Look up package documentation"""
    search_results = google_search(f"{package} {query} documentation")
    return search_results

def scrape_content(url, tag=None):
    """Scrape content from URL (basic)"""
    try:
        html = fetch_url(url)
        
        # Basic tag extraction
        if tag:
            pattern = f"<{tag}[^>]*>(.*?)</{tag}>"
            matches = re.findall(pattern, html, re.DOTALL | re.IGNORECASE)
            return matches[:10]  # Limit to 10 matches
        
        # Remove HTML tags
        text = re.sub('<[^<]+?>', '', html)
        # Remove excess whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        return text[:2000]  # First 2000 chars
    except Exception as e:
        return f"Scrape error: {e}"

# Usage helper
INTERNET_FUNCTIONS = {
    "search": google_search,
    "fetch": fetch_url,
    "weather": get_weather,
    "news": get_hacker_news_top,
    "github": fetch_github_raw,
    "api": query_api,
    "scrape": scrape_content,
    "docs": lookup_documentation
}
