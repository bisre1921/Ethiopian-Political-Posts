# Quick Start Guide - Ethiopian Political Posts System

Get up and running in under 15 minutes!

## Prerequisites Check

```bash
# Check MySQL
mysql --version

# Check PHP
php --version

# Check Composer
composer --version

# Check Python
python3 --version

# Check Node.js
node --version
npm --version
```

All installed? Great! Let's go.

## 1-Minute Database Setup

```bash
# Create and import database
mysql -u root -p <<EOF
CREATE DATABASE ethiopian_posts CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'ethio_user'@'localhost' IDENTIFIED BY 'ethio_pass_2024';
GRANT ALL PRIVILEGES ON ethiopian_posts.* TO 'ethio_user'@'localhost';
FLUSH PRIVILEGES;
EOF

# Import schema
mysql -u root -p ethiopian_posts < database/ethiopian_posts.sql
```

## 3-Minute Python Setup

```bash
cd python-scraper
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env

# Edit .env file (set your DB password)
echo "DB_HOST=localhost
DB_PORT=3306
DB_NAME=ethiopian_posts
DB_USER=ethio_user
DB_PASSWORD=ethio_pass_2024
SCRAPER_MODE=sample" > .env

# Run scraper
python scraper.py
```

Expected output:
```
✓ Database connection established
Processing 10 posts...
✓ Successfully added: 10
```

## 5-Minute Laravel Setup

```bash
cd ../laravel-api
composer install
cp .env.example .env

# Update .env
sed -i '' 's/DB_DATABASE=.*/DB_DATABASE=ethiopian_posts/' .env
sed -i '' 's/DB_USERNAME=.*/DB_USERNAME=ethio_user/' .env
sed -i '' 's/DB_PASSWORD=.*/DB_PASSWORD=ethio_pass_2024/' .env

php artisan key:generate
php artisan serve
```

Keep this terminal open! API running at http://localhost:8000

## 3-Minute React Setup

Open a NEW terminal:

```bash
cd react-frontend
npm install
npm run dev
```

Browser opens at http://localhost:5173 - You're done! 🎉

## Quick Test

1. **See posts:** Frontend should show posts
2. **Test filters:** Click Information/Incident buttons
3. **View details:** Click any post card
4. **Check API:** Visit http://localhost:8000/api/posts

## What You Should See

### Frontend (http://localhost:5173)
- Purple gradient background
- Filter buttons at top
- Post cards in grid layout
- Classification badges (blue/red)
- Working modal on click

### API (http://localhost:8000/api/posts)
```json
{
  "success": true,
  "count": 10,
  "filter": "all",
  "data": [...]
}
```

## Troubleshooting

**"Connection refused"**
→ Make sure all services are running (MySQL, PHP artisan serve)

**"No posts showing"**
→ Run `python scraper.py` again to populate data

**"CORS error"**
→ Make sure Laravel API is on port 8000

**"Blank page"**
→ Check browser console, ensure React dev server is running

## Next Steps

1. Read `SETUP_GUIDE.md` for detailed information
2. Read `TECHNICAL_DOCUMENTATION.md` for architecture
3. Explore the code and customize
4. Add your own posts via Python scraper

## Development Workflow

**3 Terminal Windows:**

```bash
# Terminal 1
cd laravel-api && php artisan serve

# Terminal 2
cd react-frontend && npm run dev

# Terminal 3 (as needed)
cd python-scraper && source venv/bin/activate && python scraper.py
```

## File Structure Summary

```
├── database/                   # SQL schema
├── python-scraper/            # Data collection
│   ├── scraper.py            # Main script
│   ├── classifier.py         # Classification logic
│   └── database.py           # DB operations
├── laravel-api/              # Backend API
│   ├── app/Http/Controllers/ # API controllers
│   ├── app/Models/           # Eloquent models
│   └── routes/api.php        # API routes
└── react-frontend/           # Frontend
    ├── src/components/       # React components
    ├── src/services/         # API client
    └── src/App.jsx          # Main app
```

## Key URLs

- Frontend: http://localhost:5173
- API: http://localhost:8000/api
- API Health: http://localhost:8000/api/health
- API Posts: http://localhost:8000/api/posts
- Filter Info: http://localhost:8000/api/posts?type=information
- Filter Incident: http://localhost:8000/api/posts?type=incident

## API Testing with curl

```bash
# Get all posts
curl http://localhost:8000/api/posts

# Filter information posts
curl http://localhost:8000/api/posts?type=information

# Filter incident posts
curl http://localhost:8000/api/posts?type=incident

# Get statistics
curl http://localhost:8000/api/posts/stats

# Get single post
curl http://localhost:8000/api/posts/1
```

## Features Checklist

- ✅ MySQL database with UTF-8 support
- ✅ Python scraper with bilingual classification
- ✅ Duplicate prevention
- ✅ Laravel RESTful API
- ✅ Filter by classification
- ✅ React frontend with modern UI
- ✅ Modal for post details
- ✅ Responsive design
- ✅ Amharic & English support
- ✅ Sample data included

## Success Criteria

Your exam submission is complete when:

1. ✅ Database is created and populated
2. ✅ Python scraper runs without errors
3. ✅ Laravel API returns JSON responses
4. ✅ React frontend displays posts
5. ✅ Filtering works correctly
6. ✅ Modal opens and displays details
7. ✅ Duplicate prevention works
8. ✅ Classification logic functions
9. ✅ README and documentation complete
10. ✅ Git repository ready for submission

## Git Submission

```bash
git init
git add .
git commit -m "Ethiopian Political Posts System - Full Implementation"
git remote add origin <your-repo-url>
git push -u origin main
```

## Need Help?

- Check `SETUP_GUIDE.md` for detailed setup
- Check `TECHNICAL_DOCUMENTATION.md` for architecture details
- Review component code with inline comments
- Test API endpoints individually

Good luck with your exam! 🚀
