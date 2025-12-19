# ML Inference Backend (FastAPI + PostgreSQL + PyTorch)

This project is an end-to-end machine learning inference backend built using FastAPI, PostgreSQL, and PyTorch.
It demonstrates a realistic ML system where data is ingested, stored, and later used for inference, with authentication and containerized deployment.

The focus is on **system design**, not just model training.

---

## High-level Architecture

The system is split into three clear stages:

1. **Offline training**

   * Data is cleaned and loaded into PostgreSQL.
   * A PyTorch model is trained in a notebook.
   * Model weights and normalization statistics are saved as artifacts.

2. **Online inference**

   * A FastAPI service loads the trained model and normalization artifacts.
   * Incoming feature data is stored in a feature store table.
   * Predictions are generated on demand using the stored features.

3. **Infrastructure**

   * PostgreSQL is used as the source of truth.
   * Authentication is handled using JWT.
   * The entire backend runs inside Docker.

---

## Tech Stack

* FastAPI (API framework)
* PostgreSQL (database)
* SQLAlchemy 2.0 (ORM)
* Pydantic v2 (request/response validation)
* PyTorch (model inference)
* JWT (authentication)
* Docker and Docker Compose (deployment)

---

## Project Structure

```
app/
├── main.py
├── deps.py
├── core/
│   ├── config.py
│   └── security.py
├── db/
│   ├── base.py
│   ├── session.py
│   └── models.py
├── schemas/
│   ├── auth.py
│   ├── feature.py
│   └── prediction.py
├── services/
│   └── inference.py
└── api/
    ├── auth.py
    ├── features.py
    └── predict.py
ml/
├── model.py
├── artifacts/
│   ├── model.pt
│   └── norm.pt
└── notebooks/
    └── train.ipynb
etl/
├── config.py
└── load_adult.py
data/
└── raw/
    └── adult.csv
docker-compose.yaml
Dockerfile
requirements.txt
```

---

## Data Flow

1. A user authenticates and receives a JWT token.
2. Feature data is pushed to the backend and stored in PostgreSQL.
3. A prediction request references an entity identifier.
4. The backend:

   * Fetches features from the database
   * Normalizes inputs using saved statistics
   * Runs inference using the trained PyTorch model
   * Stores the prediction for auditing

---

## Configuration

All configuration is environment-driven.

* Local development uses a `.env` file.
* Docker and production rely on environment variables.

Example `.env` (local only):

```
DATABASE_URL=postgresql+psycopg2://user@localhost:5432/ml_platforms
JWT_SECRET=supersecretkey
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

---

## Running with Docker

From the project root:

```bash
docker compose up --build
```

The API will be available at:

```
http://localhost:8000
```

Interactive API documentation:

```
http://localhost:8000/docs
```

---

## API Usage (Minimal Example)

### Register

```
POST /auth/register
```

```json
{
  "email": "test@example.com",
  "password": "password"
}
```

---

### Login

```
POST /auth/login
```

Returns a JWT access token.

---

### Push Features

```
POST /features
Authorization: Bearer <token>
```

```json
{
  "entity_id": "user_1",
  "features": {
    "age": 39,
    "education_num": 13,
    "capital_gain": 2174,
    "capital_loss": 0,
    "hours_per_week": 40
  }
}
```

---

### Predict

```
POST /predict/user_1
Authorization: Bearer <token>
```

Response:

```json
{
  "entity_id": "user_1",
  "probability": 0.33
}
```

---

## Design Decisions

* The training dataset does not include entity identifiers.
  Entity IDs are introduced only at inference time.
* Feature ingestion and prediction are decoupled.
* Models are trained offline and loaded as artifacts.
* Retraining is designed to be asynchronous and manual.
* Authentication is required for all mutating or sensitive endpoints.

---

## Future Improvements

* Automated retraining pipeline
* Feature upsert and versioning
* Model version management
* Monitoring and logging
* Cloud deployment

---

## Purpose

This project is intended to demonstrate:

* Practical backend engineering
* Clean ML system boundaries
* Production-aligned design choices
* Thoughtful trade-offs rather than over-engineering

It is suitable as a learning project or as a portfolio project for backend or ML-adjacent roles.
