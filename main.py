import argparse
import sys
import os

# Ensure src is in path if running from root
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.searcher import search_news
from src.storage import save_to_spreadsheet

def main():
    parser = argparse.ArgumentParser(description="News Scraper App")
    parser.add_argument("keywords", nargs="+", help="Keywords to search for")
    parser.add_argument("--output", "-o", default="news_results.xlsx", help="Output file path (default: news_results.xlsx)")
    parser.add_argument("--limit", "-n", type=int, default=10, help="Max number of results")
    parser.add_argument("--region", "-r", default="wt-wt", help="Region code (e.g., 'us-en', 'fr-fr', 'de-de'). Default: wt-wt (Global)")
    parser.add_argument("--time", "-t", default=None, choices=["d", "w", "m", "y"], help="Time limit: 'd' (day), 'w' (week), 'm' (month), 'y' (year)")

    args = parser.parse_args()

    print(f"Starting news scraper for keywords: {args.keywords}")
    
    news_items = search_news(args.keywords, max_results=args.limit, region=args.region, timelimit=args.time)
    
    if news_items:
        print(f"Found {len(news_items)} articles.")
        save_to_spreadsheet(news_items, args.output)
    else:
        print("No articles found.")

if __name__ == "__main__":
    main()
