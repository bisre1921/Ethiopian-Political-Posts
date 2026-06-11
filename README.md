# Ethiopian Political Posts System

A full-stack application for collecting, classifying, and displaying Ethiopian political and election-related Facebook posts.

## System Architecture

- **Python Scraper**: Data collection and classification
- **Laravel API**: RESTful backend service
- **React Frontend**: User interface
- **MySQL Database**: Data storage

## 🌟 Features

- ✅ Collects Ethiopian political posts (Amharic & English)
- ✅ Classifies posts as "information" or "incident"
- ✅ REST API with filtering capabilities
- ✅ Interactive frontend with modal details
- ✅ Duplicate prevention
- ✅ Bilingual keyword classification
- ✅ Responsive design
- ✅ Complete documentation

## 📚 Documentation

- **[QUICK_START.md](QUICK_START.md)** - Get running in 15 minutes
- **[SETUP_GUIDE.md](SETUP_GUIDE.md)** - Detailed setup instructions
- **[TECHNICAL_DOCUMENTATION.md](TECHNICAL_DOCUMENTATION.md)** - Architecture & design
- **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - Complete project overview

## Tech Stack

- Python 3.8+
- Laravel 10.x (PHP 8.1+)
- React 18 + Vite
- MySQL 8.0+

## Setup Instructions

### 1. Database Setup

```bash
# Create MySQL database
mysql -u root -p
```

```sql
CREATE DATABASE ethiopian_posts CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'ethio_user'@'localhost' IDENTIFIED BY 'your_password';
GRANT ALL PRIVILEGES ON ethiopian_posts.* TO 'ethio_user'@'localhost';
FLUSH PRIVILEGES;
EXIT;
```

Or import the provided SQL dump:
```bash
mysql -u root -p ethiopian_posts < database/ethiopian_posts.sql
```

### 2. Python Scraper Setup

```bash
cd python-scraper
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your database credentials

# Run the scraper
python scraper.py
```

### 3. Laravel API Setup

```bash
cd laravel-api
composer install
cp .env.example .env
php artisan key:generate

# Configure database in .env file
# DB_DATABASE=ethiopian_posts
# DB_USERNAME=ethio_user
# DB_PASSWORD=your_password

# Run migrations
php artisan migrate

# Start the API server
php artisan serve
# API will be available at http://localhost:8000
```

### 4. React Frontend Setup

```bash
cd react-frontend
npm install

# Configure API endpoint if needed
# Edit src/services/api.js

# Start development server
npm run dev
# Frontend will be available at http://localhost:5173
```

## API Endpoints

- `GET /api/posts` - Get all posts
- `GET /api/posts?type=information` - Get information posts
- `GET /api/posts?type=incident` - Get incident posts

## Database Schema

**posts** table:
- id (primary key)
- source_url (unique)
- content (text)
- media_url (nullable)
- page_name
- post_date
- classification (information/incident)
- created_at, updated_at

## Classification Keywords

**Information**: election updates, party announcements, campaign news, voter information
**Incident**: disputes, conflicts, violence, irregularities, protests

**Amharic**: የምርጫ, ፖለቲካ, ግጭት, ተቃዋሚ, የፖለቲካ ፓርቲ

## Notes

- The scraper uses ethical data collection methods
- Duplicate posts are prevented via unique source_url
- Both Amharic and English content are supported (UTF-8)
- CORS is enabled for local development

## License

Educational/Exam Project
