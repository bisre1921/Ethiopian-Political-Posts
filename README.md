# Ethiopian Political Posts System

Full-stack application for collecting, classifying, and displaying Ethiopian political and election-related posts.

## System Architecture

```
Python Ingestion (5 modes) → MySQL Database → Laravel API → React Frontend
```

## Features

- ✅ **5-Mode Data Collection** - Facebook Graph API + Facebook File Import + Twitter API + RSS Feeds + Sample Fallback
- ✅ **Bilingual Classification** - Amharic & English keyword matching  
- ✅ **Laravel REST API** - Swagger documented, full CRUD with filters
- ✅ **Professional Frontend** - DiplomatIQ design with bookmarks
- ✅ **Duplicate Prevention** - Database constraints + application logic
- ✅ **Free & Legal** - No paid services, respects Terms of Service

## Quick Start

### 1. Database Setup
```bash
# Option A: Laravel migrations
cd laravel-api
php artisan migrate

# Option B: SQL dump with sample data
mysql -u root -pbisrat1234 ethiopian_posts < database/ethiopian_posts.sql
```

### 2. Laravel API Setup

**Quick Start:**
```bash
cd laravel-api
./dev
```

**Or with composer:**
```bash
cd laravel-api
composer run dev
```

**Or traditional way:**
```bash
cd laravel-api
php artisan serve --host=localhost --port=8000
```

API will be available at: **http://localhost:8000**  
Swagger documentation: **http://localhost:8000/api/documentation**

### 3. Python Scraper Setup

```bash
cd python-scraper

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env if needed (default settings work)

# Run scraper - Choose mode:
python scraper.py --source facebook-api   # Mode 1: Facebook Graph API (requires Meta token + Page IDs)
python scraper.py --source facebook-file --input data/sample_facebook_posts.json  # Mode 2: Facebook JSON/CSV import
python scraper.py --source twitter        # Mode 3: Twitter API (requires token)
python scraper.py --source rss            # Mode 4: RSS Feeds
python scraper.py --source sample         # Mode 5: Sample data (testing)
```

### 4. React Frontend Setup

```bash
cd react-frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

Frontend will be available at: **http://localhost:5173**

## Data Collection Modes

### Recommended Collection Flow

Use the sources in this order for the strongest legal Facebook-first workflow:

1. **Facebook Graph API** - best for live authorized Facebook Page collection
2. **Facebook File Import** - best when Meta API credentials are unavailable but authorized Facebook data is available as JSON/CSV
3. **Twitter API** - optional supporting political/election signal source
4. **RSS Feeds** - optional supporting legal public news source
5. **Sample Data** - deterministic fallback for demos/tests

No mode uses browser automation or HTML scraping against facebook.com.

### Mode 1: Facebook Graph API
- **Technology**: Meta Facebook Graph API
- **Collection**: Authorized Facebook Page posts only
- **Setup**: Configure `FACEBOOK_ACCESS_TOKEN` and `FACEBOOK_PAGE_IDS`
- **Legal**: Uses official API; does not scrape facebook.com HTML
- **Fields**: message/story, permalink URL, date, page name, media attachments
- **Filtering**: Keeps only Ethiopian political/election-related content
- **Command**: `python scraper.py --source facebook-api`
- **Fallback**: If credentials are unavailable, use Mode 2 (`facebook-file`)

### Mode 2: Facebook File Import
- **Technology**: Local JSON/CSV import
- **Collection**: Controlled import of authorized Facebook post datasets
- **Setup**: Fill `python-scraper/data/facebook_posts_template.csv`
- **Command**: `python scraper.py --source facebook-file --input data/facebook_posts.csv`
- **Legal**: No automated scraping; works with manually/exported permitted Facebook data
- **Validation**: Requires Facebook `source_url`, content, page name, and post date
- **Fallback**: If no Facebook file is available, use Mode 5 (`sample`) for local demo

### Mode 3: Twitter API
- **Technology**: Twitter API v2 (free tier)
- **Searches**: 8 Ethiopian political queries
  - `(Ethiopia OR Ethiopian) (election OR vote OR voting OR ballot)`
  - `(Ethiopia OR Ethiopian) (politics OR political OR government)`
  - `(Ethiopia OR Ethiopian) (party OR candidate OR campaign)`
  - `የኢትዮጵያ ምርጫ`
  - `የኢትዮጵያ ፖለቲካ`
  - `#EthiopiaElection`
  - `#EthiopiaPolitics`
  - `#AddisAbaba politics`
