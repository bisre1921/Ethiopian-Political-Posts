# Python Scraper - Data Collection & Classification

Automated collection and classification of Ethiopian political posts.

## Features

✅ **Facebook Graph API** - Official authorized Facebook Page post collection
✅ **Facebook File Import** - JSON/CSV import for controlled Facebook post datasets
✅ **RSS Feed Scraping** - Collects from Ethiopian news sources
✅ **Bilingual Classification** - Amharic & English keyword matching  
✅ **Duplicate Prevention** - Unique constraint enforcement
✅ **Fallback Data** - Sample data for demos/tests when live sources are unavailable
✅ **Multiple Source Modes** - Facebook Graph API, Facebook file, Twitter, RSS, sample

## Data Sources

### Primary: Facebook Graph API (Official)
- Uses Meta's official Graph API endpoint for Page posts
- Requires a valid access token and Page IDs
- Does not scrape facebook.com HTML
- Filters for Ethiopian political/election-related content before storage

### Controlled: Facebook File Import
- Imports authorized Facebook post datasets from JSON or CSV
- Works without Meta tokens
- Validates required fields and Facebook URLs
- Useful for demos, exams, and manually/exported data

### Optional: Twitter API
- Uses Twitter/X API v2 when a bearer token is configured
- Kept as an additional free data source option

### Optional: RSS Feeds (Free & Legal)
- Addis Standard
- Borkena Ethiopian News
- Ethiopian Monitor
- Ethiopian Insight

### Fallback: Sample Data
Curated sample posts are available for deterministic local demos and tests when live credentials or import files are unavailable.

## Usage

### Recommended Source Flow

Use the sources in this order:

1. `facebook-api` for live authorized Facebook Page posts
2. `facebook-file` for authorized Facebook JSON/CSV datasets without Meta credentials
3. `twitter` as an optional supporting social source
4. `rss` as an optional legal public news source
5. `sample` as the deterministic fallback for local demos/tests

No mode performs automated browser or HTML scraping against facebook.com.

### Run a Source
```bash
python scraper.py --source facebook-api
python scraper.py --source facebook-file --input data/sample_facebook_posts.json
python scraper.py --source twitter
python scraper.py --source rss
python scraper.py --source sample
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

### Facebook File Import Mode
```bash
python scraper.py --source facebook-file --input data/sample_facebook_posts.json
python scraper.py --source facebook-file --input data/sample_facebook_posts.csv
```

User flow:
1. Copy `data/facebook_posts_template.csv`
2. Fill it with Facebook post records collected through an authorized/manual/export process
3. Save the file as `data/facebook_posts.csv`
4. Run `python scraper.py --source facebook-file --input data/facebook_posts.csv`
5. The script validates required fields and Facebook URLs
6. The classifier labels each post as `information` or `incident`
7. MySQL stores new posts and skips duplicate `source_url` values
8. Laravel exposes the imported posts through `/api/posts`
9. Open the React dashboard to view and filter imported posts

Required fields:

| Field | Required | Description |
| --- | --- | --- |
| `source_url` | Yes | Original Facebook post URL |
| `content` | Yes | Post text in Amharic and/or English |
| `page_name` | Yes | Facebook Page name |
| `post_date` | Yes | ISO 8601, `YYYY-MM-DD`, or `YYYY-MM-DD HH:MM:SS` |
| `media_url` | No | Optional image/video URL |

CSV columns:

```csv
source_url,content,media_url,page_name,post_date
https://www.facebook.com/example-page/posts/123,"Post text...",https://example.com/media.jpg,Example Page,2026-06-15T10:30:00Z
```

### Sample Data Mode
```bash
python scraper.py --source sample
```

Uses only fallback data (useful for testing).

## How It Works

```
1. Select source: facebook-api, facebook-file, twitter, rss, or sample
2. Fetch/load posts from the selected source
3. Normalize fields to source_url, content, media_url, page_name, post_date
4. Filter for Ethiopian political/election content when the source supports filtering
5. Classify as "information" or "incident"
6. Check for duplicates by source_url
7. Store in MySQL database
8. Report import statistics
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

## Why Graph API/File Import Instead of Direct Facebook Scraping?

Facebook's Terms of Service prohibit automated website scraping. This project therefore supports:

- **Facebook Graph API** for live authorized Page access
- **Facebook File Import** for controlled authorized JSON/CSV datasets
- **Twitter/RSS** as optional supporting sources
- **Sample data** as a deterministic fallback

RSS feeds remain available as an optional non-Facebook source because they:
- ✅ Are 100% legal
- ✅ Are designed for automated access
- ✅ Provide the same political/election content
- ✅ Don't get blocked or banned
- ✅ Are reliable and maintained

For Facebook posts, use `--source facebook-api` with valid Meta credentials or `--source facebook-file` with authorized Facebook JSON/CSV data. Do not use browser automation or HTML scraping against facebook.com.

## Scheduling (Optional)

Run automatically every day:

```bash
# crontab -e
0 2 * * * cd /path/to/python-scraper && ./venv/bin/python scraper.py
```

## Testing

Test Facebook Graph API configuration:
```bash
python facebook_graph_api.py
```

Validate Facebook file imports:
```bash
python facebook_file_importer.py data/sample_facebook_posts.json
python facebook_file_importer.py data/sample_facebook_posts.csv
```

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

**Facebook Graph API says token or Page IDs are missing:**
- Expected until Meta credentials are configured
- Add `FACEBOOK_ACCESS_TOKEN` and `FACEBOOK_PAGE_IDS` to `.env`
- Use `python scraper.py --source facebook-file --input data/sample_facebook_posts.json` for a credential-free local demo

**Facebook file import fails:**
- Confirm the file is `.json` or `.csv`
- Confirm required fields exist: `source_url`, `content`, `page_name`, `post_date`
- Confirm `source_url` is a `facebook.com` URL
- Confirm `post_date` is ISO 8601, `YYYY-MM-DD`, or `YYYY-MM-DD HH:MM:SS`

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
Facebook Graph API ┐
Facebook JSON/CSV  ├─→ PostClassifier → MySQL → Laravel API → React UI
Twitter API        │
RSS Feeds          │
Sample Data        ┘
```

## Files

- `scraper.py` - Main orchestrator
- `facebook_graph_api.py` - Official Facebook Graph API collection
- `facebook_file_importer.py` - Controlled JSON/CSV Facebook import
- `rss_scraper.py` - RSS feed collection
- `classifier.py` - Keyword-based classification
- `database.py` - MySQL operations
- `config.py` - Configuration management
- `requirements.txt` - Python dependencies

## Legal & Ethical

This implementation:
- ✅ Uses only free, legal data sources
- ✅ Uses official Facebook Graph API for Facebook Page posts
- ✅ Supports controlled Facebook JSON/CSV import without API credentials
- ✅ Respects robots.txt and rate limits
- ✅ Does not violate any Terms of Service
- ✅ Provides fallback for reliability
- ✅ Is transparent about limitations

Perfect for academic/exam projects where real Facebook API approval isn't feasible.
