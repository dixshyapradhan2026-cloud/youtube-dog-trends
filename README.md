# YouTube Dog Trends Pipeline 🐶

ETL pipeline that extracts YouTube dog video data via API, transforms and cleans it, loads into SQLite database, and analyzes trends using Python and pandas.

## What This Project Does
- Connects to YouTube Data API v3
- Searches for popular dog videos (50 results)
- Cleans and transforms data (HTML characters, date formatting)
- Loads data into a SQLite database
- Analyzes trends: top videos, top channels, views per day

## Tools Used
- Python 3.14
- YouTube Data API v3 (Google)
- SQLite / DB Browser
- pandas
- VS Code

## Files
- `youtube_fetch.py` - main ETL script
- `setup_db.py` - creates the database
- `analyze.py` - analysis script
- `.env` - API key (not pushed to GitHub)

## Skills Practiced
- API data extraction
- JSON parsing
- Data cleaning
- ETL pipeline
- SQL + pandas analysis