-- Ethiopian Political Posts Database Schema
-- MySQL 8.0+

CREATE DATABASE IF NOT EXISTS ethiopian_posts CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE ethiopian_posts;

-- Posts table
CREATE TABLE IF NOT EXISTS posts (
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    source_url VARCHAR(500) NOT NULL UNIQUE,
    content TEXT NOT NULL,
    media_url VARCHAR(500) NULL,
    page_name VARCHAR(255) NOT NULL,
    post_date DATETIME NOT NULL,
    classification ENUM('information', 'incident') NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_classification (classification),
    INDEX idx_post_date (post_date)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Sample data for testing
INSERT INTO posts (source_url, content, media_url, page_name, post_date, classification) VALUES
('https://facebook.com/sample/post1', 'የምርጫ ቦርድ ስለ መራጮች ምዝገባ አስፈላጊ መረጃ አሰራጭቷል። The election board has released important information about voter registration.', 'https://example.com/image1.jpg', 'Ethiopian Election Board', '2024-01-15 10:30:00', 'information'),
('https://facebook.com/sample/post2', 'በአዲስ አበባ በርካታ የፖለቲካ ፓርቲዎች የምርጫ ዘመቻ ጀምረዋል። Several political parties have started their election campaigns in Addis Ababa.', NULL, 'Ethiopian News Network', '2024-01-16 14:20:00', 'information'),
('https://facebook.com/sample/post3', 'በደቡብ ክልል በተካሄደው የምርጫ ክርክር ወቅት ግጭት ተፈጥሯል። Conflict erupted during an election debate in the Southern Region.', 'https://example.com/image3.jpg', 'Local News Reporter', '2024-01-17 16:45:00', 'incident'),
('https://facebook.com/sample/post4', 'Opposition parties raise concerns about election transparency and fair access to media coverage.', NULL, 'Democratic Watch Ethiopia', '2024-01-18 09:15:00', 'incident'),
('https://facebook.com/sample/post5', 'የተቃዋሚ ፓርቲዎች ስለምርጫው ግልጽነት ስጋታቸውን አስታውቀዋል። New voter education programs launched in rural areas to ensure informed participation.', 'https://example.com/image5.jpg', 'Civic Education Initiative', '2024-01-19 11:00:00', 'information');

-- Verification queries
SELECT 'Total posts:' AS info, COUNT(*) AS count FROM posts;
SELECT 'Information posts:' AS info, COUNT(*) AS count FROM posts WHERE classification = 'information';
SELECT 'Incident posts:' AS info, COUNT(*) AS count FROM posts WHERE classification = 'incident';
