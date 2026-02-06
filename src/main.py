import os
import sys
from dotenv import load_dotenv

# Add src to python path to accept imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.scrapers.web_scraper import WebScraper
from src.analysis.ai_analyzer import AIAnalyzer
from src.processing.data_processor import DataProcessor

def main():
    load_dotenv()
    
    # 1. Configuration
    competitors = [
        {"name": "CompetitorA", "url": "https://example.com"},
        # Add more competitors here
    ]
    
    scraper = WebScraper()
    try:
        analyzer = AIAnalyzer()
    except ValueError as e:
        print(f"Error: {e}")
        return

    processor = DataProcessor()
    
    results = []
    
    # 2. Execution Loop
    for comp in competitors:
        print(f"Processing {comp['name']}...")
        
        # Scrape
        scrape_result = scraper.scrape_competitor_site(comp['url'])
        
        if scrape_result['status'] == 'success':
            # Analyze
            print(f"Analyzing content for {comp['name']}...")
            insights = analyzer.analyze_competitor_content(scrape_result['raw_text'], comp['name'])
            
            # Record result
            results.append({
                "competitor": comp['name'],
                "url": comp['url'],
                "insights": insights,
                "raw_text_length": len(scrape_result['raw_text'])
            })
        else:
            print(f"Failed to scrape {comp['name']}")

    # 3. Save Data
    if results:
        processor.save_to_csv(results)
        print("Batch processing complete.")
    else:
        print("No data collected.")

if __name__ == "__main__":
    main()
