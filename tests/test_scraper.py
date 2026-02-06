import sys
import os
import pytest
from unittest.mock import MagicMock, patch

# Add src to python path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from scrapers.web_scraper import WebScraper

def test_extract_text():
    scraper = WebScraper()
    html = "<html><body><h1>Title</h1><p>  Some text with   spaces. </p></body></html>"
    text = scraper.extract_text(html)
    assert "Title" in text
    assert "Some text with spaces." in text

@patch('requests.get')
def test_scrape_competitor_site_success(mock_get):
    # Mock response
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.text = "<html><body>Some content</body></html>"
    mock_get.return_value = mock_response

    scraper = WebScraper()
    result = scraper.scrape_competitor_site("http://example.com")
    
    assert result['status'] == 'success'
    assert "Some content" in result['raw_text']
    assert result['url'] == "http://example.com"

@patch('requests.get')
def test_scrape_competitor_site_failure(mock_get):
    # Mock exception
    mock_get.side_effect = Exception("Connection error")

    scraper = WebScraper()
    result = scraper.scrape_competitor_site("http://example.com")
    
    assert result['status'] == 'failed'
