"""Wikipedia scraper service"""
import requests
from bs4 import BeautifulSoup
from typing import Dict, List, Optional, Tuple
import re


class WikipediaScraper:
    """Service to scrape Wikipedia articles"""
    
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
    
    def validate_wikipedia_url(self, url: str) -> bool:
        """Validate if URL is a Wikipedia article URL"""
        wikipedia_patterns = [
            r'https?://[a-z]{2,3}\.wikipedia\.org/wiki/.+',
            r'https?://wikipedia\.org/wiki/.+'
        ]
        return any(re.match(pattern, url) for pattern in wikipedia_patterns)
    
    def scrape_article(self, url: str) -> Dict:
        """
        Scrape Wikipedia article and extract key information
        
        Returns:
            Dict with title, summary, content, sections, entities, raw_html
        """
        if not self.validate_wikipedia_url(url):
            raise ValueError("Invalid Wikipedia URL format")
        
        try:
            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()
        except requests.RequestException as e:
            raise Exception(f"Failed to fetch Wikipedia article: {str(e)}")
        
        soup = BeautifulSoup(response.content, 'lxml')
        
        # Extract title
        title = self._extract_title(soup)
        
        # Extract summary (first paragraph)
        summary = self._extract_summary(soup)
        
        # Extract main content
        content = self._extract_content(soup)
        
        # Extract sections
        sections = self._extract_sections(soup)
        
        # Extract key entities (people, organizations, locations)
        key_entities = self._extract_entities(soup)
        
        # Store raw HTML (bonus feature)
        raw_html = str(soup)
        
        return {
            "title": title,
            "summary": summary,
            "content": content,
            "sections": sections,
            "key_entities": key_entities,
            "raw_html": raw_html
        }
    
    def _extract_title(self, soup: BeautifulSoup) -> str:
        """Extract article title"""
        title_tag = soup.find('h1', class_='firstHeading')
        if title_tag:
            return title_tag.get_text().strip()
        
        # Fallback to page title
        title_tag = soup.find('title')
        if title_tag:
            return title_tag.get_text().replace(' - Wikipedia', '').strip()
        
        return "Unknown Title"
    
    def _extract_summary(self, soup: BeautifulSoup) -> str:
        """Extract article summary (first paragraph)"""
        content_div = soup.find('div', class_='mw-parser-output')
        if not content_div:
            return ""
        
        # Find first paragraph with substantial content
        for p in content_div.find_all('p', recursive=False):
            text = p.get_text().strip()
            if len(text) > 100:  # Ensure it's a substantial paragraph
                return text
        
        return ""
    
    def _extract_content(self, soup: BeautifulSoup) -> str:
        """Extract main article content"""
        content_div = soup.find('div', class_='mw-parser-output')
        if not content_div:
            return ""
        
        # Remove unwanted elements
        for element in content_div.find_all(['script', 'style', 'table', 'sup']):
            element.decompose()
        
        # Extract text from paragraphs and lists
        text_parts = []
        for element in content_div.find_all(['p', 'li', 'h2', 'h3']):
            text = element.get_text().strip()
            if text:
                text_parts.append(text)
        
        return '\n\n'.join(text_parts)
    
    def _extract_sections(self, soup: BeautifulSoup) -> List[str]:
        """Extract section headings"""
        sections = []
        content_div = soup.find('div', class_='mw-parser-output')
        if not content_div:
            return sections
        
        for heading in content_div.find_all(['h2', 'h3']):
            # Get headline span text
            headline = heading.find('span', class_='mw-headline')
            if headline:
                section_text = headline.get_text().strip()
                # Filter out common Wikipedia sections
                if section_text not in ['References', 'External links', 'See also', 'Notes', 'Bibliography']:
                    sections.append(section_text)
        
        return sections
    
    def _extract_entities(self, soup: BeautifulSoup) -> Dict[str, List[str]]:
        """
        Extract key entities: people, organizations, locations
        This is a simple extraction based on Wikipedia's internal links
        """
        content_div = soup.find('div', class_='mw-parser-output')
        if not content_div:
            return {"people": [], "organizations": [], "locations": []}
        
        entities = {
            "people": [],
            "organizations": [],
            "locations": []
        }
        
        # Extract linked entities (Wikipedia links often indicate important entities)
        links = content_div.find_all('a', href=True)
        
        for link in links[:50]:  # Limit to first 50 links to avoid noise
            href = link.get('href', '')
            if '/wiki/' in href and ':' not in href:  # Internal wiki links, not special pages
                entity_name = link.get_text().strip()
                if entity_name and len(entity_name) > 2:
                    # Simple heuristic: categorize based on common patterns
                    # This is basic - in production, you'd use NER
                    if any(word in entity_name for word in ['University', 'Institute', 'Company', 'Corporation', 'Organization']):
                        if entity_name not in entities["organizations"]:
                            entities["organizations"].append(entity_name)
                    elif any(word in entity_name for word in ['Kingdom', 'States', 'Country', 'City', 'Park', 'Building']):
                        if entity_name not in entities["locations"]:
                            entities["locations"].append(entity_name)
                    else:
                        # Assume person if proper noun (capitalized words)
                        words = entity_name.split()
                        if len(words) <= 4 and all(w[0].isupper() for w in words if w):
                            if entity_name not in entities["people"]:
                                entities["people"].append(entity_name)
        
        # Limit each category to top 10
        return {
            "people": entities["people"][:10],
            "organizations": entities["organizations"][:10],
            "locations": entities["locations"][:10]
        }
