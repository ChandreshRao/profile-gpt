# Profile GPT

A generic AI-powered chatbot that answers questions about a person's professional profile using OpenAI's GPT models and Gradio for the web interface.

## Features

- **Modular Architecture**: Clean separation of concerns with dedicated modules for configuration, tools, utilities, and notifications
- **AI-Powered Responses**: Uses OpenAI's GPT models to generate contextual, professional responses
- **Tool Integration**: Supports tool use for recording user details and unknown questions
- **Push Notifications**: Integrates with Pushover for real-time notifications
- **Remote Profile Docs**: Pulls LinkedIn PDF and summary text from direct URLs
- **Web Interface**: User-friendly chat interface powered by Gradio
- **Fully Configurable**: All settings managed via environment variables

## Project Structure

```
.
├── app.py                 # Main application and chat interface
├── config.py             # Centralized configuration from .env
├── tools.py              # AI tool definitions and handlers
├── utils.py              # URL-based content loading utilities
├── notifications.py      # Push notification service
└── .env                  # Environment variables (not in repo)
```

## Setup

### Prerequisites

- Python 3.10+
- OpenAI API key
- `uv` for dependency and virtualenv management (install via `pip install uv` or see https://github.com/astral-sh/uv)
- (Optional) Pushover account for notifications

### Installation (with uv)

1. **Clone and navigate to the project:**
   ```bash
   cd profile-gpt
   ```

2. **Install dependencies and create a virtualenv (managed by uv):**
   ```bash
   uv sync
   ```

3. **Create `.env` file:**
   ```bash
   cp .env.example .env
   ```

4. **Configure environment variables in `.env`:**
   ```env
   # Required
   OPENAI_API_KEY=your_openai_api_key

   # Profile Configuration
   PROFILE_NAME=Your Name

   # Remote document sources (direct URLs)
   LINKEDIN_PDF_URL=https://your-server.com/linkedin.pdf
   SUMMARY_TEXT_URL=https://your-server.com/summary.txt

   # OpenAI Configuration
   OPENAI_MODEL=gpt-4o-mini

   # Pushover Notifications (Optional)
   PUSHOVER_TOKEN=your_pushover_token
   PUSHOVER_USER=your_pushover_user

   # Gradio Configuration (Optional)
   GRADIO_PORT=7860
   GRADIO_SHARE=false
   ```

### Running the Application

```bash
uv run app.py
```

The Gradio interface will be available at `http://localhost:7860`

## Configuration

All configuration is managed through environment variables in the `.env` file. Key settings include:

### Required Settings
- `OPENAI_API_KEY` - Your OpenAI API key for GPT access

### Profile Settings
- `PROFILE_NAME` - The name of the person the chatbot represents
- `LINKEDIN_PDF_URL` - Direct HTTPS URL to the LinkedIn profile PDF
- `SUMMARY_TEXT_URL` - Direct HTTPS URL to the summary text file

### AI Settings
- `OPENAI_MODEL` - OpenAI model to use (default: `gpt-4o-mini`)

### Notifications (Optional)
- `PUSHOVER_TOKEN` - Pushover app token for notifications
- `PUSHOVER_USER` - Pushover user key for notifications

### Web Interface Settings
- `GRADIO_PORT` - Port for Gradio web interface (default: `7860`)
- `GRADIO_SHARE` - Enable Gradio share link (default: `false`)

## Modules

### `config.py`
Centralized configuration management. Loads environment variables with sensible defaults.

```python
from config import Config
print(Config.PROFILE_NAME)
print(Config.OPENAI_MODEL)
```

### `tools.py`
Tool definitions for the AI model. Includes:
- `record_user_details()` - Record user contact information
- `record_unknown_question()` - Log unanswered questions
- `handle_tool_calls()` - Process tool invocations from the AI

### `utils.py`
URL-based content loading utilities:
- `load_pdf_text_from_url()` - Extract text from a remote PDF URL
- `load_text_from_url()` - Load plain text from a remote URL

### `notifications.py`
Push notification service:
- `send_push_notification()` - Send notifications via Pushover

### `app.py`
Main application module with the `ProfileAssistant` class that orchestrates the chatbot experience.

## Usage Examples

### Using as a Library

```python
from app import ProfileAssistant

assistant = ProfileAssistant()
response = assistant.chat("What is your background?", [])
print(response)
```

### Customizing Tools

To add new tools, update `tools.py`:

1. Define the tool function
2. Add it to the `TOOL_FUNCTIONS` dictionary
3. Create a tool definition in OpenAI format
4. Add it to the `TOOLS` list

```python
def my_custom_tool(param: str) -> dict:
    # Implementation
    return {"result": "success"}

TOOL_FUNCTIONS["my_custom_tool"] = my_custom_tool
TOOLS.append({"type": "function", "function": MY_CUSTOM_TOOL_DEFINITION})
```

## Extending the Project

The modular architecture makes it easy to extend:

- **Add new tools**: Modify `tools.py`
- **Change AI behavior**: Update prompts in `ProfileAssistant._generate_system_prompt()`
- **Add new notification services**: Extend `notifications.py`
- **Customize UI**: Modify the Gradio setup in `app.py`

## Troubleshooting

### Missing or Inaccessible URLs
Ensure both `LINKEDIN_PDF_URL` and `SUMMARY_TEXT_URL` are valid, publicly accessible URLs.

### API Errors
Verify your `OPENAI_API_KEY` is valid and has appropriate permissions.

### Notification Issues
Check that `PUSHOVER_TOKEN` and `PUSHOVER_USER` are correctly configured if notifications are not working.

## Dependencies

Dependencies are declared in `pyproject.toml` and managed by `uv`. Install with `uv sync` and run with `uv run ...`. To inspect the dependency graph, use:

```bash
uv tree
```

## License

[Add your license here]

## Contributing

[Add contribution guidelines]
