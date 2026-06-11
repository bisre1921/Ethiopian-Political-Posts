# System Architecture Diagram

## High-Level Overview

```
┌────────────────────────────────────────────────────────────────┐
│                         USER BROWSER                           │
│                    http://localhost:5173                       │
└───────────────────────────┬────────────────────────────────────┘
                            │ HTTP/AJAX
                            ▼
┌────────────────────────────────────────────────────────────────┐
│                     REACT FRONTEND (Vite)                      │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  App.jsx (State Management)                              │  │
│  │  ├─ FilterBar.jsx (All/Information/Incident)             │  │
│  │  ├─ PostList.jsx                                         │  │
│  │  │  └─ PostCard.jsx (x N)                                │  │
│  │  └─ PostModal.jsx (Conditional)                          │  │
│  │                                                           │  │
│  │  services/api.js (Axios Client)                          │  │
│  └──────────────────────────────────────────────────────────┘  │
└───────────────────────────┬────────────────────────────────────┘
                            │ REST API Calls
                            ▼
┌────────────────────────────────────────────────────────────────┐
│                   LARAVEL API (PHP 8.1+)                       │
│                    http://localhost:8000                       │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  Routes (api.php)                                        │  │
│  │  ├─ GET /api/posts                                       │  │
│  │  ├─ GET /api/posts?type={info|incident}                 │  │
│  │  ├─ GET /api/posts/{id}                                 │  │
│  │  └─ GET /api/posts/stats                                │  │
│  │                                                           │  │
│  │  PostController.php                                      │  │
│  │  ├─ index()    → Get all/filtered posts                 │  │
│  │  ├─ show($id)  → Get single post                        │  │
│  │  └─ stats()    → Get statistics                         │  │
│  │                                                           │  │
│  │  Post Model (Eloquent ORM)                               │  │
│  │  ├─ scopeInformation()                                   │  │
│  │  ├─ scopeIncident()                                      │  │
│  │  └─ scopeByType($type)                                   │  │
│  │                                                           │  │
│  │  Middleware/Cors.php (CORS Headers)                      │  │
│  └──────────────────────────────────────────────────────────┘  │
└───────────────────────────┬────────────────────────────────────┘
                            │ PDO/MySQL
                            ▼
┌────────────────────────────────────────────────────────────────┐
│                   MySQL DATABASE (UTF-8)                       │
│                      Port 3306                                 │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  Database: ethiopian_posts                               │  │
│  │                                                           │  │
│  │  Table: posts                                            │  │
│  │  ├─ id (PK, AUTO_INCREMENT)                              │  │
│  │  ├─ source_url (UNIQUE, VARCHAR 500)                     │  │
│  │  ├─ content (TEXT)                                       │  │
│  │  ├─ media_url (VARCHAR 500, NULL)                        │  │
│  │  ├─ page_name (VARCHAR 255)                              │  │
│  │  ├─ post_date (DATETIME)                                 │  │
│  │  ├─ classification (ENUM: information|incident)          │  │
│  │  ├─ created_at (TIMESTAMP)                               │  │
│  │  └─ updated_at (TIMESTAMP)                               │  │
│  │                                                           │  │
│  │  Indexes:                                                │  │
│  │  ├─ UNIQUE (source_url)                                  │  │
│  │  ├─ INDEX (classification)                               │  │
│  │  └─ INDEX (post_date)                                    │  │
│  └──────────────────────────────────────────────────────────┘  │
└───────────────────────────┬────────────────────────────────────┘
                            ▲
                            │ PyMySQL
                            │
┌────────────────────────────────────────────────────────────────┐
│                   PYTHON SCRAPER (3.8+)                        │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  scraper.py (Main Orchestrator)                          │  │
│  │  ├─ get_sample_posts()                                   │  │
│  │  ├─ process_post(post_data)                              │  │
│  │  └─ run() → Main execution                               │  │
│  │                                                           │  │
│  │  classifier.py (Classification Engine)                   │  │
│  │  ├─ INFORMATION_KEYWORDS (EN + AM)                       │  │
│  │  ├─ INCIDENT_KEYWORDS (EN + AM)                          │  │
│  │  ├─ classify(content) → str                              │  │
│  │  └─ get_classification_confidence() → dict               │  │
│  │                                                           │  │
│  │  database.py (Database Operations)                       │  │
│  │  ├─ connect()                                            │  │
│  │  ├─ post_exists(source_url) → bool                       │  │
│  │  ├─ insert_post(post_data) → bool                        │  │
│  │  ├─ get_all_posts() → list                               │  │
│  │  ├─ get_posts_by_classification(type) → list             │  │
│  │  └─ get_stats() → dict                                   │  │
│  │                                                           │  │
│  │  config.py (Configuration)                               │  │
│  │  └─ Loads .env variables                                 │  │
│  └──────────────────────────────────────────────────────────┘  │
└────────────────────────────────────────────────────────────────┘
```

