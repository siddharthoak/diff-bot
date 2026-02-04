import requests
from typing import Optional, Dict, Any
from dotenv import load_dotenv
import os

load_dotenv()

class DiffbotCrawler:
    """A class to crawl and extract data using Diffbot API."""
    
    def __init__(self):
        """
        Initialize the Diffbot crawler.
        
        Args:
            api_key: Your Diffbot API key
        """
        self.api_key = os.getenv('DIFF_BOT_KEY')
        self.base_url = "https://api.diffbot.com/v3/article"
    
    def crawl_content(self, url: str) -> Optional[Dict[str, Any]]:
        """
        Crawl a URL to extract content.
        
        Args:
            url: The URL to crawl
            
        Returns:
            Dictionary containing extracted data or None if request fails
        """
        params = {
            'token': self.api_key,
            'url': url
        }
        
        try:
            response = requests.get(self.base_url, params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error crawling URL: {e}")
            return None
    
    def extract_items(self, data: Dict[str, Any]) -> list:
        """
        Extract information from crawled data.
        
        Args:
            data: The JSON response from Diffbot
            
        Returns:
            List of extracted information
        """
        if not data or 'objects' not in data:
            return []
        
        items = []
        for obj in data['objects']:
            item_info = {
                'title': obj.get('title'),
                'text': obj.get('text'),
                # 'author': obj.get('author'),
                # 'date': obj.get('date'),
                # 'images': obj.get('images', [])
            }
            items.append(item_info)
        
        return items


# Example usage:
# crawler = DiffbotCrawler(api_key="YOUR_DIFFBOT_API_KEY")
# data = crawler.crawl_content("https://example.com/article")
# if data:
#     items = crawler.extract_items(data)
#     for item in items:
#         print(item)

if __name__ == "__main__":
    crawler = DiffbotCrawler()
    url = "https://www.adventurouskate.com/prague-restaurants"
    data = crawler.crawl_content(url)
    if data:
        items = crawler.extract_items(data)
        for item in items:
            print(item)
