# Kid Friendly Addition Web App

This repository contains a very simple web application aimed at kids. It lets a user type two numbers, press a button, and instantly see the sum displayed on the page.

## How It Works

- **Frontend (`index.html`)** – A minimal HTML page with two number inputs, a button, and a tiny JavaScript function that sends the numbers to the backend via a `fetch` POST request.
- **Backend (`app.py`)** – A Flask server exposing two routes:
  1. `/` – Serves the `index.html` file.
  2. `/add` – Accepts a JSON payload `{ "x": <num>, "y": <num> }`, uses the `add` function (taken from the provided code snippet) to compute the sum, and returns `{ "result": <sum> }`.
- **Provided Code Snippet** – The original snippet (`print("Hello, World!")`, `def add(x,y): return x+y`, and a test print) is kept inside `app.py` as comments and demonstration prints, showcasing how the function works before the server starts.
- **Dependencies** – Only Flask is required, listed in `requirements.txt`.

## Running the Application

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
2. **Start the Flask server**
   ```bash
   python app.py
   ```
   The server will run on `http://127.0.0.1:5000/` by default.
3. **Open your browser** and navigate to the above address. Enter two numbers, click **Add**, and watch the result appear.

## Files Overview

- `index.html` – The kid‑friendly UI.
- `app.py` – Flask backend with the integrated code snippet.
- `requirements.txt` – Lists the Python package(s) needed.
- `README.md` – This documentation.

Enjoy experimenting with numbers!
