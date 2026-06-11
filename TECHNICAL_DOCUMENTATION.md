# Technical Documentation

## System Architecture

### Overview
The system follows a 3-tier architecture:
1. **Data Layer:** MySQL database with UTF-8 support
2. **Business Logic Layer:** Python scraper + Laravel API
3. **Presentation Layer:** React SPA

### Data Flow
```
Facebook/Sources → Python Scraper → MySQL ← Laravel API ← React Frontend
                  (Classification)         (REST)        (AJAX)
```

## Database Schema

### posts table
```sql
id              BIGINT UNSIGNED PRIMARY KEY AUTO_INCREMENT
source_url      VARCHAR(500) UNIQUE NOT NULL
content         TEXT NOT NULL
media_url       VARCHAR(500) NULL
page_name       VARCHAR(255) NOT NULL
post_date       DATETIME NOT NULL
classification  ENUM('information', 'incident') NOT NULL
created_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP
updated_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP

INDEXES:
- idx_classification (classification)
- idx_post_date (post_date)
- UNIQUE (source_url)
```

### Design Decisions

1. **source_url as UNIQUE:** Prevents duplicate posts
2. **ENUM for classification:** Ensures data integrity
3. **UTF8MB4 charset:** Supports Amharic characters
4. **Indexed fields:** Improves query performance
5. **Timestamps:** Tracks data creation/updates

## Python Scraper

### Modules

#### scraper.py
Main orchestrator that:
- Coordinates data collection
- Calls classifier
- Handles database operations
- Prevents duplicates
- Provides statistics

#### classifier.py
Classification engine using keyword matching:
- **Information keywords:** election board, voter registration, campaign
- **Incident keywords:** conflict, dispute, violence, fraud
- **Scoring system:** Counts keyword matches
- **Bilingual:** Supports Amharic and English

#### database.py
Database abstraction layer:
- PyMySQL connection management
- CRUD operations
- Duplicate checking
- Statistics gathering
- Error handling

#### config.py
Configuration management:
- Environment variables via dotenv
- Database credentials
- Scraper settings

### Classification Algorithm

```python
def classify(content):
    info_score = count_keywords(content, INFORMATION_KEYWORDS)
    incident_score = count_keywords(content, INCIDENT_KEYWORDS)
    
    if incident_score > info_score:
        return 'incident'
    elif info_score > 0:
        return 'information'
    else:
        return 'information'  # default
```

## Laravel API

### Routes
```php
GET /api/posts              # All posts (ordered by date desc)
GET /api/posts?type=information  # Filter information
GET /api/posts?type=incident     # Filter incidents
GET /api/posts/{id}        # Single post
GET /api/posts/stats       # Statistics
GET /api/health            # Health check
```

### PostController Methods

#### index(Request $request)
- Accepts optional `type` query parameter
- Returns filtered posts with metadata
- Includes count and filter info

#### show($id)
- Returns single post by ID
- 404 if not found

#### stats()
- Total posts count
- Count by classification
- Oldest/newest post dates

### Model: Post

**Scopes:**
- `information()` - Only information posts
- `incident()` - Only incident posts
- `byType($type)` - Dynamic filtering

**Casts:**
- `post_date` → datetime
- Timestamps → datetime

### Middleware

#### Cors.php
Enables Cross-Origin Resource Sharing:
- Allows all origins (development)
- Permits GET, POST, PUT, DELETE
- Accepts standard headers

**Production:** Restrict to specific domain

### API Response Format

**Success:**
```json
{
  "success": true,
  "count": 5,
  "filter": "information",
  "data": [...]
}
```

**Error:**
```json
{
  "success": false,
  "message": "Error description",
  "error": "Technical details"
}
```

## React Frontend

### Component Hierarchy
```
App
├── FilterBar
├── PostList
│   └── PostCard (multiple)
└── PostModal (conditional)
```

### State Management

**App.jsx** manages:
- `posts` - Array of post objects
- `loading` - Boolean loading state
- `error` - Error messages
- `activeFilter` - Current filter ('all', 'information', 'incident')
- `selectedPost` - Post for modal display
- `isModalOpen` - Modal visibility

### Components

