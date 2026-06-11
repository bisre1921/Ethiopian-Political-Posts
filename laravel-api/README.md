# Ethiopian Posts API - Laravel Backend

RESTful API for serving Ethiopian political posts data.

## Requirements

- PHP 8.1 or higher
- Composer
- MySQL 8.0+

## Installation

```bash
# Install dependencies
composer install

# Copy environment file
cp .env.example .env

# Generate application key
php artisan key:generate

# Configure database in .env
# DB_DATABASE=ethiopian_posts
# DB_USERNAME=ethio_user
# DB_PASSWORD=your_password

# Run migrations
php artisan migrate

# Start the development server
php artisan serve
```

The API will be available at `http://localhost:8000`

## API Endpoints

### Get All Posts
```
GET /api/posts
```

### Filter Posts by Type
```
GET /api/posts?type=information
GET /api/posts?type=incident
```

### Get Single Post
```
GET /api/posts/{id}
```

### Get Statistics
```
GET /api/posts/stats
```

### Health Check
```
GET /api/health
```

## Response Format

### Success Response
```json
{
  "success": true,
  "count": 10,
  "filter": "all",
  "data": [
    {
      "id": 1,
      "source_url": "https://...",
      "content": "...",
      "media_url": "https://...",
      "page_name": "...",
      "post_date": "2024-01-15T10:30:00.000000Z",
      "classification": "information",
      "created_at": "2024-01-20T08:00:00.000000Z",
      "updated_at": "2024-01-20T08:00:00.000000Z"
    }
  ]
}
```

### Error Response
```json
{
  "success": false,
  "message": "Error description"
}
```

## CORS

CORS is enabled for all origins in development. Adjust `app/Http/Middleware/Cors.php` for production.

## Testing

```bash
# Test with curl
curl http://localhost:8000/api/posts

# Filter by type
curl http://localhost:8000/api/posts?type=information

# Get stats
curl http://localhost:8000/api/posts/stats
```
