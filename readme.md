# GenAIHackathon

Small web application that uses an AI-backed recommender to provide skills assessments and personalized learning / career advice.

## Features
- Web UI for skills assessment and profile viewing.
- AI integration to generate personalized recommendations.
- Lightweight Python backend with HTML templates and static assets.

## Quickstart (Windows)

1. Clone / open the repository in VS Code (project path shown in this repo).

2. Create and activate a virtual environment:
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # PowerShell
# or
.venv\Scripts\activate.bat   # cmd.exe
```

3. Install dependencies:
```powershell
pip install -r requirements.txt
```

4. Configure environment
- Copy `.env.example` to `.env` (if present) or create a `.env` file in the project root.
- Add required API keys and settings, for example:
```
OPENAI_API_KEY=your_api_key_here
FLASK_ENV=development
```
(See `utils/ai_client.py` for exact environment variables required by this project.)

5. Run the app:
```powershell
python app.py
```
Open the URL printed in the console (commonly http://127.0.0.1:5000).

## Project layout
- app.py — application entrypoint and HTTP routes
- requirements.txt — Python dependencies
- .env — environment variables (not committed)
- templates/ — Jinja2 HTML templates (index, results, advice, profile, etc.)
- static/ — CSS and JavaScript assets
- utils/ai_client.py — AI client integration
- utils/recommender.py — recommendation and scoring logic
- genaiEnv/ — environment snapshot (optional)

## How it works (overview)
1. User interacts with the frontend (templates/).
2. Requests hit routes in `app.py`.
3. The recommender logic in `utils/recommender.py` calls `utils/ai_client.py` to get AI-generated advice.
4. Results are rendered to the user via templates.

## Development notes
- Modify prompts and inference logic in `utils/ai_client.py` and `utils/recommender.py`.
- Update UI in `templates/` and `static/`.
- Use VS Code integrated terminal and debugger for iterative development.

## Troubleshooting
- If dependencies fail to install, ensure pip and Python versions are compatible (Python 3.8+ recommended).
- Check `.env` is loaded and keys are correct.
- View server output in the terminal or VS Code Output panel for errors.

## License
Specify a license for your project or add a LICENSE file. If no license is present, the code is proprietary.

## Contact
Open issues or create pull requests in this repository for improvements or bug reports.

