# Ethiopian Political Posts System

Full-stack application for collecting, classifying, and displaying Ethiopian political and election-related posts using Laravel API, React frontend, and Python scraper.

## 📋 System Architecture

```
┌──────────────────┐
│  Python Scraper  │ → Classifies posts (Amharic/English)
└────────┬─────────┘
         ↓
┌──────────────────┐
│ MySQL Database   │ → Stores posts with UTF-8 support
└────────┬─────────┘
         ↓
┌──────────────────┐
│  Laravel API     │ → REST API (Laravel 11)
└────────┬─────────┘
         ↓
┌──────────────────┐
│  React Frontend  │ → DiplomatIQ Dashboard
└──────────────────┘
```

## 🚀 Quick Start

### Prerequisites
- PHP 8.1+ with MySQLi and mbstring extensions
- Composer 2.x
- MySQL 8.0+
- Python 3.8+
- Node.js 16+

### 1. Database Setup

```bash
# Login to MySQL
mysql -u root -p
# Enter password: bisrat1234

# Create database and user
CREATE DATABASE ethiopian_posts CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'ethio_user'@'localhost' IDENTIFIED BY 'ethio_pass_2024';
GRANT ALL PRIVILEGES ON ethiopian_posts.* TO 'ethio_user'@'localhost';
FLUSH PRIVILEGES;
exit;

# Import initial data (5 posts)
mysql -u root -p ethiopian_posts < database/ethiopian_posts.sql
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

# Run scraper (adds 10 more posts)
python scraper.py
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

## 📡 API Endpoints

### Base URL
```
http://localhost:8000/api
```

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
      "source_url": "https://facebook.com/...",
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

## 🔍 Classification System

### Keywords

**Information (English):**
election, vote, campaign, party, candidate, political, government, parliament, minister, policy, debate, rally, ballot, democracy, reform

**Information (Amharic):**
ምርጫ (election), ድምጽ (vote), ዘመቻ (campaign), ፓርቲ (party), እጩ (candidate), ፖለቲካ (politics), መንግስት (government)

**Incident (English):**
conflict, violence, protest, clash, dispute, arrest, tension, crisis, emergency, riot, attack, strike, unrest

**Incident (Amharic):**
ግጭት (conflict), ብጥብጥ (violence), ተቃውሞ (protest), ውዝግብ (dispute), እስር (arrest), ቀውስ (crisis)

## 🎨 Frontend Features

### DiplomatIQ Intelligence Dashboard
- Professional sidebar navigation with branding
- Top search bar with user profile
- Real-time metric cards (Total, Information, Incidents)
- Classification filter (All, Information, Incident)
- Professional post cards with bilingual content
- Detailed post modals with full information
- Bookmark/save functionality with localStorage
- Empty states and loading indicators

### Design System
- **Fonts**: Hanken Grotesk (display), Inter (body), JetBrains Mono (labels)
- **Colors**: Authority Black (#1a1c1e), Teal (#006a61), Rose (#ba1a1a)
- **Icons**: Material Symbols (Outlined + Filled)
- **Layout**: Fixed sidebar, responsive grid

## 📁 Project Structure

```
├── database/
│   └── ethiopian_posts.sql          # Initial SQL dump (5 posts)
│
├── laravel-api/                      # Laravel 11 API
│   ├── app/
│   │   ├── Http/
│   │   │   ├── Controllers/
│   │   │   │   └── PostController.php
│   │   │   └── Middleware/
│   │   │       └── Cors.php
│   │   └── Models/
│   │       └── Post.php
│   ├── routes/
│   │   └── api.php
│   ├── .env
│   ├── composer.json
│   └── artisan
│
├── python-scraper/                   # Python classification script
│   ├── scraper.py                   # Main script
│   ├── classifier.py                # Bilingual classifier
│   ├── database.py                  # Database operations
│   ├── config.py                    # Configuration
│   ├── requirements.txt             # Dependencies
│   └── .env
│
├── react-frontend/                   # React SPA
│   ├── src/
│   │   ├── components/
│   │   │   ├── Sidebar.jsx
│   │   │   ├── TopBar.jsx
│   │   │   ├── MetricCards.jsx
│   │   │   ├── FilterBar.jsx
│   │   │   ├── PostCard.jsx
│   │   │   ├── PostModal.jsx
│   │   │   ├── PostList.jsx
│   │   │   └── SavedPosts.jsx
│   │   ├── services/
│   │   │   └── api.js
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   └── tailwind.config.js
│
└── README.md                         # This file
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

