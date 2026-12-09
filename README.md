# SentiStream 🌊

**Real-time social media sentiment and trend analytics pipeline.**

SentiStream reads the live public post stream of [Bluesky](https://bsky.app), pushes it through Apache Kafka, scores the sentiment of every post, stores everything in PostgreSQL, detects trending topics and sudden spikes, and shows it all on an auto-refreshing Streamlit dashboard.

![SentiStream dashboard](docs/dashboard.png)

---

## Why this project

Traditional analytics is batch-based: collect data, process it later, read the report the next day. Social media trends and crises change within seconds. SentiStream processes each post as it arrives, so a sentiment shift or a viral topic is visible within seconds.

Typical use cases: brand monitoring, crisis detection, product-launch feedback, event or election sentiment tracking.

## Features

- **Live ingestion** from the Bluesky Jetstream WebSocket (no API key needed), with automatic reconnection when the connection drops
- **Decoupled pipeline** using Apache Kafka (producer and consumer are independent)
- **Sentiment analysis** with VADER (positive / negative / neutral + compound score)
- **Permanent storage** in PostgreSQL
- **Trending topics** (hashtags and keywords, last 5 minutes)
- **Spike detection**: flags terms that are far above their normal rate
- **Live dashboard** (auto-refresh every 10 seconds): totals, sentiment split, sentiment over time, trending table, spike alert, live feed
- **One-command infrastructure** with Docker Compose (Kafka, Zookeeper, PostgreSQL)

## Architecture

```mermaid
flowchart LR
    A[Bluesky Jetstream<br/>WebSocket] --> B[Producer<br/>Python]
    B --> C[(Apache Kafka<br/>topic: bluesky-posts)]
    C --> D[Consumer<br/>Python + VADER]
    D --> E[(PostgreSQL<br/>table: posts)]
    E --> F[Streamlit Dashboard<br/>+ trending / spike module]
```

| Component | Role |
|---|---|
| Producer | Connects to Jetstream, keeps posts that have text, sends `{text, created_at, langs}` to Kafka |
| Kafka | Buffers the stream, absorbs traffic bursts, decouples ingestion from processing |
| Consumer | Reads from Kafka, computes the sentiment, writes each post to PostgreSQL |
| PostgreSQL | Permanent storage for all processed posts |
| Dashboard | Reads from PostgreSQL and renders live metrics, charts and alerts |

## Tech stack

Python · websockets · Apache Kafka + Zookeeper · kafka-python · PostgreSQL 15 · psycopg2 · VADER (vaderSentiment) · Streamlit · Plotly · pandas · Docker Compose

## Project structure

```
SentiStream/
├── producer/
│   └── bluesky_producer.py    # Jetstream -> Kafka (with auto-reconnect)
├── consumer/
│   └── kafka_consumer.py      # Kafka -> sentiment -> PostgreSQL
├── sentiment/
│   └── analyzer.py            # VADER wrapper (get_sentiment)
├── storage/
│   └── db.py                  # PostgreSQL connection and save_post()
├── dashboard/
│   ├── app.py                 # Streamlit dashboard
│   └── trending.py            # Trending topics + spike detection
├── docker-compose.yml         # Kafka, Zookeeper, PostgreSQL
├── start_infra.bat            # Windows helper: restart containers and wait for Kafka
├── requirements.txt
└── README.md
```
