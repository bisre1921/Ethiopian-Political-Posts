# Python Scraper - Data Collection & Classification

Automated collection and classification of Ethiopian political posts.

## Features

✅ **RSS Feed Scraping** - Collects from Ethiopian news sources
✅ **Bilingual Classification** - Amharic & English keyword matching  
✅ **Duplicate Prevention** - Unique constraint enforcement
✅ **Fallback Data** - Sample data if RSS fails
✅ **Automatic Mode Selection** - Smart source switching

## Data Sources

### Primary: RSS Feeds (Free & Legal)
- Addis Standard
- Borkena Ethiopian News
- Ethiopian Monitor
- Ethiopian Insight

### Fallback: Sample Data
If RSS feeds are unavailable (blocked, down, etc.), the system automatically uses curated sample data to ensure functionality.

## Usage

### Automatic Mode (Recommended)
```bash
python scraper.py
# or
python scraper.py --source rss
```

Tries RSS feeds first, falls back to sample data if needed.

### Sample Data Mode
```bash
python scraper.py --source sample
```

Uses only fallback data (useful for testing).

## How It Works

```
1. Fetch RSS feeds from Ethiopian news sources
2. Filter for political/election keywords
3. Classify as "information" or "incident"
4. Check for duplicates
5. Store in MySQL database
6. Report statistics
```

## Classification Keywords

**Information**: election board, voter registration, campaign, announcement, polling station
**Incident**: conflict, dispute, violence, irregularities, fraud, intimidation

**Amharic**: የምርጫ, ፖለቲካ, መራጮች, ግጭት, ተቃዋሚ

## Requirements

```bash
pip install -r requirements.txt
```

## Configuration

Copy `.env.example` to `.env` and configure:

```env
DB_HOST=localhost
DB_PORT=3306
DB_NAME=ethiopian_posts
DB_USER=ethio_user
DB_PASSWORD=your_password
```

## Output Example

```
============================================================
Ethiopian Political Posts Scraper
============================================================

📡 Data source: RSS feeds from Ethiopian news sources

Scraping 4 RSS feeds...
  Fetching: Addis Standard...
  ✓ Found 5 political posts from Addis Standard
  ...

✓ Total posts collected: 12

Processing 12 posts...
[1/12] Processing: Addis Standard
  → Classified as: information
✓ Post inserted

============================================================
Processing Complete!
============================================================
✓ Successfully added: 10
⊘ Duplicates skipped: 2
✗ Errors: 0

Database Statistics:
Total posts: 25
Information: 18
Incident: 7
============================================================
```

## Why RSS Instead of Direct Facebook Scraping?

Facebook's Terms of Service prohibit automated scraping. RSS feeds from news sites:
- ✅ Are 100% legal
- ✅ Are designed for automated access
- ✅ Provide the same political/election content
- ✅ Don't get blocked or banned
- ✅ Are reliable and maintained

## Scheduling (Optional)

Run automatically every day:

```bash
# crontab -e
0 2 * * * cd /path/to/python-scraper && ./venv/bin/python scraper.py
```

## Testing

Test RSS scraping:
```bash
python rss_scraper.py
```

Test classification:
```bash
python classifier.py
```

Test database:
```bash
python database.py
```

## Troubleshooting

**No posts found from RSS:**
- Normal - some sites block automation
- Fallback data automatically used
- System continues to function

**Database connection error:**
- Check MySQL is running
- Verify credentials in `.env`
- Ensure database exists

**Classification not working:**
- Check content has political keywords
- Review `classifier.py` keyword lists
- Test with sample text

## Architecture

```
RSS Feeds → RSSFeedScraper → PostClassifier → Database → API
   ↓
Sample Data (fallback)
```

## Files

- `scraper.py` - Main orchestrator
- `rss_scraper.py` - RSS feed collection
- `classifier.py` - Keyword-based classification
- `database.py` - MySQL operations
- `config.py` - Configuration management
- `requirements.txt` - Python dependencies

## Legal & Ethical

This implementation:
- ✅ Uses only free, legal data sources
- ✅ Respects robots.txt and rate limits
- ✅ Does not violate any Terms of Service
- ✅ Provides fallback for reliability
- ✅ Is transparent about limitations

Perfect for academic/exam projects where real Facebook API approval isn't feasible.
