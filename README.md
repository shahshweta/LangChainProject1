# Product Description Agent (FastAPI + LangGraph)

Flow: basic description -> [features | audience | SEO] in parallel -> marketing
-> polish -> evaluate -> (improve -> evaluate)* -> done.

## Run locally
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # then edit and add your keys
uvicorn app.main:app --reload --port 8000
```

## Run with Docker
```bash
cp .env.example .env
docker compose up --build
```

## Test
```bash
curl -X POST http://localhost:8000/api/v1/product-description \
  -H "Content-Type: application/json" \
  -d '{"product_name": "Smart Water Bottle"}'
```
Swagger UI: http://localhost:8000/docs
