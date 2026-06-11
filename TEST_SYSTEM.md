# System Testing Guide

This document provides a comprehensive testing checklist to verify all components work correctly.

## Pre-Test Setup

Ensure all services are running:
```bash
# Terminal 1: Laravel API
cd laravel-api && php artisan serve

# Terminal 2: React Frontend
cd react-frontend && npm run dev

# Terminal 3: For scraper tests
cd python-scraper && source venv/bin/activate
```

## 1. Database Tests

### Test 1.1: Database Connection
```bash
mysql -u ethio_user -p ethio_pass_2024 ethiopian_posts -e "SHOW TABLES;"
```
**Expected:** Shows `posts` table

### Test 1.2: Data Integrity
```bash
mysql -u ethio_user -p ethio_pass_2024 ethiopian_posts -e "
SELECT 
  COUNT(*) as total,
  SUM(CASE WHEN classification = 'information' THEN 1 ELSE 0 END) as info,
  SUM(CASE WHEN classification = 'incident' THEN 1 ELSE 0 END) as incident
FROM posts;"
```
**Expected:** Shows count of posts by type

### Test 1.3: UTF-8 Support
```bash
mysql -u ethio_user -p ethio_pass_2024 ethiopian_posts -e "
SELECT content FROM posts WHERE content LIKE '%የምርጫ%' LIMIT 1;"
```
**Expected:** Amharic characters display correctly

### Test 1.4: Unique Constraint
```bash
mysql -u ethio_user -p ethio_pass_2024 ethiopian_posts -e "
SELECT COUNT(*) as total, COUNT(DISTINCT source_url) as unique_urls FROM posts;"
```
**Expected:** total = unique_urls (no duplicates)

## 2. Python Scraper Tests

### Test 2.1: Module Imports
```bash
cd python-scraper
python -c "
from scraper import EthiopianPostsScraper
from classifier import PostClassifier
from database import Database
from config import Config
print('✓ All modules import successfully')
"
```
**Expected:** Success message

### Test 2.2: Classifier Accuracy
```bash
python -c "
from classifier import PostClassifier
classifier = PostClassifier()

# Test cases
tests = [
    ('የምርጫ ቦርድ election announcement', 'information'),
    ('Conflict and violence during protest', 'incident'),
    ('Voter registration campaign launched', 'information'),
    ('የግጭት reports from polling stations', 'incident')
]

for content, expected in tests:
    result = classifier.classify(content)
    status = '✓' if result == expected else '✗'
    print(f'{status} Expected: {expected}, Got: {result}')
"
```
**Expected:** All tests pass

### Test 2.3: Database Operations
```bash
python -c "
from database import Database
db = Database()
stats = db.get_stats()
print(f'✓ Total posts: {stats[\"total\"]}')
print(f'✓ Information: {stats[\"information\"]}')
print(f'✓ Incidents: {stats[\"incident\"]}')
db.disconnect()
"
```
**Expected:** Shows current statistics

### Test 2.4: Duplicate Prevention
```bash
python scraper.py
```
**Expected:** First run adds posts, second run shows "Duplicates skipped"

### Test 2.5: Full Scraper Run
```bash
python scraper.py
```
**Expected Output:**
```
====================================================================
Ethiopian Political Posts Scraper
====================================================================

✓ Database connection established
Starting data collection and processing...

Processing 10 posts...

[1/10] Processing: Ethiopian National Electoral Board
  → Classified as: information
✓ Post inserted: https://...
...
====================================================================
Processing Complete!
====================================================================
✓ Successfully added: X
⊘ Duplicates skipped: Y
✗ Errors: 0
```

## 3. Laravel API Tests

### Test 3.1: Health Check
```bash
curl http://localhost:8000/api/health
```
**Expected:**
```json
{
  "status": "ok",
  "message": "Ethiopian Posts API is running",
  "timestamp": "2024-01-20T10:30:00.000000Z"
}
```

### Test 3.2: Get All Posts
```bash
curl http://localhost:8000/api/posts
```
**Expected:**
```json
{
  "success": true,
  "count": 10,
  "filter": "all",
  "data": [...]
}
```

### Test 3.3: Filter Information Posts
```bash
curl http://localhost:8000/api/posts?type=information
```
**Expected:**
```json
{
  "success": true,
  "count": X,
  "filter": "information",
  "data": [...]
}
```

### Test 3.4: Filter Incident Posts
```bash
curl http://localhost:8000/api/posts?type=incident
```
**Expected:**
```json
{
  "success": true,
  "count": Y,
  "filter": "incident",
  "data": [...]
}
```

