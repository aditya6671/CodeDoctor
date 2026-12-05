# Code Doctor AI 🩺

**An AI-powered code analysis and debugging assistant built with Python, Flask, and Google Gemini.**

Code Doctor AI helps developers understand, debug, and improve their code through AI-powered analysis. It supports multiple programming languages and provides an interactive web interface as well as a command-line interface.

The goal is to make code analysis more accessible by helping developers identify potential issues, understand errors, review code quality, and explore possible improvements.

## Features

- **AI Code Analysis:** Analyse code snippets using Google Gemini.
- **Bug Detection:** Identify potential bugs and programming errors.
- **Code Review:** Get suggestions for improving code quality and readability.
- **Multi-Language Support:** Analyse code across multiple programming languages.
- **Web Interface:** Use the Flask-powered interface directly from a browser.
- **CLI Support:** Analyse code through the terminal.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Flask | Backend web framework |
| Google Gemini API | AI-powered code analysis |
| HTML, CSS, JavaScript | Frontend interface |

## Project Structure

```text
CodeDoctor/
│
├── app.py
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Getting Started

Follow these steps to run Code Doctor AI locally.

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd CodeDoctor
```

Replace the repository URL with your actual GitHub repository URL.

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure the Gemini API Key

Create a `.env` file in the root directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Get your API key from [Google AI Studio](https://aistudio.google.com/).

### 4. Run the Web Application

```bash
python app.py
```

Open your browser and visit:

```text
http://localhost:5000
```

### 5. Run the CLI Version (Optional)

```bash
python main.py
```

## Deploy Online

Want to make Code Doctor AI accessible to everyone through a public website?

You can deploy it using a Python hosting platform such as **Render**.

### Deployment using Render

1. Push your project to GitHub.
2. Visit [Render](https://render.com/).
3. Create a new **Web Service**.
4. Connect your Code Doctor AI GitHub repository.
5. Configure the following settings:

| Setting | Value |
|---|---|
| Runtime | Python 3 |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `gunicorn app:app` |

6. Open the Environment Variables section.
7. Add the following variable:

```env
GEMINI_API_KEY=your_actual_gemini_api_key
```

8. Deploy your application.

After a successful deployment, Render will provide a public URL.

**Anyone with this link will be able to access your Code Doctor AI web application.**

## Security & Privacy

- Never upload your `.env` file or expose your Gemini API key on GitHub.
- Store API credentials as environment variables.
- Avoid submitting passwords, API keys, private credentials, or confidential source code.
- Public access can consume your Gemini API quota. Consider implementing request limits and monitoring usage.

## Important Note

Code Doctor AI provides AI-generated debugging and code review suggestions. Its recommendations may not always be correct, so review and test suggested changes before using them in production.

## Future Improvements

- Support for additional programming languages.
- More detailed debugging reports.
- Advanced code quality analysis.
- Improved error explanations and recommendations.

## Author

**Aditya Prasad**

B.Tech Computer Science & Engineering

---

**Code Doctor AI — Making Code Analysis Smarter with AI.**