- **Setup**: Get Bearer Token from https://developer.twitter.com/en/portal/dashboard
- **Configuration**: Add to `.env`: `TWITTER_BEARER_TOKEN=your_token_here`
- **Fallback**: Automatically uses sample data if API fails

### Mode 4: RSS Feeds
- **Sources**: 4 Ethiopian news websites
  - Addis Standard (https://addisstandard.com/feed/)
  - Borkena Ethiopian News (https://borkena.com/feed/)
  - Ethiopian Monitor (https://ethiopianmonitor.com/feed/)
  - Ethiopian Insight (https://www.ethiopia-insight.com/feed/)
- **Filter**: Political/election keywords
- **Legal**: 100% legal and free
- **Fallback**: Automatically uses sample data if blocked

### Mode 5: Sample Data
- **Content**: 10 hardcoded bilingual posts
- **Always Works**: No external dependencies
- **Usage**: Testing, demos, or when other modes fail
- **Fallback**: Used when live API credentials, import files, or public feeds are unavailable

## Facebook File Import User Flow

1. Open `python-scraper/data/facebook_posts_template.csv`
2. Copy it to `python-scraper/data/facebook_posts.csv`
3. Fill each row with authorized Facebook post data:
   - `source_url`: original Facebook post URL
   - `content`: Amharic and/or English post text
   - `media_url`: optional media URL
   - `page_name`: Facebook Page name
   - `post_date`: ISO 8601 or `YYYY-MM-DD HH:MM:SS`
4. Run `cd python-scraper`
5. Run `python scraper.py --source facebook-file --input data/facebook_posts.csv`
6. The script validates, classifies, stores in MySQL, and skips duplicates
7. Laravel API exposes the records
8. React dashboard displays and filters the imported posts

## 📡 API Endpoints

### Base URL
```
http://localhost:8000/api
```

### API Documentation
- **Swagger UI**: http://localhost:8000/api/documentation
- **Interactive**: Test endpoints directly from browser
- **Regenerate docs**: `cd laravel-api && composer run docs`

### Endpoints

#### GET /posts
Get all posts or filter by classification

**Query Parameters:**
- `classification` (optional): `information` or `incident`

**Example:**
```bash
curl http://localhost:8000/api/posts
curl http://localhost:8000/api/posts?classification=information
curl http://localhost:8000/api/posts?classification=incident
```

**Response:**
```json
{
  "success": true,
  "count": 15,
  "filter": "information",
  "data": [
    {
      "id": 1,
      "content": "Post content...",
      "classification": "information",
      "page_name": "Ethiopian News",
      "post_date": "2024-01-15 10:30:00",
      "source_url": "https://twitter.com/...",
      "media_url": "https://example.com/image.jpg",
      "created_at": "2024-01-20T08:00:00.000000Z"
    }
  ]
}
```

#### GET /posts/{id}
Get a single post by ID

**Example:**
```bash
curl http://localhost:8000/api/posts/1
```

#### GET /posts/stats
Get statistics about posts

**Response:**
```json
{
  "success": true,
  "data": {
    "total": 15,
    "information": 10,
    "incident": 5,
    "latest_post": "2024-03-15T14:25:00.000000Z",
    "oldest_post": "2024-01-10T08:15:00.000000Z"
  }
}
```

#### GET /health
Health check endpoint

## 📊 Database Schema

```sql
CREATE TABLE posts (
    id INT PRIMARY KEY AUTO_INCREMENT,
    source_url VARCHAR(500) UNIQUE NOT NULL,
    content TEXT CHARACTER SET utf8mb4 NOT NULL,
    media_url VARCHAR(500),
    page_name VARCHAR(255) NOT NULL,
    post_date DATETIME NOT NULL,
    classification ENUM('information', 'incident') NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
```

**Key Features:**
- UTF-8 MB4 charset for full Amharic support
- UNIQUE constraint on source_url prevents duplicates
- ENUM for classification ensures data integrity
- Timestamps for audit trail

## 🔍 Classification System

**Bilingual keyword matching:**

### Information Keywords

**English:**
- election board, voter registration, campaign, announcement
- election date, polling station, ballot, voter education
- election schedule, candidate registration, political party registration
- election guidelines, voting process, election observer
- electoral commission, election update, campaign trail

**Amharic:**
- የምርጫ ቦርድ (election board), መራጮች ምዝገባ (voter registration)
- ዘመቻ (campaign), መረጃ (information), ማስታወቂያ (announcement)
- የምርጫ ቀን (election date), የምርጫ ጣቢያ (polling station)
- የፖለቲካ ፓርቲ (political party), የእጩ ምዝገባ (candidate registration)
- የምርጫ መመሪያ (election guidelines), የምርጫ ኮሚሽን (electoral commission)
- የመራጮች ትምህርት (voter education)

### Incident Keywords

**English:**
- conflict, dispute, violence, clash, protest, riot
- incident, attack, arrested, detention, confrontation
- irregularity, fraud, manipulation, intimidation
- suppression, concern, violation, complaint, allegations

**Amharic:**
- ግጭት (conflict), አለመግባባት (dispute), ብጥብጥ (violence)
- ተቃውሞ (protest), ግርግር (riot), ክስተት (incident)
- ጥቃት (attack), መያዝ (arrest), ችግር (problem)
- ስጋት (concern), ማጭበርበር (fraud), ጫና (pressure)
- አድልዎ (discrimination), መደበቅ (suppression)

**Algorithm**: Count keyword matches for each category → Higher score wins → Default to "information" if no clear winner

See `python-scraper/classifier.py` for full implementation.

## 🎨 Frontend Features

### DiplomatIQ Intelligence Dashboard
- **Sidebar Navigation** - Professional branding with logo
- **Top Search Bar** - User profile and search functionality
- **Real-time Metrics** - Cards showing Total, Information, Incidents counts
- **Classification Filter** - Buttons: All, Information, Incident
- **Post Cards** - Professional cards with bilingual content
- **Detailed Modals** - Full post view with all information
- **Bookmark System** - Save/unsave functionality with localStorage
- **Empty States** - Helpful messages when no data
- **Loading Indicators** - Professional loading states

### Design System
- **Fonts**: 
  - Hanken Grotesk (display headings)
  - Inter (body text)
  - JetBrains Mono (labels and metadata)
- **Colors**: 
  - Authority Black (#1a1c1e)
  - Teal Accent (#006a61)
  - Rose Alert (#ba1a1a)
- **Icons**: Material Symbols (Outlined + Filled variants)
- **Layout**: Fixed sidebar, responsive grid, mobile-friendly

## 📁 Project Structure

```
├── database/
│   └── ethiopian_posts.sql          # MySQL schema + 15 sample posts
│
├── laravel-api/                      # Laravel 13 REST API
│   ├── app/
│   │   ├── Http/
│   │   │   ├── Controllers/
│   │   │   │   ├── PostController.php       # CRUD + Swagger
│   │   │   │   ├── ApiDocumentation.php     # Swagger schema
│   │   │   │   └── Controller.php
│   │   │   └── Middleware/
│   │   │       └── Cors.php
│   │   └── Models/
│   │       └── Post.php
│   ├── routes/
│   │   └── api.php
│   ├── config/
│   │   └── l5-swagger.php           # Swagger configuration
│   ├── storage/
│   │   └── api-docs/
│   │       └── api-docs.json        # Generated Swagger JSON
│   ├── dev                           # Quick start script
│   ├── .env
│   ├── composer.json                 # includes "dev" and "docs" commands
│   └── artisan
│
├── python-scraper/                   # Data Collection (5 modes)
│   ├── scraper.py                   # Main orchestrator with --source arg
│   ├── facebook_graph_api.py         # Facebook Graph API implementation
│   ├── facebook_file_importer.py     # Facebook JSON/CSV import implementation
│   ├── data/
│   │   ├── facebook_posts_template.csv
│   │   ├── sample_facebook_posts.csv
│   │   └── sample_facebook_posts.json
│   ├── twitter_scraper.py           # Twitter API v2 implementation
│   ├── rss_scraper.py               # RSS feed parser (4 sources)
│   ├── classifier.py                # Bilingual keyword classifier
│   ├── database.py                  # MySQL operations with duplicate check
│   ├── config.py                    # Configuration management
│   ├── requirements.txt             # Python dependencies
│   ├── .env                         # Configuration (DB + Facebook/Twitter tokens)
│   └── README.md                    # Scraper documentation
│
├── react-frontend/                   # React 18 SPA
│   ├── src/
│   │   ├── components/
│   │   │   ├── Sidebar.jsx          # Navigation sidebar
│   │   │   ├── TopBar.jsx           # Search and user profile
│   │   │   ├── MetricCards.jsx      # Statistics cards
│   │   │   ├── FilterBar.jsx        # Classification filter
│   │   │   ├── PostCard.jsx         # Post display card
│   │   │   ├── PostModal.jsx        # Detailed post modal
│   │   │   ├── PostList.jsx         # Post grid layout
│   │   │   └── SavedPosts.jsx       # Bookmarked posts view
│   │   ├── services/
│   │   │   └── api.js               # Axios API client
│   │   ├── App.jsx                  # Main application
│   │   ├── App.css                  # Custom styles
│   │   ├── index.css                # Tailwind imports
│   │   └── main.jsx                 # React entry point
│   ├── public/
│   ├── package.json
│   ├── tailwind.config.js
│   ├── postcss.config.js
│   └── vite.config.js
│
├── README.md                         # This file (complete documentation)
└── PRESENTATION.md                   # Short PPT-style presentation
```

## 🧪 Testing

### Test Database Connection
```bash
mysql -u ethio_user -pethio_pass_2024 ethiopian_posts -e "SELECT COUNT(*) FROM posts;"
```

### Test Laravel API
```bash
# Health check
curl http://localhost:8000/api/health

# Get all posts
curl http://localhost:8000/api/posts | jq '.success, .count'

# Filter by classification
curl "http://localhost:8000/api/posts?classification=information" | jq '.count'
curl "http://localhost:8000/api/posts?classification=incident" | jq '.count'

# Get single post
curl http://localhost:8000/api/posts/1 | jq '.data.page_name'

# Get statistics
curl http://localhost:8000/api/posts/stats | jq '.data'

# Test Swagger UI
open http://localhost:8000/api/documentation
```

### Test Python Scraper
```bash
cd python-scraper
source venv/bin/activate

# Test each mode
python scraper.py --source sample     # Should always work
python scraper.py --source rss        # May need internet
python scraper.py --source twitter    # Needs TWITTER_BEARER_TOKEN

# Test individual components
python classifier.py                  # Test classification
python facebook_graph_api.py         # Test Graph API configuration
python facebook_file_importer.py data/sample_facebook_posts.json  # Validate JSON import
python facebook_file_importer.py data/sample_facebook_posts.csv   # Validate CSV import
python rss_scraper.py                # Test RSS scraping
python twitter_scraper.py            # Test Twitter API
```

### Test React Frontend
1. Open http://localhost:5173
2. Verify posts are displayed
3. Test filter buttons: All → Information → Incident → All
4. Click a post card to open detailed modal
5. Test bookmark functionality (star icon)
6. Navigate to "SAVED" in sidebar (should show bookmarked posts)
7. Refresh page - bookmarks should persist (localStorage)
8. Test search functionality in top bar
9. Verify Amharic characters display correctly

## ⚙️ Configuration

### Database Credentials
- **Host**: 127.0.0.1
- **Port**: 3306
- **Database**: ethiopian_posts
- **Username**: ethio_user
- **Password**: ethio_pass_2024
- **Root Password**: bisrat1234
- **Charset**: utf8mb4 (Amharic support)

### Laravel API (.env)
```env
APP_URL=http://localhost:8000
DB_CONNECTION=mysql
DB_HOST=127.0.0.1
DB_PORT=3306
DB_DATABASE=ethiopian_posts
DB_USERNAME=ethio_user
DB_PASSWORD=ethio_pass_2024
```

### Python Scraper (.env)
```env
DB_HOST=localhost
DB_PORT=3306
DB_NAME=ethiopian_posts
DB_USER=ethio_user
DB_PASSWORD=ethio_pass_2024

# Optional: Twitter API
TWITTER_BEARER_TOKEN=your_token_here

# Optional: Facebook Graph API
FACEBOOK_API_VERSION=v20.0
FACEBOOK_ACCESS_TOKEN=your_facebook_access_token_here
FACEBOOK_PAGE_IDS=page_id_1,page_id_2
FACEBOOK_POST_LIMIT=25
```

### React Frontend (vite.config.js)
```javascript
server: {
  port: 5173,
  host: 'localhost'
}
```

### API Configuration
- **Laravel Port**: 8000
- **Frontend Port**: 5173
- **CORS**: Enabled for all origins (development mode)

## 🔒 Security Notes

- CORS configured for development (allows all origins)
- Database user has limited privileges (only ethiopian_posts database)
- No sensitive data in sample posts
- All credentials are for local development only
- Twitter Bearer Token should be kept private
- Facebook access tokens should be kept private
- Production deployment requires:
  - Specific CORS origins
  - HTTPS/SSL certificates
  - Environment-specific credentials
  - API rate limiting

## 📝 Data Notes

### Sample Data
- **Initial**: SQL dump includes 5 sample posts
- **Scraper**: Sample and Facebook file modes can add additional demo records
- **Current Total**: Depends on which import commands have been run locally
- **Content**: Mix of English and Amharic
- **Source**: Sample/demo data (not real scraping; safe for local verification)

### Why Sample Data?
This system uses sample data to comply with:
- ✅ Facebook's Terms of Service (no automated scraping)
- ✅ Data privacy regulations (GDPR, local laws)
- ✅ Ethical scraping guidelines
- ✅ No paid scraping services required

### Real Data Collection
For production with real data:
- **Facebook Graph API**: Official Page post collection when you have a valid Meta token and Page IDs
- **Facebook File Import**: Controlled import of authorized Facebook JSON/CSV datasets
- **Twitter API**: Free tier allows 500k tweets/month
- **RSS Feeds**: 100% legal, designed for automated access
- **Setup required**: Meta Developer app for Facebook Graph API; Twitter Developer account for Twitter mode

## 🐛 Troubleshooting

### Posts Not Loading in Frontend
```bash
# 1. Check Laravel API is running
curl http://localhost:8000/api/health

# 2. Check database connection
mysql -u ethio_user -pethio_pass_2024 ethiopian_posts -e "SELECT COUNT(*) FROM posts;"

# 3. Check browser console for errors
# Open DevTools → Console tab

# 4. Verify API URL in React
# Check react-frontend/src/services/api.js
# Should be: http://localhost:8000/api
```

### Amharic Characters Show as ????
```bash
# Verify database charset
mysql -u root -pbisrat1234 -e "SHOW CREATE DATABASE ethiopian_posts;"
# Should show: CHARACTER SET utf8mb4

# Check table charset
mysql -u root -pbisrat1234 ethiopian_posts -e "SHOW CREATE TABLE posts;"
# Should show: CHARSET=utf8mb4

# If wrong, fix it:
mysql -u root -pbisrat1234 -e "ALTER DATABASE ethiopian_posts CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci;"
mysql -u root -pbisrat1234 ethiopian_posts -e "ALTER TABLE posts CONVERT TO CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
```

### Laravel API Won't Start
```bash
# Check if port 8000 is already in use
lsof -i :8000

# Kill existing process
kill -9 <PID>

# Clear Laravel cache
cd laravel-api
rm -rf bootstrap/cache/*
rm -rf storage/framework/cache/*
php artisan cache:clear
php artisan config:clear
php artisan route:clear

# Check PHP version (need 8.1+)
php -v

# Reinstall dependencies
composer install

# Restart server
php artisan serve --host=localhost --port=8000
# Or use: ./dev
```

### Python Scraper Errors
```bash
# Activate virtual environment
cd python-scraper
source venv/bin/activate  # Windows: venv\Scripts\activate

# Reinstall dependencies
pip install --upgrade -r requirements.txt

# Check database connection
python -c "from database import Database; db = Database(); print('Connected!')"

# Check .env file exists
cat .env

# If Facebook Graph API credentials are unavailable
python scraper.py --source facebook-file --input data/sample_facebook_posts.json

# If Twitter API fails
# 1. Check TWITTER_BEARER_TOKEN is set
# 2. Verify token at: https://developer.twitter.com/en/portal/dashboard
# 3. Use fallback: python scraper.py --source rss or --source sample

# If RSS fails (blocked by sites)
python scraper.py --source sample  # Always works
```

### React Build Errors
```bash
cd react-frontend

# Clear node_modules and reinstall
rm -rf node_modules package-lock.json
npm install

# Clear Vite cache
rm -rf node_modules/.vite

# Update dependencies
npm update

# Try building
npm run build

# If still fails, check Node version
node -v  # Should be 16+ or 18+
```

### Swagger Documentation Not Showing
```bash
cd laravel-api

# Regenerate Swagger docs
composer run docs
# Or: php artisan l5-swagger:generate

# Clear cache
php artisan config:clear
php artisan cache:clear

# Check file was generated
ls -la storage/api-docs/api-docs.json

# Access: http://localhost:8000/api/documentation
```

### CORS Errors in Browser
```bash
# Check Laravel CORS middleware is enabled
# File: laravel-api/bootstrap/app.php
# Should have CORS middleware

# Clear browser cache
# Chrome: Cmd+Shift+Delete (Mac) or Ctrl+Shift+Delete (Windows)

# Test with curl (should work)
curl -H "Origin: http://localhost:5173" \
     -H "Access-Control-Request-Method: GET" \
     -X OPTIONS \
     http://localhost:8000/api/posts -v
```

## 🚀 Production Deployment

### Laravel API
```bash
# 1. Optimize for production
php artisan config:cache
php artisan route:cache
php artisan view:cache
php artisan optimize

# 2. Set environment
cp .env .env.production
# Edit: APP_ENV=production, APP_DEBUG=false

# 3. Use proper web server (Nginx/Apache)
# Don't use: php artisan serve

# 4. Configure CORS for specific domain
# Edit: config/cors.php
'allowed_origins' => ['https://yourdomain.com']

# 5. Enable HTTPS/SSL
# Use Let's Encrypt or commercial certificate

# 6. Database optimization
# Enable query caching
# Set up connection pooling
# Regular backups
```

### React Frontend
```bash
# Build for production
npm run build

# Output in: dist/
# Files: index.html, assets/

# Deploy options:
# 1. Nginx/Apache - Serve dist/ folder
# 2. Vercel - vercel deploy
# 3. Netlify - netlify deploy --prod
# 4. AWS S3 + CloudFront
# 5. GitHub Pages

# Update API URL for production
# Edit: src/services/api.js
const API_URL = 'https://api.yourdomain.com/api';
```

### Database (MySQL)
```bash
# 1. Enable SSL connections
# Edit: my.cnf
[mysqld]
require_secure_transport=ON

# 2. Regular backups
mysqldump -u root -p ethiopian_posts > backup_$(date +%Y%m%d).sql

# 3. Automated backup script (cron)
0 2 * * * mysqldump -u root -p ethiopian_posts > /backups/ethiopian_$(date +\%Y\%m\%d).sql

# 4. Connection pooling (ProxySQL)
# 5. Query optimization
# 6. Monitor slow queries
```

### Python Scraper (Production)
```bash
# 1. Run as scheduled task (cron)
crontab -e
# Add: 0 2 * * * cd /path/to/python-scraper && ./venv/bin/python scraper.py --source rss

# 2. Or use systemd timer
# 3. Or use APScheduler in Python
# 4. Log output for monitoring
# 5. Set up alerts for failures
```

## 📦 Dependencies

### Laravel (PHP)
```json
{
  "require": {
    "php": "^8.3",
    "laravel/framework": "^13.8",
    "darkaonline/l5-swagger": "^11.1"
  }
}
```

**Requirements:**
- PHP 8.3 or higher
- Composer 2.x
- MySQL 8.0 or higher
- Extensions: mysqli, pdo_mysql, mbstring, json

### Python
```txt
requests==2.31.0
beautifulsoup4==4.12.2
PyMySQL==1.1.0
python-dotenv==1.0.0
```

**Requirements:**
- Python 3.8 or higher
- pip
- virtualenv (recommended)

### React
```json
{
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "axios": "^1.4.0"
  },
  "devDependencies": {
    "vite": "^4.4.0",
    "tailwindcss": "^3.3.0",
    "postcss": "^8.4.27",
    "autoprefixer": "^10.4.14"
  }
}
```

**Requirements:**
- Node.js 16+ or 18+
- npm or yarn

## Requirements Met ✅

✅ **Data Collection & Classification (Python)**
- ✅ 5-mode scraper: Facebook Graph API, Facebook File Import, Twitter API, RSS Feeds, Sample Fallback
- ✅ Bilingual keyword-based classification (Amharic + English)
- ✅ Classifies as "information" or "incident"
- ✅ Stores in MySQL with duplicate prevention
- ✅ No paid services (Twitter free tier, RSS, fallback)

✅ **Database Design (MySQL)**
- ✅ Proper schema with UTF-8 MB4 for Amharic
- ✅ UNIQUE constraint prevents duplicate records
- ✅ ENUM for classification data integrity
- ✅ Stores: source_url, content, media, page_name, post_date, classification

✅ **API (Laravel)**
- ✅ RESTful API with Laravel 13
- ✅ GET /posts - retrieve all or filter by classification
- ✅ GET /posts/{id} - single post details
- ✅ GET /posts/stats - statistics endpoint
- ✅ Swagger documentation with interactive UI
- ✅ CORS enabled, JSON responses

✅ **Frontend (React)**
- ✅ Professional DiplomatIQ design
- ✅ Display posts with: content, media, page_name, date, classification
- ✅ Filter by: All, Information, Incident
- ✅ Main listing page with grid layout
- ✅ Modal for detailed post view
- ✅ Bookmark/save functionality
- ✅ Responsive design

✅ **Submission Requirements**
- ✅ README with setup instructions (this file)
- ✅ Python script for data ingestion & classification
- ✅ Laravel backend (API)
- ✅ React frontend
- ✅ Database migration and SQL dump with sample data
- ✅ Git repository ready

**Current status**: Core requirements are implemented, with remaining hardening tracked separately.

## 📄 License

This project is created for educational/assessment purposes.

## 👤 Author

Developed as a full-stack technical assessment demonstrating:
- **Laravel REST API development** with Swagger documentation
- **Python data processing** with multiple data sources
- **React frontend development** with professional design
- **MySQL database design** with UTF-8 support
- **Bilingual support** (Amharic/English) throughout
- **Material Design implementation** with DiplomatIQ theme
- **Full-stack integration** across all technologies

## 🔗 Git Repository

```bash
# Initialize repository (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Complete: Ethiopian Political Posts System

- Python scraper with 5 modes (Facebook Graph API, Facebook File Import, Twitter API, RSS, Sample)
- Bilingual classification (Amharic + English)
- Laravel 13 REST API with Swagger docs
- React 18 frontend with DiplomatIQ design
- MySQL database with UTF-8 support
- Complete documentation and setup guides"

# Add remote repository
git remote add origin <your-repo-url>

# Push to main branch
git branch -M main
git push -u origin main
```

## 📞 Support

For issues or questions:
1. Check this README thoroughly
2. Review component-specific READMEs:
   - `laravel-api/README.md`
   - `python-scraper/README.md`
3. Check Swagger documentation at http://localhost:8000/api/documentation
4. Review troubleshooting section above

---

**System Status**: Functional local assessment build; production hardening still required.

**Current Database**: Count depends on local imports and duplicate skips

**Tech Stack**: Laravel 13 + React 18 + Python 3 + MySQL 8

**Languages Supported**: English + Amharic (አማርኛ)

**Documentation**: Complete with Swagger UI + README + Code Comments

## API Documentation

**Base URL**: http://localhost:8000/api  
**Swagger UI**: http://localhost:8000/api/documentation

### Endpoints
- `GET /posts` - All posts or filter by `?classification=information|incident`
- `GET /posts/{id}` - Single post details
- `GET /posts/stats` - Statistics (total, information, incident counts)
- `GET /health` - API health check

### Regenerate Swagger Docs
```bash
cd laravel-api
composer run docs
```