# Get statistics
curl http://localhost:8000/api/posts/stats | jq '.data'
```

### Test Python Scraper
```bash
cd python-scraper
source venv/bin/activate
python scraper.py
# Should output: Successfully inserted X new posts
```

### Test React Frontend
1. Open http://localhost:5173
2. Verify 15 posts are displayed
3. Test filter buttons (All, Information, Incident)
4. Click a post card to open modal
5. Test bookmark functionality
6. Navigate to "SAVED" in sidebar
7. Refresh page - bookmarks should persist

## ⚙️ Configuration

### Database Credentials
- **Host**: 127.0.0.1
- **Port**: 3306
- **Database**: ethiopian_posts
- **Username**: ethio_user
- **Password**: ethio_pass_2024
- **Root Password**: bisrat1234

### API Configuration
- **Laravel Port**: 8000
- **Frontend Port**: 5173
- **CORS**: Enabled for all origins (development)

## 🔒 Security Notes

- CORS is configured for development (allows all origins)
- Database user has limited privileges (only ethiopian_posts database)
- No sensitive data in sample posts
- All credentials are for local development only

## 📝 Data Notes

### Sample Data
- 5 posts from SQL dump
- 10 posts from Python scraper
- Total: 15 posts (10 information, 5 incident)
- All posts are hardcoded samples (not real scraping)
- Mix of English and Amharic content

### No Real Scraping
This system uses hardcoded sample data to comply with:
- Facebook's Terms of Service
- Data privacy regulations
- Ethical scraping guidelines
- No paid scraping services

## 🐛 Troubleshooting

### Posts Not Loading in Frontend
```bash
# Check Laravel API is running
curl http://localhost:8000/api/health

# Check database connection
mysql -u ethio_user -pethio_pass_2024 ethiopian_posts -e "SELECT COUNT(*) FROM posts;"

# Check browser console for errors
# Open DevTools → Console tab
```

### Amharic Characters Show as ????
```bash
# Verify database charset
mysql -u root -p -e "SHOW CREATE DATABASE ethiopian_posts;"
# Should show: CHARACTER SET utf8mb4

# If wrong, recreate with correct charset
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

# Restart server
php artisan serve --host=localhost --port=8000
```

### Python Scraper Errors
```bash
# Activate virtual environment
cd python-scraper
source venv/bin/activate

# Reinstall dependencies
pip install --upgrade -r requirements.txt

# Check database connection
python -c "from database import Database; db = Database(); print('Connected!')"
```

### React Build Errors
```bash
cd react-frontend

# Clear node_modules and reinstall
rm -rf node_modules package-lock.json
npm install

# Clear cache
npm run build -- --force
```

## 🚀 Production Deployment

### Laravel API
```bash
# Optimize for production
php artisan config:cache
php artisan route:cache
php artisan view:cache

# Use proper web server (Apache/Nginx) instead of artisan serve
# Configure CORS for specific frontend domain
# Enable HTTPS
```

### React Frontend
```bash
# Build for production
npm run build

# Output will be in dist/
# Serve with Nginx, Apache, or CDN
```

### Database
- Enable SSL connections
- Regular backups
- Connection pooling
- Query optimization

## 📦 Dependencies

### Laravel (PHP)
- laravel/framework: ^11.0
- PHP 8.1+
- MySQLi extension

### Python
- mysql-connector-python==8.0.33
- python-dotenv==1.0.0

### React
- react: ^18.2.0
- axios: ^1.4.0
- tailwindcss: ^3.3.0

## 📄 License

This project is created for educational/assessment purposes.

## 👤 Author

Developed as a full-stack technical assessment demonstrating:
- Laravel REST API development
- Python data processing and classification
- React frontend development
- MySQL database design
- Bilingual (Amharic/English) support
- Material Design implementation

## 🔗 Git Repository

```bash
# Initialize repository
git init
git add .
git commit -m "Initial commit: Ethiopian Political Posts System"

# Add remote and push
git remote add origin <your-repo-url>
git push -u origin main
```

---

**System Status**: ✅ Complete and Ready for Use

**Total Posts**: 15 (10 information, 5 incident)

**Tech Stack**: Laravel 11 + React 18 + Python 3 + MySQL 8
