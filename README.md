# Interview starter (Python + FastAPI)

## Setup (one time)
```
python -m venv .venv
# Windows:  .venv\Scripts\activate
# Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## Run
```
uvicorn app.main:app --reload
```
Swagger UI (click-to-test): http://localhost:8000/docs

## Test with curl
```
curl -X POST localhost:8000/items -H "Content-Type: application/json" -d '{"name":"Pen","quantity":10,"price":2.5}'
curl localhost:8000/items/1
```
Or open `requests.http` in VS Code (REST Client extension) / IntelliJ and click "Send Request".

## Structure
| File | Layer | Rule |
|---|---|---|
| app/routes.py | HTTP | parse request, call service, return response |
| app/service.py | Business rules | all validation/edge cases, raise errors |
| app/repository.py | Storage | in-memory dict, no rules |
| app/models.py | Data | request/response/domain shapes |
| app/errors.py | Errors | exceptions -> JSON + status codes |
| app/main.py | Wiring | logging + handlers + routes |

## Status codes
400 bad input · 404 not found · 409 duplicate/conflict · 422 business rule broken · 500 unexpected
