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

Open http://127.0.0.1:8000. Trace R1 at depth 4; switch to R2 for a different dependency path. The intended persistent graph file is data/impact.rl.

## Validation
The source is a prototype. The [Relate integration test passed on GitHub Actions](https://github.com/samertall/impacttrace-relate/actions/runs/46624355528) on December 1, 2026, exercising persistence and change-impact traversal. Browser smoke testing also returned HTTP 200 for the two sample impact queries. The demo export workflow is separate. No production deployment or benchmark claim is made.

## AI disclosure
ChatGPT assisted with ideation, source, design, documentation and submission preparation. Promotional artwork is AI-generated. No runtime generative AI is used.

## Reference
https://relatedb.ai/docs/get-started/python/
