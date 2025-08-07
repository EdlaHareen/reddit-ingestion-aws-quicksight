# Reddit Streaming Data Pipeline 🚀

This project demonstrates a real-time data ingestion pipeline that streams Reddit comments into Apache Kafka, processes them with a consumer, stores them in S3, and analyzes them via AWS Athena and QuickSight.

## 📌 Overview

- **Source**: Reddit API (PRAW)
- **Streaming Tool**: Apache Kafka (AWS MSK)
- **Storage**: Amazon S3
- **Query Engine**: AWS Athena
- **Dashboard**: Amazon QuickSight
- **Compute**: EC2 (Producer & Consumer)

---

## 📊 Architecture

reddit-ingestion-aws/architecture/architecture.png

---

## ⚙️ Components

### 🔹 1. Reddit Producer

- Uses `praw` to stream comments from a subreddit.
- Publishes each comment to a Kafka topic.

> **File**: `reddit_producer.py`

### 🔹 2. Kafka Setup (AWS MSK)

- Multi-node Kafka cluster (MSK) configured with TLS.
- Kafka topic: `reddit_stream`

### 🔹 3. Reddit Consumer

- Consumes messages from Kafka.
- Batches every 50 messages and uploads JSON files to S3.

> **File**: `reddit_consumer_s3.py`

### 🔹 4. Amazon S3

- Bucket: `reddit-ingestion-hareen-2025`
- Stores raw JSON files from the consumer.

### 🔹 5. AWS Athena

- External table created using a Glue Data Catalog.
- Format: JSON
- Partitioned by `upload_date` (optional)
- Queries used to extract insights.

> **Queries**: `reddit_queries_hareen.sql`

### 🔹 6. Amazon QuickSight

- Connected to Athena table.
- Dashboard includes:
  - Top Users
  - Total Comments per Subreddit
  - Comments per Minute
  - Word Cloud (Optional)
  - Activity Timeline

---

## 🛠️ How to Run

### Prerequisites

- AWS CLI configured with access
- EC2 instance with:
  - Python 3.8+
  - `praw`, `boto3`, `confluent_kafka`
  - IAM role with S3 & Athena permissions

### 1. Set Up Environment

```bash
python3 -m venv reddit-env
source reddit-env/bin/activate
pip install -r requirements.txt

### 2. Run The producer
python reddit_producer.py

### 3. Run the Consumer
python reddit_consumer_s3.py