#### App.jsx
- Root component
- Fetches data from API
- Manages global state
- Handles filter changes
- Controls modal

#### FilterBar.jsx
- Displays 3 filter buttons
- Shows post count
- Highlights active filter
- Emits filter change events

#### PostList.jsx
- Renders grid of posts
- Handles empty state
- Passes click handlers to cards

#### PostCard.jsx
- Displays post preview
- Shows classification badge
- Truncates long content (200 chars)
- Formats dates
- Handles media with error fallback

#### PostModal.jsx
- Full post details
- Media display
- Link to original source
- Keyboard navigation (ESC)
- Backdrop click to close

### API Service

**api.js** provides:
- Axios instance with base URL
- `fetchPosts(type)` - Get all or filtered posts
- `fetchPostById(id)` - Get single post
- `fetchStats()` - Get statistics
- Error handling

### Styling Approach

- **CSS Variables:** None used (could be improvement)
- **Responsive Grid:** CSS Grid with auto-fill
- **Mobile-first:** Breakpoint at 768px
- **Animations:** Subtle hover effects
- **Color Scheme:**
  - Primary: #667eea (purple)
  - Information: Blue (#1976d2)
  - Incident: Red (#c62828)

## Security Considerations

### Current Implementation
- CORS open for development
- No authentication
- No rate limiting
- No input sanitization
- No XSS protection (React handles)
- No SQL injection (Laravel ORM handles)

### Production Requirements
1. Restrict CORS to specific domain
2. Add API authentication (Laravel Sanctum)
3. Implement rate limiting
4. Add request validation
5. Enable HTTPS
6. Secure database credentials
7. Use environment-specific configs

## Performance Optimizations

### Database
- Indexed classification column
- Indexed post_date for sorting
- Unique index on source_url

### Laravel
- Eloquent query optimization
- Eager loading if needed (no relations currently)
- Response caching could be added

### React
- Lazy loading images (`loading="lazy"`)
- Error boundaries could be added
- Virtual scrolling for large lists (future)
- Memoization opportunities

## Testing Strategy

### Manual Testing
1. Database connectivity
2. Duplicate prevention
3. Classification accuracy
4. API endpoints
5. Frontend filters
6. Modal functionality
7. Responsive design
8. Amharic text display

### Automated Testing (Future)

**Python:**
```bash
pytest tests/
```
- Test classifier accuracy
- Test database operations
- Mock data collection

**Laravel:**
```bash
php artisan test
```
- API endpoint tests
- Model tests
- Validation tests

**React:**
```bash
npm test
```
- Component rendering
- User interactions
- API integration

## Deployment

### Development
```bash
# Terminal 1
cd laravel-api && php artisan serve

# Terminal 2
cd react-frontend && npm run dev

# Terminal 3 (when needed)
cd python-scraper && python scraper.py
```

### Production

**Python Scraper:**
```bash
# Cron job (daily at 2 AM)
0 2 * * * cd /path/to/scraper && /path/to/venv/bin/python scraper.py
```

**Laravel API:**
```bash
# Build assets
composer install --optimize-autoloader --no-dev

# Configure web server (nginx/apache)
# Point to /public directory
```

**React Frontend:**
```bash
# Build
npm run build

# Serve dist/ folder with nginx/apache
# Configure API URL for production
```

## Maintenance

### Database Backup
```bash
mysqldump -u ethio_user -p ethiopian_posts > backup_$(date +%Y%m%d).sql
```

### Log Monitoring
- Laravel: `storage/logs/laravel.log`
- Python: Could add logging module
- Web server: Access/error logs

### Updates
- Regular dependency updates
- Security patches
- Database optimization
- Performance monitoring

## Future Enhancements

1. **User Authentication:** Admin panel for data management
2. **Real-time Updates:** WebSocket for live posts
3. **Search Functionality:** Full-text search
4. **Analytics Dashboard:** Trends and insights
5. **Export Features:** CSV/PDF downloads
6. **Sentiment Analysis:** ML-based classification
7. **Multi-language UI:** Interface translations
8. **Image Analysis:** OCR for Amharic text in images
9. **Notifications:** Alert for incident posts
10. **API Versioning:** v1, v2 endpoints
