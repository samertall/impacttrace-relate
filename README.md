# ImpactTrace — Connected Product Decisions

Trace a product change into downstream requirements, screens, services, controls, tests and release gates. Prototype prepared for Relate by Neo4j Hackathon.

## Architecture
Python standard-library HTTP server, embedded Relate Python client, parameterized Cypher, bounded breadth-first traversal, and responsive HTML/CSS/JS. A synthetic FinTech wallet graph contains 15 artifacts and 19 relationships. No real customer data or external AI service.

## Run locally
Use a Python version and operating system supported by relate-db.

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python app.py
```

Open http://127.0.0.1:8000. Trace R1 at depth 4; switch to R2 for a different dependency path. The persistent graph store is `data/impact.rl`.

## How it uses Relate

ImpactTrace uses Relate's single-file persistent storage mode to keep product dependencies, impact relationships, and traceability data in one portable embedded graph database. This supports local-first execution, reproducible demonstrations, simplified distribution, and persistent graph access without requiring an external database server.

The included synthetic graph can be opened directly with the Relate Python client. `app.py` seeds it idempotently and uses parameterized Cypher queries with bounded breadth-first traversal.

## Validation
The source is a prototype. The [Relate integration test passed on GitHub Actions](https://github.com/samertall/impacttrace-relate/actions/runs/46624355528) on December 1, 2026, exercising persistence and change-impact traversal. Browser smoke testing also returned HTTP 200 for the two sample impact queries. The [live demo capture passed](https://github.com/samertall/impacttrace-relate/actions/runs/46625854453). [Watch the public demo](https://www.youtube.com/watch?v=hEV_yC1pMZE). No production deployment or benchmark claim is made.

## AI disclosure
ChatGPT assisted with ideation, source, design, documentation and submission preparation. Promotional artwork is AI-generated. No runtime generative AI is used.

## Reference
https://relatedb.ai/docs/get-started/python/