### Test 3.5: Get Single Post
```bash
curl http://localhost:8000/api/posts/1
```
**Expected:**
```json
{
  "success": true,
  "data": {
    "id": 1,
    "source_url": "...",
    "content": "...",
    ...
  }
}
```

### Test 3.6: Invalid Post ID
```bash
curl http://localhost:8000/api/posts/99999
```
**Expected:**
```json
{
  "success": false,
  "message": "Post not found"
}
```

### Test 3.7: Statistics Endpoint
```bash
curl http://localhost:8000/api/posts/stats
```
**Expected:**
```json
{
  "success": true,
  "data": {
    "total": 10,
    "information": 6,
    "incident": 4,
    "latest_post": "...",
    "oldest_post": "..."
  }
}
```

### Test 3.8: CORS Headers
```bash
curl -I http://localhost:8000/api/posts
```
**Expected:** Headers include `Access-Control-Allow-Origin: *`

## 4. React Frontend Tests

### Test 4.1: Page Loads
Open browser to `http://localhost:5173`
**Expected:** 
- Page loads without errors
- Purple gradient background visible
- Header shows "Ethiopian Political Posts"

### Test 4.2: Posts Display
**Expected:**
- Posts appear in grid layout
- Each card shows:
  - Page name
  - Classification badge (colored)
  - Date
  - Content preview
  - Media (if available)

### Test 4.3: Filter - All Posts
1. Click "All Posts" button
**Expected:**
- Button becomes active (colored)
- All posts display
- Count shows total posts

### Test 4.4: Filter - Information
1. Click "Information" button
**Expected:**
- Button becomes active
- Only blue-badged posts show
- Count updates correctly

### Test 4.5: Filter - Incidents
1. Click "Incidents" button
**Expected:**
- Button becomes active
- Only red-badged posts show
- Count updates correctly

### Test 4.6: Modal - Open
1. Click any post card
**Expected:**
- Modal opens
- Background dims
- Full post details visible
- All fields populated

### Test 4.7: Modal - Close Methods
Try each method:
1. Click X button → Modal closes
2. Click outside modal → Modal closes
3. Press ESC key → Modal closes
**Expected:** All methods work

### Test 4.8: Modal - Content
**Expected modal shows:**
- Full content (not truncated)
- Source page name
- Formatted date
- Classification badge
- Original URL link
- Full-size media (if available)

### Test 4.9: Responsive Design
1. Resize browser window
**Expected:**
- Layout adjusts smoothly
- Cards resize appropriately
- Mobile view shows single column
- No horizontal scrolling

### Test 4.10: Amharic Text
**Expected:**
- Amharic characters display correctly
- No question marks or boxes
- Text is readable

### Test 4.11: Loading State
1. Refresh page
**Expected:**
- Loading spinner shows briefly
- "Loading posts..." message
- Then posts appear

### Test 4.12: Error Handling
1. Stop Laravel API (php artisan serve)
2. Refresh React page
**Expected:**
- Error message displays
- Message mentions API connection
- Instructions to start server

### Test 4.13: Empty State
(Only if no posts in database)
**Expected:**
- Empty state message
- Icon and helpful text
- No errors in console

## 5. Integration Tests

### Test 5.1: End-to-End Data Flow
```bash
# 1. Add new post via Python
cd python-scraper
python -c "
from database import Database
db = Database()
db.insert_post({
    'source_url': 'https://test.com/unique123',
    'content': 'Test post content የምርጫ',
    'media_url': None,
    'page_name': 'Test Page',
    'post_date': '2024-01-30 12:00:00',
    'classification': 'information'
})
db.disconnect()
"

# 2. Verify in API
curl http://localhost:8000/api/posts | grep "Test post content"

# 3. Check in frontend
# Refresh browser and look for new post
```
**Expected:** Post appears in all layers

### Test 5.2: Classification Consistency
1. Python classifies a post as "incident"
2. Check in database
3. Check in API response
4. Check badge color in frontend
**Expected:** All show "incident"

### Test 5.3: Filtering Accuracy
1. Count information posts in database
2. Filter "Information" in frontend
3. Compare counts
**Expected:** Counts match

### Test 5.4: Duplicate Prevention
```bash
cd python-scraper
# Run twice
python scraper.py
python scraper.py
```
**Expected:** Second run skips all as duplicates

## 6. Performance Tests

### Test 6.1: API Response Time
```bash
time curl http://localhost:8000/api/posts > /dev/null
```
**Expected:** < 500ms