## Data Flow - Post Creation

```
┌─────────────────┐
│  Data Source    │ (Facebook/Manual)
│  (Sample Data)  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ scraper.py      │
│ get_posts()     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ classifier.py   │
│ classify()      │
│ ├─ Count Info   │
│ │  Keywords     │
│ └─ Count Inc.   │
│    Keywords     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ database.py     │
│ post_exists()?  │
└────────┬────────┘
         │
    ┌────┴────┐
    │         │
    ▼         ▼
  Yes        No
(Skip)    (Insert)
    │         │
    └────┬────┘
         │
         ▼
┌─────────────────┐
│  MySQL DB       │
│  posts table    │
└─────────────────┘
```

## Data Flow - Post Retrieval

```
┌─────────────────┐
│  User Action    │ (Click filter button)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ FilterBar.jsx   │
│ onFilterChange()│
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ App.jsx         │
│ loadPosts(type) │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ api.js          │
│ fetchPosts(type)│
└────────┬────────┘
         │
         ▼ HTTP GET
┌─────────────────┐
│ Laravel API     │
│ /api/posts      │
│ ?type=...       │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│PostController   │
│ index()         │
│ ├─ Query DB     │
│ └─ Apply filter │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Post Model      │
│ Eloquent ORM    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  MySQL DB       │
│  SELECT * FROM  │
│  posts WHERE... │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│PostController   │
│ return JSON     │
└────────┬────────┘
         │
         ▼ JSON Response
┌─────────────────┐
│ api.js          │
│ response.data   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ App.jsx         │
│ setPosts(data)  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ PostList.jsx    │
│ ├─ PostCard     │
│ ├─ PostCard     │
│ └─ PostCard     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  User Sees      │
│  Filtered Posts │
└─────────────────┘
```

## Component Interaction - Modal Flow

```
┌─────────────────┐
│  User clicks    │
│  Post Card      │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ PostCard.jsx    │
│ onClick()       │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ App.jsx         │
│ handlePostClick │
│ ├─ setSelected  │
│ └─ openModal    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ PostModal.jsx   │
│ ├─ Display full │
│ │  post details │
│ ├─ Media        │
│ ├─ Link         │
│ └─ Close button │
└────────┬────────┘
         │
    ┌────┴────┐
    │         │
    ▼         ▼
  Click X   Press ESC
    │         │
    └────┬────┘
         │
         ▼
┌─────────────────┐
│ App.jsx         │
│ handleCloseModal│
│ ├─ setSelected  │
│ │  to null      │
│ └─ closeModal   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Modal closes   │
│  User back to   │
│  list view      │
└─────────────────┘
```

## Classification Algorithm Flow

```
┌──────────────────┐
│  Post Content    │
│  (Amharic/EN)    │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│  Normalize       │
│  (lowercase)     │
└────────┬─────────┘
         │
    ┌────┴────┐
    │         │
    ▼         ▼
┌─────────┐ ┌─────────┐
│ Count   │ │ Count   │
│ INFO    │ │ INCIDENT│
│ Keywords│ │ Keywords│
└────┬────┘ └────┬────┘
     │           │
     ▼           ▼
   Score1      Score2
     │           │
     └─────┬─────┘
           │
           ▼
┌──────────────────┐
│  Compare Scores  │
└────────┬─────────┘
         │
    ┌────┴────┐
    │         │
    ▼         ▼
 Score2 >  Score1 > 0
 Score1
    │         │
    ▼         ▼
┌─────────┐ ┌─────────┐
│INCIDENT │ │INFO     │
└─────────┘ └─────────┘
```

## Technology Stack Layers

```
┌─────────────────────────────────────────────────┐
│          PRESENTATION LAYER                     │
│  React 18 + Vite + Modern CSS                   │
│  - Component-based UI                           │
│  - State management                             │
│  - Responsive design                            │
└────────────────┬────────────────────────────────┘
                 │ REST API (JSON)
┌─────────────────────────────────────────────────┐
│          BUSINESS LOGIC LAYER                   │
│  Laravel 10 + PHP 8.1                           │
│  - RESTful API                                  │
│  - Eloquent ORM                                 │
│  - CORS middleware                              │
└────────────────┬────────────────────────────────┘
                 │ PDO/MySQL
┌─────────────────────────────────────────────────┐
│          DATA LAYER                             │
│  MySQL 8.0 (UTF-8MB4)                           │
│  - Normalized schema                            │
│  - Indexes for performance                      │
│  - UNIQUE constraints                           │
└────────────────┬────────────────────────────────┘
                 ▲
                 │ PyMySQL
┌─────────────────────────────────────────────────┐
│          DATA COLLECTION LAYER                  │
│  Python 3.8+                                    │
│  - Web scraping (sample mode)                   │
│  - NLP classification                           │
│  - Data validation                              │
└─────────────────────────────────────────────────┘
```

## Deployment Architecture

