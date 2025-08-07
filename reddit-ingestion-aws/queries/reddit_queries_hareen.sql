
-- 1. Total Comments per Subreddit
SELECT subreddit, COUNT(*) AS total_comments
FROM reddit_ingestion_hareen_2025
GROUP BY subreddit
ORDER BY total_comments DESC
LIMIT 10;

-- 2. Top 10 Users by Number of Comments
SELECT author, COUNT(*) AS comment_count
FROM reddit_ingestion_hareen_2025
GROUP BY author
ORDER BY comment_count DESC
LIMIT 10;

-- 3. Most Active Hours
SELECT date_format(from_unixtime(created_utc), '%H') AS hour, COUNT(*) AS comment_count
FROM reddit_ingestion_hareen_2025
GROUP BY hour
ORDER BY comment_count DESC;

-- 4. Daily Comment Count Trend
SELECT date(from_unixtime(created_utc)) AS date, COUNT(*) AS comment_count
FROM reddit_ingestion_hareen_2025
GROUP BY date
ORDER BY date ASC;

-- 5. Top Comments by Score
SELECT id, author, score, body
FROM reddit_ingestion_hareen_2025
ORDER BY score DESC
LIMIT 10;
