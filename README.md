# 🦁 Animal Findings Data Pipeline

An end-to-end AI data engineering pipeline that collects wildlife observations from the iNaturalist API, downloads images, generates deep learning embeddings using PyTorch, stores embeddings in PostgreSQL, and performs image similarity search.

---

# 📌 Project Overview

This project builds an AI-ready wildlife dataset from the iNaturalist API.

The pipeline currently performs:

- Fetching wildlife observations
- Extracting structured observation metadata
- Storing observations in PostgreSQL
- Extracting image metadata
- Downloading wildlife images asynchronously
- Generating image embeddings using a PyTorch vision model
- Storing embeddings inside PostgreSQL
- Visualizing embeddings
- Performing image similarity search using SQL

The project serves as the foundation for future Computer Vision, Retrieval Systems, and AI-powered wildlife search applications.

---

# 🏗️ Pipeline Architecture

```
iNaturalist API
        │
        ▼
 Async HTTP Client
        │
        ▼
Observation Extractor
        │
        ▼
 Observation Repository
        │
        ▼
 PostgreSQL
        │
        ▼
 Image Extractor
        │
        ▼
 Image Repository
        │
        ▼
 Image Downloader
        │
        ▼
 Local Image Storage
        │
        ▼
 PyTorch Embedding Generator
        │
        ▼
 Image Embeddings
        │
        ▼
 PostgreSQL
        │
        ▼
 SQL Similarity Search
        │
        ▼
 Embedding Visualization
```

---

# ✅ Features

## Observation Pipeline

- Async API requests
- Pagination support
- Observation extraction
- PostgreSQL storage

---

## Image Pipeline

- Extract image metadata
- Download images asynchronously
- Store download status
- Track image paths

---

## Embedding Pipeline

- Generate embeddings using PyTorch
- Feature extraction from downloaded images
- Normalize embeddings
- Store embeddings in PostgreSQL

---

## Similarity Search

- SQL-based similarity search
- Retrieve similar wildlife images
- Embedding comparison

---

## Visualization

- Visualize embeddings
- Cluster similar animal images
- Analyze embedding distributions

---

# Current Workflow

### Step 1

Fetch observations

```bash
python main.py
```

---

### Step 2

Extract image metadata

```bash
python img_main.py
```

---

### Step 3

Download images

```bash
python image_store.py
```

---

### Step 4

Generate embeddings

```bash
python gen_emb.py
```

---

### Step 5

Visualize embeddings

```bash
python visualize_embeddings.py
```

---

### Step 6

Similarity Search

```bash
python test_similarity.py
```

---

# Current Project Status

## Completed ✅

- Observation extraction
- Image metadata extraction
- PostgreSQL database integration
- Image downloading
- Local image storage
- PyTorch embedding generation
- Embedding storage in PostgreSQL
- Embedding visualization
- SQL similarity search
- Modular project architecture
- Logging
- Async API requests

---

# Database Tables

- observations
- images
- image_embeddings
- image_quality

---

# Future Improvements

## Computer Vision

- CLIP embeddings
- DINOv2 embeddings
- Image captioning

---

## Search

- pgvector integration
- FAISS
- Qdrant
- Semantic search

---

## Backend

- FastAPI REST APIs
- Image upload endpoint
- Similarity search endpoint

---

## Deployment

- Docker
- Docker Compose
- Airflow scheduling
- AWS S3 storage
- CI/CD pipeline

---

# Technologies

- Python
- PostgreSQL
- psycopg
- asyncio
- aiohttp
- Pillow
- PyTorch
- torchvision
- NumPy
- SQL

---

# Current Project Progress

```
✔ Observation Extraction

✔ Image Extraction

✔ Image Downloading

✔ Image Storage

✔ PyTorch Embedding Generation

✔ Embedding Storage in PostgreSQL

✔ Embedding Visualization

✔ SQL Similarity Search

⬜ FastAPI APIs

⬜ pgvector

⬜ CLIP Embeddings

⬜ DINOv2

⬜ Docker

⬜ Airflow
```
