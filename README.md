# MarketIntel - Competitive Analysis Automation

**MarketIntel** is an automated competitor monitoring system designed to track pricing, product updates, and market positioning across logistics companies using AI-powered content analysis.

## Features
- **Automated Scraping**: Integration with n8n and Python scripts to scrape competitor websites, social media, and press releases.
- **AI Analysis**: Utilizes the Claude API to generate strategic competitive intelligence reports from collected data.
- **Data Visualization**: Prepares data for Tableau dashboards to visualize market trends, competitive gaps, and growth opportunities.
- **Efficiency**: Designed to drastically reduce manual market research time.

## Tech Stack
- **Python**: Core logic and data processing.
- **Claude API**: AI-powered content analysis and report generation.
- **Web Scraping**: Custom Python scrapers & n8n workflow integration.
- **Tableau**: Data visualization (data export format support).
- **n8n**: Workflow automation integration.

## Directory Structure
- `src/`: Main source code.
  - `scrapers/`: Modules for scraping competitor data.
  - `analysis/`: Claude API integration for generating insights.
  - `processing/`: Data cleaning and formatting for Tableau.
- `data/`: Storage for raw and processed data (CSV, JSON).
- `workflows/`: n8n workflow templates (JSON).
- `notebooks/`: Jupyter notebooks for exploratory analysis.
- `tests/`: Unit tests for the application.

## Setup
1. Clone the repository.
2. Install dependencies: `pip install -r requirements.txt`
3. Set up environment variables (Claude API Key, etc.).
4. Run the main processing script.

## Tableau Integration
1. Open Tableau Desktop.
2. Connect to Data > Text File.
3. Select `data/competitor_data.csv` (or `sample_competitor_data.csv` for testing).
4. Verify the schema (Competitor, URL, Insights, Timestamp).
5. Create your visualizations.

