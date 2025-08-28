# n8n Examples

This folder contains ready-to-run n8n workflows and a simple `docker-compose.yml` to start n8n locally.

## Quick start (Docker)
```bash
cd n8n
docker compose up -d
# n8n will be available at http://localhost:5678
```

## Import workflows
- In the n8n UI, go to: Import from file
- Select any JSON in `n8n/workflows/`

## Contents
- `docker-compose.yml`: local n8n setup
- `workflows/`: 10 workflow JSONs (HTTP Request, Cron, Webhook, Slack, GitHub, Airtable, Notion, OpenAI, Google Sheets, Email)
