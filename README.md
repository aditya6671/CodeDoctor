# **𝘾̲𝙤̲𝙙̲𝙚̲ 𝘿̲𝙤̲𝙘̲𝙩̲𝙤̲𝙧̲ 𝘼̲𝙄̲ 🩺**:->

**An AI-powered code analysis and debugging assistant built with Python, Flask, and Google Gemini.**

Code Doctor AI is an AI-powered code analysis and debugging platform that helps developers identify errors, understand code logic, and improve code quality. It supports multiple programming languages and provides AI-generated explanations and suggestions for better code.

The project offers two interfaces:
- **Web Interface:** Analyze and debug code through an interactive web application.
- **CLI:** Perform code analysis directly from the terminal.

Built to make debugging simpler and help developers write cleaner, more reliable code.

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
- 
  <img width="1522" height="777" alt="Screenshot 2026-12-05 135843" src="https://github.com/user-attachments/assets/d32a244e-e60e-4a34-bf1b-fbb177b9c573" />
  <img width="1418" height="757" alt="Screenshot 2026-12-05 140101" src="https://github.com/user-attachments/assets/e3a39f6f-e179-45ff-b63d-5e1370dc303e" />
  <img width="1461" height="777" alt="Screenshot 2026-12-05 140145" src="https://github.com/user-attachments/assets/dd9d65f9-3b92-4c28-b391-0fce39bcadcd" />
  <img width="1312" height="762" alt="Screenshot 2026-12-05 143552" src="https://github.com/user-attachments/assets/396a7438-5264-411e-bcc7-862da0070e3b" />

---

**Code Doctor AI — Making Code Analysis Smarter with AI.**
