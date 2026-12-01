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
The source is a prototype. Live Relate integration has not yet been verified. The CI workflow is intended to run the integration test on GitHub Actions. No production deployment or benchmark claim is made.

## AI disclosure
ChatGPT assisted with ideation, source, design, documentation and submission preparation. Promotional artwork is AI-generated. No runtime generative AI is used.

## Reference
https://relatedb.ai/docs/get-started/python/
