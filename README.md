# MCP assistant

MCP assistant for personal tasks and manners

## Requirements

Have the following requirements:

- Docker installed, open and running
- Google Calendar API enabled
- Google Service Account created
- Google account App Password enabled

## Files

Have the following files in the root:

- `google-account.json`: the Google service account key
- `.env`:
    ```
    GOOGLE_EMAIL=<email>
    CLIENT_ID=<client id>
    CLIENT_SECRET=<client secret>
    GIT_USER=<GitHub username>
    MCP_KEY=<key>
    GMAIL_PASS=<pass>
    ```

## Google Calendar

Share your calendar with the service account's `client_email`: 

- From `google-account.json` 
- With **Make changes to events** permission


## Google Gmail

Create an [App Password](https://myaccount.google.com/apppasswords):

- Requires **2-Step Verification** enabled on the Google account

## Execute

```bash
docker build -t mcp-assistant .
docker run -p 8000:8000 --name mcp-assistant mcp-assistant
```

## Agent connection

Connect it to an agent, for example claude code via:

```bash
claude mcp add --transport http mcp-assistant http://localhost:8000/mcp --header "mcp-key: <key>"
```

Then run `/mcp` in claude code and authenticate with GitHub

### Remove server

```bash
claude mcp remove mcp-assistant
```

## GitHub OAuth

Create a [GitHub OAuth App](https://github.com/settings/developers) with:

- Homepage URL: `http://localhost:8000`
- Authorization callback URL: `http://localhost:8000/auth/callback`

## Assistance

The assistant supports:

- **Google Calendar event management** ([`app/events`](app/events))

- **Google Gmail search and read** ([`app/mail`](app/mail))
