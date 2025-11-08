# Temp Mail API - FastAPI Backend

A FastAPI backend implementation for the Temp Mail API service, providing endpoints for managing temporary email addresses and messages.

## Features

- **Domain Management**: List available email domains (all, active, inactive)
- **Mailbox Management**: Create, rotate, rename, and delete temporary email mailboxes
- **Message Management**: List, retrieve, and delete messages
- **Attachment Support**: Download attachments from messages
- **Async Operations**: Fully asynchronous implementation for better performance
- **Type Safety**: Full type hints and Pydantic validation
- **Auto Documentation**: Interactive API docs at `/docs` and `/redoc`

## Installation

1. Clone the repository:
```bash
cd "Temp Mail API"
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

## Docker

Pull the Docker image:

```bash
docker pull jericko134/tempmailapi:latest
```

## Configuration

Create a `.env` file in the root directory (optional):

```env
API_KEY=your_tempmail_api_key_here
TEMPMail_API_BASE_URL=https://tempmailapi.com/api
```

If no API key is provided, the service will work without authentication (if the API allows it).

## Running the Application

Start the development server:

```bash
uvicorn app.main:app --reload
```

The API will be available at:
- API: `http://127.0.0.1:8000`
- Interactive Docs: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## API Endpoints

### Domains

- `GET /api/domains/{domain_type}` - List available domains
  - `domain_type`: `all`, `active`, or `inactive`

### Emails

- `POST /api/emails` - Create a random mailbox
- `POST /api/emails/{email}` - Create a custom mailbox
- `POST /api/emails/{email}/rotate` - Rotate a mailbox
- `POST /api/emails/{email}/rename` - Rename a mailbox
- `DELETE /api/emails/{email}` - Delete a mailbox

### Messages

- `GET /api/messages/{email}` - List all messages for a mailbox
- `GET /api/messages/{email}/{message_id}` - Get a specific message
- `DELETE /api/messages/{email}/{message_id}` - Delete a message

### Attachments

- `GET /api/messages/{email}/{message_id}/attachments/{attachment_id}` - Download an attachment

## Example Usage

### Create a Random Mailbox

```bash
curl -X POST "http://127.0.0.1:8000/api/emails"
```

Response:
```json
{
  "email": "random123@tempmail.com",
  "token": "optional_token"
}
```

### List Messages

```bash
curl "http://127.0.0.1:8000/api/messages/random123@tempmail.com"
```

### Get a Message

```bash
curl "http://127.0.0.1:8000/api/messages/random123@tempmail.com/message_id_123"
```

## Project Structure

```
.
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application entry point
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py           # Configuration settings
│   │   └── exceptions.py        # Custom exceptions
│   ├── models/
│   │   ├── __init__.py
│   │   └── schemas.py           # Pydantic models
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── domains.py           # Domain endpoints
│   │   ├── emails.py            # Email/mailbox endpoints
│   │   ├── messages.py          # Message endpoints
│   │   └── attachments.py       # Attachment endpoints
│   └── services/
│       ├── __init__.py
│       └── tempmail_client.py   # HTTP client for tempmailapi.com
├── requirements.txt
├── README.md
└── .env                         # Environment variables (optional)
```

## Development

The codebase follows FastAPI best practices:
- Async/await for all I/O operations
- Pydantic models for request/response validation
- Dependency injection for services
- Proper error handling with custom exceptions
- Type hints throughout

## License

MIT

