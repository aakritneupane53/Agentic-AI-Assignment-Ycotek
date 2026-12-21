# Retail agent

A chat that answers managers' questions about a retail chain's sales in plain English. Claude finds
the tables it needs, writes and runs read-only SQL on the warehouse, and answers from the rows.
Questions are guarded on the way in, every query is checked before it runs, and customers' personal
data is masked before Claude sees it.

## Start it

You need Docker, [just](https://just.systems/man/en/packages.html) and an Anthropic API key (or a
Claude Code OAuth token).

```bash
cp .env.example .env     # fill in one of the two credentials and delete the other line
just start               # builds the app, loads the warehouse once, serves the chat
```

Then open http://localhost:8501. The first start builds the image and loads the seeded warehouse,
which takes a few minutes; later starts take seconds. `just stop` stops everything; the warehouse
keeps its data. After changing `.env`, run `just stop` and `just start`.

## Use it from the command line

With `just start` running:

```bash
just ask "What was ABV in Q3 2026?"                             # one question, in a chat of its own
just check 4                                                    # score one day's check questions
just check all                                                  # days 3 to 9, with the scorecard
docker compose exec app python -m tests.test_guards             # guards and sessions; needs no Claude
```

`DEMO.md` is a short conversation that shows everything the agent does.

## How it is put together

- `agent/run_agent.py` is the one way in. The chat, the checks and `just ask` all go through it, so no
  path skips a guard or the mask.
- `agent/tools.py` holds the warehouse tools Claude calls (`describe_table`, `sample_values`,
  `run_query`, `ask_user`), served by an MCP server inside the app.
- `agent/guards.py` holds the question guard, the SQL guard, masking and the decision log.
- `agent/session.py` saves each chat's session, private to its owner.
- `agent/db.py` reads the warehouse through a read-only role, with a row cap and a time limit.
- `agent/prompts.py` holds the system prompt and the report writer's brief.
- `app/` is the chat page and the `Answer` it draws. Don't edit it.
- `docs/` holds the query rules and metric definitions Claude reads.
- `checks/` holds each day's check questions; `playground/` is day 1's small file with bugs.
- `requirements/` and `Implementation-details/` say what each day asked for and how it was built.

The app runs in Docker with the repo mounted, so edits reload by themselves.

## Your own Gold layer

Set `APP_DATABASE_URL` in `.env` to a read-only role on your own warehouse, using
`host.docker.internal` for a database on your machine, then restart. `WAREHOUSE_ADMIN_URL=… just
customers` adds loyalty customers to it; it replaces any existing `gold.dim_customer`.
