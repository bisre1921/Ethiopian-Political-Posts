# Python Scraper - Data Collection & Classification

Automated collection and classification of Ethiopian political posts.

## Features

✅ **Facebook Graph API** - Official authorized Facebook Page post collection
✅ **RSS Feed Scraping** - Collects from Ethiopian news sources
✅ **Bilingual Classification** - Amharic & English keyword matching  
✅ **Duplicate Prevention** - Unique constraint enforcement
✅ **Fallback Data** - Sample data if RSS fails
✅ **Automatic Mode Selection** - Smart source switching

## Data Sources

### Primary: Facebook Graph API (Official)
- Uses Meta's official Graph API endpoint for Page posts
- Requires a valid access token and Page IDs
- Does not scrape facebook.com HTML
- Filters for Ethiopian political/election-related content before storage

### Optional: Twitter API
- Uses Twitter/X API v2 when a bearer token is configured
- Kept as an additional free data source option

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
python scraper.py --source facebook-api
python scraper.py --source rss
```

Uses the selected source and stores classified records in MySQL.

### Facebook Graph API Mode
```bash
python scraper.py --source facebook-api
```

Required `.env` values:

```env
FACEBOOK_API_VERSION=v20.0
FACEBOOK_ACCESS_TOKEN=your_facebook_access_token_here
FACEBOOK_PAGE_IDS=page_id_1,page_id_2
FACEBOOK_POST_LIMIT=25
```

Optional per-page token mapping:

```env
FACEBOOK_PAGE_TOKENS_JSON={"page_id_1":"page_token_1","page_id_2":"page_token_2"}
```

Use per-page tokens when different Facebook Pages are authorized by different owners/admins.
If one token can read all configured Pages, `FACEBOOK_ACCESS_TOKEN` plus `FACEBOOK_PAGE_IDS` is enough.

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

FACEBOOK_API_VERSION=v20.0
FACEBOOK_ACCESS_TOKEN=your_facebook_access_token_here
FACEBOOK_PAGE_IDS=page_id_1,page_id_2
FACEBOOK_POST_LIMIT=25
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

Facebook's Terms of Service prohibit automated website scraping. This project therefore supports the official Facebook Graph API for authorized Page access. RSS feeds remain available as an optional non-Facebook source because they:
- ✅ Are 100% legal
- ✅ Are designed for automated access
- ✅ Provide the same political/election content
- ✅ Don't get blocked or banned
- ✅ Are reliable and maintained

For Facebook posts, use `--source facebook-api` with valid Meta credentials. Do not use browser automation or HTML scraping against facebook.com.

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
- `facebook_graph_api.py` - Official Facebook Graph API collection
- `rss_scraper.py` - RSS feed collection
- `classifier.py` - Keyword-based classification
- `database.py` - MySQL operations
- `config.py` - Configuration management
- `requirements.txt` - Python dependencies

## Legal & Ethical

This implementation:
- ✅ Uses only free, legal data sources
- ✅ Uses official Facebook Graph API for Facebook Page posts
- ✅ Respects robots.txt and rate limits
- ✅ Does not violate any Terms of Service
- ✅ Provides fallback for reliability
- ✅ Is transparent about limitations

Perfect for academic/exam projects where real Facebook API approval isn't feasible.
