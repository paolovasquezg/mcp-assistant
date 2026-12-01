# MCP assistant

MCP assistant for personal tasks and manners

## Requirements

Have the following requirements:

- Docker installed, open and running
- Google Calendar API enabled
- Google Service Account created

Have docker installed, open and running

## Files

Have the following files in the root:

- `google-account.json`: the Google service account key
- `.env`:
    ```
    GOOGLE_EMAIL=<email>
    ```

## Google Calendar

Share your calendar with the service account's `client_email`: 

- From `google-account.json` 
- With **Make changes to events** permission

## Execute

```bash
docker build -t mcp-assistant .
docker run -p 8000:8000 --name mcp-assistant mcp-assistant
```

## Agent connection

Connect it to an agent, for example claude code via:

```bash
claude mcp add --transport http mcp-assistant http://localhost:8000/mcp
```

## Assistance

The assistant supports:

- **Google Calendar event management** ([`app/events`](app/events))
