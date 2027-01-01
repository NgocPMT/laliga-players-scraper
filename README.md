# LaLiga Players Scraper

A small tool that collects LaLiga player data and serves it through a local web app backed by a database.

## Disclaimer & Data Usage

- This project is unofficial and is **not** affiliated with, endorsed by, or connected to LaLiga.
- It is for personal, educational, and learning use only.
- **No LaLiga API URLs or keys are included in this repository.** This repo only contains the code structure. You must provide your own endpoints and key locally in a `.env` file.

## What You Need

- Python 3.15+
- [uv](https://docs.astral.sh/uv/)
- Docker (for the local database)
- Your own LaLiga API endpoints and subscription key

## Quick Setup

1. Copy the example environment file and fill in your values:

   ```bash
   cp .env.example .env
   ```

   Your `.env` file expects:
   - `DATABASE_URL` — connection string for the local database
   - `LALIGA_TEAMS_ENDPOINT` — your teams endpoint (use `<subscription-key>` as the placeholder for your key)
   - `LALIGA_PLAYERS_ENDPOINT_TEMPLATE` — your players endpoint (use `<team-slug>` and `<subscription-key>` as placeholders)
   - `LALIGA_SUBSCRIPTION_KEY` — your own key

2. Start the database:

   ```bash
   docker compose up -d
   ```

3. Install dependencies:

   ```bash
   uv sync
   ```

4. Create the database tables:

   ```bash
   uv run alembic upgrade head
   ```

5. Start the web app:

   ```bash
   make dev
   ```

## Running the Scraper

From the `scraper` folder:

```bash
cd scraper
uv run scrapy crawl players -O players.json
```

## Health Checks

- App status: `GET /`
- Database status: `GET /ready`

## Useful Makefike commands
- Lint: `make lint, make lint-fix`
- Format: `make format-check, make format`
- Typecheck: `make typecheck`
- Run all checks at once: `make check`
- Run project in watch mode: `make dev`
