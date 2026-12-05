# Code Doctor AI

A Flask web application (plus CLI) powered by Gemini to analyze, debug, and review code across multiple languages.

## Run Locally

1. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd CodeDoctor
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the project root (you can copy `.env.example`) and add your Gemini API key:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

4. Start the web app:
   ```bash
   python app.py
   ```
   Open http://localhost:5000 in your browser.

   *(Optional)* To run the terminal version instead:
   ```bash
   python main.py
   ```

## Deploy Online (So Anyone Can Use It via a Link)

GitHub only hosts source code (GitHub Pages cannot run a Python/Flask backend or protect your API key). To make the website publicly usable by anyone:

1. Push this repository to GitHub (make sure `.env` is **not** committed — `.gitignore` excludes it automatically).
2. Create a free Web Service on a Python host such as **Render** or **Railway** and connect your GitHub repository.
3. Configure the deployment:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
   - **Environment Variable:** Add `GEMINI_API_KEY` with your Gemini API key.
4. Once deployed, share the generated public URL (`https://...`) with anyone.
