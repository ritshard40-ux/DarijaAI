# 🇲🇦 DarijaAI

**An open-source AI assistant focused on Arabic and Moroccan Darija.**

DarijaAI is a beginner-friendly Streamlit web app powered by the Anthropic Claude API. It supports conversational help, learning explanations, translation, and writing assistance.

> DarijaAI is an independent community project and is not an official Anthropic product.

## Features

- Chat in Moroccan Darija, Modern Standard Arabic, English, or French.
- Switch between general chat, learning, translation, and writing modes.
- Simple responsive interface that works in a mobile browser.
- API key is entered privately at runtime and is not stored in the repository.
- Conversation history is kept in the current Streamlit session.

## Requirements

- Python 3.10 or later
- An Anthropic API account and API key
- Internet connection

**Important:** A Claude consumer subscription and Anthropic API usage are separate products. API calls may require separate billing and may incur costs.

## Run locally

1. Install Python.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Create and activate a virtual environment (recommended):

   ```bash
   python -m venv .venv
   ```

   Windows:

   ```bash
   .venv\Scripts\activate
   ```

   macOS / Linux:

   ```bash
   source .venv/bin/activate
   ```

5. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Start the app:

   ```bash
   streamlit run app.py
   ```

7. Open the local address shown in the terminal (usually `http://localhost:8501`).
8. Paste your Anthropic API key into the password field in the sidebar.

## Configuration

The app uses these environment variables:

- `ANTHROPIC_API_KEY` — optional default API key.
- `ANTHROPIC_MODEL` — model name available to your API account. The default can be changed in the sidebar.

You can also enter the API key in the app sidebar. Do not paste API keys into source files, screenshots, issues, or public commits.

## Deploy

You can deploy the app on Streamlit Community Cloud or another Python hosting provider. Add `ANTHROPIC_API_KEY` as a secret in the hosting provider's settings. Never put the real key in GitHub.

## Roadmap

- [ ] Add a welcome page with example prompts.
- [ ] Add export of conversations.
- [ ] Add optional local-model support.
- [ ] Add tests for prompt and configuration handling.
- [ ] Improve accessibility and mobile layout.
- [ ] Invite community members to contribute dialect examples.

## Contributing

Contributions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).

## Acknowledgements

Built with [Streamlit](https://streamlit.io/) and the [Anthropic Python SDK](https://github.com/anthropics/anthropic-sdk-python).