```
┌─────────────────────────────────────────────────┐
│              DEVELOPMENT                        │
│                                                 │
│  Terminal 1: php artisan serve (port 8000)     │
│  Terminal 2: npm run dev (port 5173)           │
│  Terminal 3: python scraper.py (on-demand)     │
│  Database: MySQL localhost:3306                 │
└─────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────┐
│              PRODUCTION                         │
│                                                 │
│  ┌──────────────────┐                          │
│  │  Nginx/Apache    │ (Frontend static files)  │
│  │  Port 80/443     │                          │
│  └────────┬─────────┘                          │
│           │                                     │
│  ┌────────▼─────────┐                          │
│  │  PHP-FPM         │ (Laravel API)            │
│  │  PHP 8.1+        │                          │
│  └────────┬─────────┘                          │
│           │                                     │
│  ┌────────▼─────────┐                          │
│  │  MySQL Server    │ (Database)               │
│  │  Port 3306       │                          │
│  └──────────────────┘                          │
│                                                 │
│  ┌──────────────────┐                          │
│  │  Cron Job        │ (Python scraper)         │
│  │  Daily at 2 AM   │                          │
│  └──────────────────┘                          │
└─────────────────────────────────────────────────┘
```

## Security Layers

```
┌─────────────────────────────────────────────────┐
│          APPLICATION SECURITY                   │
│                                                 │
│  React:                                         │
│  ├─ XSS Protection (auto-escaping)              │
│  └─ HTTPS only (production)                     │
│                                                 │
│  Laravel:                                       │
│  ├─ CSRF Protection                             │
│  ├─ SQL Injection Prevention (ORM)              │
│  ├─ Input Validation                            │
│  └─ Environment Variables                       │
│                                                 │
│  Database:                                      │
│  ├─ User Privileges (limited)                   │
│  ├─ UNIQUE Constraints                          │
│  └─ Prepared Statements                         │
│                                                 │
│  Python:                                        │
│  ├─ Virtual Environment                         │
│  ├─ Input Validation                            │
│  └─ Error Handling                              │
└─────────────────────────────────────────────────┘
```

## File System Structure

```
ethiopian-political-posts/
│
├── 📁 database/                    # Database layer
│   └── schema.sql                  # Structure + sample data
│
├── 📁 python-scraper/              # Data collection
│   ├── scraper.py                  # Orchestrator
│   ├── classifier.py               # NLP engine
│   ├── database.py                 # DB operations
│   ├── config.py                   # Configuration
│   └── requirements.txt            # Dependencies
│
├── 📁 laravel-api/                 # Business logic
│   ├── 📁 app/
│   │   ├── 📁 Http/
│   │   │   ├── 📁 Controllers/
│   │   │   │   └── PostController.php
│   │   │   └── 📁 Middleware/
│   │   │       └── Cors.php
│   │   └── 📁 Models/
│   │       └── Post.php
│   ├── 📁 routes/
│   │   └── api.php
│   └── 📁 database/
│       └── 📁 migrations/
│           └── create_posts_table.php
│
└── 📁 react-frontend/              # Presentation
    ├── 📁 src/
    │   ├── 📁 components/
    │   │   ├── FilterBar.jsx
    │   │   ├── PostList.jsx
    │   │   ├── PostCard.jsx
    │   │   └── PostModal.jsx
    │   ├── 📁 services/
    │   │   └── api.js
    │   ├── App.jsx
    │   ├── App.css
    │   └── main.jsx
    └── index.html
```

## Request/Response Cycle

```
User Action (Click "Information" filter)
         │
         ▼
[FilterBar] onClick() → activeFilter='information'
         │
         ▼
[App] handleFilterChange('information')
         │
         ▼
[App] loadPosts('information')
         │
         ▼
[api.js] fetchPosts('information')
         │
         ▼ HTTP GET /api/posts?type=information
         │
[Laravel] Route → PostController@index
         │
         ▼
[Controller] index(Request $request)
         │   $type = $request->query('type')
         │   $query = Post::orderBy('post_date', 'desc')
         │   if ($type) $query->byType($type)
         │
         ▼
[Model] scopeByType('information')
         │   where('classification', 'information')
         │
         ▼
[Database] SELECT * FROM posts 
           WHERE classification = 'information'
           ORDER BY post_date DESC
         │
         ▼
[Controller] return json([
              'success' => true,
              'count' => 6,
              'filter' => 'information',
              'data' => [...]
            ])
         │
         ▼ JSON Response
         │
[api.js] response.data
         │
         ▼
[App] setPosts(response.data.data)
         │
         ▼
[PostList] receives posts prop
         │
         ▼
[PostCard × 6] render individual cards
         │
         ▼
User sees 6 information posts
```

This architecture ensures:
- ✅ Separation of concerns
- ✅ Scalability
- ✅ Maintainability
- ✅ Clear data flow
- ✅ Testability
- ✅ Security
