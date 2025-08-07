# producer.py
# ----------------------
# Ingest Reddit comments and send to Kafka topic

import praw
from confluent_kafka import Producer
import json
import time

# Reddit API credentials
reddit = praw.Reddit(
    client_id='YOUR_CLIENT_ID',
    client_secret='YOUR_CLIENT_SECRET',
    user_agent='reddit-kafka-ingestion-script'
)

# Kafka configuration
conf = {
    'bootstrap.servers': 'YOUR_KAFKA_BOOTSTRAP_SERVER',
    'security.protocol': 'SASL_SSL',
    'sasl.mechanisms': 'PLAIN',
    'sasl.username': 'YOUR_CONFLUENT_USERNAME',
    'sasl.password': 'YOUR_CONFLUENT_PASSWORD'
}
producer = Producer(conf)

def delivery_report(err, msg):
    if err is not None:
        print(f"Delivery failed: {err}")
    else:
        print(f"Message delivered to {msg.topic()} [{msg.partition()}]")

subreddit = reddit.subreddit("technology")
print("Streaming Reddit comments...")

for comment in subreddit.stream.comments(skip_existing=True):
    data = {
        'id': comment.id,
        'subreddit': comment.subreddit.display_name,
        'author': str(comment.author),
        'body': comment.body,
        'created_utc': comment.created_utc,
        'permalink': f"https://reddit.com{comment.permalink}"
    }
    producer.produce('reddit_comments', key=comment.id, value=json.dumps(data), callback=delivery_report)
    producer.poll(0)
    time.sleep(0.5)  # Control ingestion rate   