# Ethiopian Political Posts - Complete Setup Guide

This guide will walk you through setting up the entire system from scratch.

## Prerequisites

Make sure you have the following installed:
- MySQL 8.0+
- PHP 8.1+ with Composer
- Python 3.8+
- Node.js 18+ with npm

## Step-by-Step Setup

### 1. Database Setup (5 minutes)

```bash
# Log into MySQL
mysql -u root -p

# Create database and user
CREATE DATABASE ethiopian_posts CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'ethio_user'@'localhost' IDENTIFIED BY 'ethio_pass_2024';
GRANT ALL PRIVILEGES ON ethiopian_posts.* TO 'ethio_user'@'localhost';
FLUSH PRIVILEGES;
EXIT;

# Import the schema
mysql -u root -p ethiopian_posts < database/ethiopian_posts.sql
```

Or if you prefer, you can let Laravel handle the migrations in step 3.

### 2. Python Scraper Setup (5 minutes)

```bash
cd python-scraper

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env

# Edit .env with your database credentials
nano .env  # or use your preferred editor
```

Your `.env` should look like:
```env
DB_HOST=localhost
DB_PORT=3306
DB_NAME=ethiopian_posts
DB_USER=ethio_user
DB_PASSWORD=ethio_pass_2024
SCRAPER_MODE=sample
```

**Test the scraper:**
```bash
python scraper.py
```

You should see posts being processed and inserted into the database.

### 3. Laravel API Setup (10 minutes)

```bash
cd ../laravel-api

# Install dependencies
composer install

# Copy environment file
cp .env.example .env

# Edit .env with database credentials
nano .env
```

Update these lines in `.env`:
```env
DB_DATABASE=ethiopian_posts
DB_USERNAME=ethio_user
DB_PASSWORD=ethio_pass_2024
```

```bash
# Generate application key
php artisan key:generate

# Run migrations (if you haven't imported the SQL file)
php artisan migrate

# Start the API server
php artisan serve
```

**Test the API:**

Open another terminal and run:
```bash
curl http://localhost:8000/api/posts
```

You should see JSON response with posts.

### 4. React Frontend Setup (5 minutes)

```bash
cd ../react-frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

The frontend will automatically open at `http://localhost:5173`

## Verify Everything is Working

1. **Check Database:**
   ```bash
   mysql -u ethio_user -p ethiopian_posts -e "SELECT COUNT(*) FROM posts;"
   ```
   Should show the number of posts.

2. **Check API:**
   ```bash
   curl http://localhost:8000/api/posts
   ```
   Should return JSON with posts.

3. **Check Frontend:**
   Open `http://localhost:5173` in your browser. You should see:
   - Filter buttons (All, Information, Incident)
   - Posts displayed in cards
   - Ability to click and view post details

## Testing the System

### Test Filtering
1. Click "All Posts" - see all posts
2. Click "Information" - see only information posts
3. Click "Incidents" - see only incident posts

### Test Modal
1. Click any post card
2. Modal should open with full details
3. Press ESC or click close to dismiss

### Test Duplicate Prevention
```bash
cd python-scraper
python scraper.py
```
Second run should show "Duplicates skipped" for existing posts.

## Project Structure

```
ethiopian-political-posts/
├── database/               # SQL schema and dumps
│   └── ethiopian_posts.sql
├── python-scraper/         # Data collection
│   ├── scraper.py
│   ├── classifier.py
│   ├── database.py
│   ├── config.py
│   └── requirements.txt
├── laravel-api/            # REST API
│   ├── app/
│   ├── routes/api.php
│   └── database/migrations/
└── react-frontend/         # User interface
    ├── src/
    │   ├── components/
    │   ├── services/
    │   └── App.jsx
    └── package.json
```

## Common Issues & Solutions

### Issue: "Can't connect to MySQL server"
**Solution:** Make sure MySQL is running:
```bash
# macOS
brew services start mysql

# Linux
sudo systemctl start mysql
```

### Issue: "Access denied for user"
**Solution:** Re-create the database user with correct privileges.

### Issue: Laravel "No application encryption key"
**Solution:** Run `php artisan key:generate`

### Issue: React "API connection error"
**Solution:** Make sure Laravel server is running on port 8000.

### Issue: Amharic text appears as ????
**Solution:** Ensure MySQL uses utf8mb4 charset. Check database configuration.

## Running All Services at Once

You'll need 3 terminal windows:

**Terminal 1 - Laravel API:**
```bash
cd laravel-api
php artisan serve
```

**Terminal 2 - React Frontend:**
```bash
cd react-frontend
npm run dev
```

**Terminal 3 - Python Scraper (when needed):**
```bash
cd python-scraper
source venv/bin/activate
python scraper.py
```

## Production Deployment Notes

1. **Database:** Use strong passwords and restricted user privileges
2. **Laravel:** Set `APP_ENV=production` and `APP_DEBUG=false`
3. **React:** Build with `npm run build` and serve with nginx/apache
4. **API:** Configure proper CORS for your domain in Laravel middleware
5. **Python:** Set up cron job for periodic scraping

## Data Collection Notes

The current implementation uses sample data because:
- Facebook scraping violates their Terms of Service
- Automated scraping without authorization is problematic
- The exam requires a working system, not actual scraping

For production:
- Use Facebook Graph API (requires approval)
- Implement manual data entry interface
- Use RSS feeds from Ethiopian news sources
- Partner with data providers

## License

Educational/Exam Project
