# News Scraper App

A Python application to search for news articles using DuckDuckGo and save them to Excel or CSV. Features both a Command Line Interface (CLI) and a Graphical User Interface (GUI).

## Features
- **Search**: Fetch news articles by keywords.
- **Filters**: Filter by Region (e.g., US, Brazil, Germany) and Time (Day, Week, Month).
- **Export**: Save results to `.xlsx` (Excel) or `.csv`.
- **GUI**: User-friendly desktop interface.
- **Privacy**: Uses DuckDuckGo for searches (no API keys required).

## Installation

1.  **Clone or Download** this repository.
2.  **Create a Virtual Environment** (recommended):
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```
3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
    *(On Linux, you may also need `sudo apt install python3-tk` for the GUI)*

## Usage

### Graphical Interface (GUI)
Run the following command to open the window:
```bash
python gui_main.py
```
1. Enter **Keywords**.
2. Select **Region** and **Time**.
3. Click **Search & Save**.

### Command Line (CLI)
Run `main.py` with arguments:
```bash
# Basic search
python main.py "Space Exploration"

# Search with filters (e.g., Artificial Intelligence news from the last week in the US)
python main.py "Artificial Intelligence" --region us-en --time w --output ai_news.xlsx
```

## Requirements
- Python 3.x
- `duckduckgo-search`
- `pandas`
- `openpyxl`
