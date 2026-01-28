from duckduckgo_search import DDGS
from datetime import datetime

def search_news(keywords: list[str], max_results: int = 20, region: str = "wt-wt", timelimit: str = None) -> list[dict]:
    """
    Searches for news articles using DuckDuckGo.
    
    Args:
        keywords: List of keywords to search for.
        max_results: Maximum number of results to return.
        region: Region code (e.g., 'wt-wt', 'us-en', 'fr-fr').
        timelimit: 'd' (day), 'w' (week), 'm' (month), 'y' (year).
        
    Returns:
        List of dictionaries containing title, url, source, and date.
    """
    query = " ".join(keywords)
    results = []
    
    print(f"Searching for: {query} (Region: {region}, Time: {timelimit})")
    
    try:
        with DDGS() as ddgs:
            # recursive=True allows for more results, but we'll stick to simple news search
            ddgs_news = ddgs.news(keywords=query, region=region, timelimit=timelimit, max_results=max_results)
            
            for r in ddgs_news:
                results.append({
                    "Title": r.get("title"),
                    "URL": r.get("url"),
                    "Source": r.get("source"),
                    "Date": r.get("date"), # Format is usually ISO
                    "FetchedAt": datetime.now().isoformat()
                })
                
    except Exception as e:
        print(f"Error during search: {e}")
        
    return results
