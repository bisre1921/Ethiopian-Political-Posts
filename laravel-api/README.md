# Ethiopian Posts API - Laravel Backend

REST API for Ethiopian political and election-related posts with bilingual (Amharic/English) classification.

## 🚀 Quick Start

### Install and Configure

```bash
composer install
cp .env.example .env
php artisan key:generate
php artisan migrate
```

### Start the API Server

**Option 1: Simple script (recommended)**
```bash
./dev
```

**Option 2: Composer command**
```bash
composer run dev
```

**Option 3: Laravel artisan**
```bash
php artisan serve --host=localhost --port=8000
```

The API will be available at: **http://localhost:8000**

### Stop the Server

Press `Ctrl+C` in the terminal where the server is running.

Or kill the process:
```bash
pkill php
```

## 📚 API Documentation

**Swagger UI:** http://localhost:8000/api/documentation

Interactive API documentation with:
- Try it out functionality
- Request/response examples
- Parameter descriptions
- Schema definitions

### Regenerate Swagger Docs

```bash
php artisan l5-swagger:generate
```

Or use the composer script:
```bash
composer run docs
```

## 🔌 API Endpoints

### Health Check
```
GET /api/health
```

### Get All Posts
```
GET /api/posts
```

### Filter Posts by Classification
```
GET /api/posts?classification=information
GET /api/posts?classification=incident
```

## 📊 Response Format

### Success Response
```json
{
  "success": true,
  "count": 15,
  "data": [
    {
      "id": 1,
      "source_url": "https://facebook.com/post/123",
      "content": "Ethiopian election update - የኢትዮጵያ ምርጫ ዜና",
      "media_url": "https://example.com/image.jpg",
      "page_name": "Ethiopian News",
      "post_date": "2024-01-15 10:30:00",
      "classification": "information"
    }
  ]
}
```

### Error Response
```json
{
  "success": false,
  "message": "Error message"
}
```

## ⚙️ Configuration

### Database Connection

Edit `.env` file:
```env
DB_CONNECTION=mysql
DB_HOST=127.0.0.1
DB_PORT=3306
DB_DATABASE=ethiopian_posts
DB_USERNAME=ethio_user
DB_PASSWORD=ethio_pass_2024
DB_CHARSET=utf8mb4
DB_COLLATION=utf8mb4_unicode_ci
```

### Database Migration

The `posts` table is available as a Laravel migration:

```bash
php artisan migrate
```

The root project also includes `database/ethiopian_posts.sql` for sample-data setup.

### CORS Settings

CORS is configured to allow all origins for development.

Edit `config/cors.php` to restrict origins for production.

## 📁 Project Structure

```
laravel-api/
├── app/
│   ├── Http/
│   │   └── Controllers/
│   │       ├── Controller.php          # Base controller with Swagger info
│   │       └── PostController.php      # Posts API endpoints
│   └── Models/
│       └── Post.php                    # Post model
├── config/
│   ├── cors.php                        # CORS configuration
│   └── l5-swagger.php                  # Swagger configuration
├── routes/
│   └── api.php                         # API routes
├── database/
│   └── migrations/
│       └── *_create_posts_table.php     # Posts table schema
├── storage/
│   └── api-docs/                       # Generated Swagger JSON
├── .env                                # Environment configuration
├── composer.json                       # PHP dependencies
├── dev                                 # Quick start script
└── README.md                           # This file
```

## 🛠️ Development Commands

### Install Dependencies
```bash
composer install
```

### Clear Cache
```bash
php artisan config:clear
php artisan cache:clear
```

### Generate Swagger Documentation
```bash
php artisan l5-swagger:generate
```

### Run Tests
```bash
php artisan test
```

## 🧪 Testing the API

### Using cURL
```bash
# Health check
curl http://localhost:8000/api/health

# Get all posts
curl http://localhost:8000/api/posts

# Filter by classification
curl "http://localhost:8000/api/posts?classification=information"
curl "http://localhost:8000/api/posts?classification=incident"
```

### Using Swagger UI
1. Open http://localhost:8000/api/documentation
2. Click on an endpoint
3. Click "Try it out"
4. Enter parameters (if any)
5. Click "Execute"

## 📦 Dependencies

- **Laravel Framework**: ^13.8
- **L5-Swagger**: ^11.1 (Swagger/OpenAPI documentation)
- **PHP**: ^8.3

## 🔒 Security

- Database credentials are stored in `.env` (not committed to git)
- CORS is enabled for development (restrict for production)
- APP_DEBUG is set to false to prevent error leakage

## 🌐 Production Deployment

### Optimize for Production
```bash
php artisan config:cache
php artisan route:cache
php artisan view:cache
composer install --optimize-autoloader --no-dev
```

### Web Server Configuration

**Nginx:**
```nginx
server {
    listen 80;
    server_name api.ethiopianposts.com;
    root /path/to/laravel-api/public;

    location / {
        try_files $uri $uri/ /index.php?$query_string;
    }

    location ~ \.php$ {
        fastcgi_pass unix:/var/run/php/php8.3-fpm.sock;
        fastcgi_index index.php;
        include fastcgi_params;
    }
}
```

**Apache:**
```apache
<VirtualHost *:80>
    ServerName api.ethiopianposts.com
    DocumentRoot /path/to/laravel-api/public

    <Directory /path/to/laravel-api/public>
        AllowOverride All
        Require all granted
    </Directory>
</VirtualHost>
```

## 🐛 Troubleshooting

### Port 8000 Already in Use
```bash
# Find process using port 8000
lsof -i :8000

# Kill the process
kill -9 <PID>

# Or kill all PHP processes
pkill php
```

### Database Connection Failed
```bash
# Check MySQL is running
mysql -u ethio_user -p
# Password: ethio_pass_2024

# Verify database exists
mysql -u ethio_user -p -e "SHOW DATABASES;"
```

### Swagger Not Showing
```bash
# Regenerate documentation
php artisan l5-swagger:generate

# Clear cache
php artisan config:clear

# Restart server
```

## 📝 API Versions

- **Current Version**: 1.0.0
- **Base URL**: http://localhost:8000
- **Documentation**: /api/documentation

## 🤝 Contributing

1. Fork the repository
2. Create feature branch
3. Commit changes
4. Push to branch
5. Create Pull Request

## 📄 License

MIT License - Educational/Assessment Project

---

**Made with Laravel 13 | Swagger/OpenAPI 3.0 | PHP 8.3**