### Test 6.2: Database Query Speed
```bash
mysql -u ethio_user -p ethio_pass_2024 ethiopian_posts -e "
EXPLAIN SELECT * FROM posts WHERE classification = 'information' ORDER BY post_date DESC;"
```
**Expected:** Uses index

### Test 6.3: Frontend Load Time
Open browser dev tools → Network tab → Refresh
**Expected:** 
- Initial load < 2 seconds
- API call < 500ms

## 7. Security Tests

### Test 7.1: SQL Injection Prevention
```bash
curl "http://localhost:8000/api/posts?type=information'; DROP TABLE posts; --"
```
**Expected:** No error, returns filtered results or empty array

### Test 7.2: XSS Protection
Add post with script tag, view in frontend
**Expected:** Script doesn't execute, displays as text

### Test 7.3: CORS Configuration
```bash
curl -H "Origin: http://evil.com" http://localhost:8000/api/posts
```
**Expected:** CORS headers allow (dev mode)

## 8. Error Handling Tests

### Test 8.1: Database Down
1. Stop MySQL
2. Try to run scraper
**Expected:** Error message, graceful failure

### Test 8.2: Invalid API Request
```bash
curl http://localhost:8000/api/invalid-endpoint
```
**Expected:** 404 error

### Test 8.3: Malformed Data
Try to insert post with missing required field
**Expected:** Error caught and logged

## Test Results Summary

Use this checklist:

### Database Tests
- [ ] Connection works
- [ ] Data integrity verified
- [ ] UTF-8 support confirmed
- [ ] Unique constraints enforced

### Python Scraper Tests
- [ ] Modules import successfully
- [ ] Classifier accuracy verified
- [ ] Database operations work
- [ ] Duplicate prevention works
- [ ] Full scraper run successful

### Laravel API Tests
- [ ] Health check passes
- [ ] All posts endpoint works
- [ ] Information filter works
- [ ] Incident filter works
- [ ] Single post retrieval works
- [ ] Invalid ID handled correctly
- [ ] Statistics endpoint works
- [ ] CORS headers present

### React Frontend Tests
- [ ] Page loads correctly
- [ ] Posts display properly
- [ ] All filter works
- [ ] Information filter works
- [ ] Incident filter works
- [ ] Modal opens correctly
- [ ] Modal closes all ways
- [ ] Modal content complete
- [ ] Responsive design works
- [ ] Amharic text displays
- [ ] Loading state works
- [ ] Error handling works

### Integration Tests
- [ ] End-to-end data flow works
- [ ] Classification consistency verified
- [ ] Filtering accuracy confirmed
- [ ] Duplicate prevention tested

### Performance Tests
- [ ] API response time acceptable
- [ ] Database queries optimized
- [ ] Frontend load time good

### Security Tests
- [ ] SQL injection prevented
- [ ] XSS protection works
- [ ] CORS configured

### Error Handling Tests
- [ ] Database down handled
- [ ] Invalid requests handled
- [ ] Malformed data handled

## Final Verification

Run all three components simultaneously and verify:
1. ✅ Can add posts via Python
2. ✅ Posts appear in API
3. ✅ Posts display in frontend
4. ✅ Filters work correctly
5. ✅ Modal shows full details
6. ✅ No console errors
7. ✅ Responsive design works
8. ✅ Amharic text correct

## Automated Test Script

```bash
#!/bin/bash
echo "Running system tests..."

# Test database
echo "✓ Testing database..."
mysql -u ethio_user -p ethio_pass_2024 ethiopian_posts -e "SELECT COUNT(*) FROM posts;" > /dev/null
if [ $? -eq 0 ]; then echo "  ✓ Database OK"; else echo "  ✗ Database FAIL"; fi

# Test API
echo "✓ Testing API..."
curl -s http://localhost:8000/api/health | grep -q "ok"
if [ $? -eq 0 ]; then echo "  ✓ API OK"; else echo "  ✗ API FAIL"; fi

# Test frontend
echo "✓ Testing Frontend..."
curl -s http://localhost:5173 | grep -q "root"
if [ $? -eq 0 ]; then echo "  ✓ Frontend OK"; else echo "  ✗ Frontend FAIL"; fi

echo "Testing complete!"
```

## Troubleshooting Failed Tests

If tests fail, check:
1. All services running
2. Database credentials correct
3. Port not in use
4. Dependencies installed
5. Environment files configured

**For detailed debugging, check:**
- Laravel logs: `laravel-api/storage/logs/laravel.log`
- Browser console
- MySQL error logs
- Python error output
