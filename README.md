# 🎬 MovieFinder - AI-Powered Discovery

MovieFinder is a full-stack movie recommendation platform that uses Machine Learning to provide personalized cinematic suggestions. Built with React, Flask, and Scikit-Learn, it delivers fast search, aligned cast/crew/financial metadata, and instant recommendations across 4,800 TMDb films.

## 🌟 Live Demo
- **Frontend (Vercel):** https://moviefinder-ai.vercel.app/
- **API Backend (Render):** https://moviefinder-api-frjf.onrender.com
- **Health Check:** https://moviefinder-api-frjf.onrender.com/health

## 🧠 Machine Learning Model (Unsupervised Learning)
The recommendation engine uses **Content-Based Filtering**:
- **Feature Extraction:** Combines plot overview, genres, keywords, top cast, and director from the TMDb 5000 dataset (`tmdb_5000_movies.csv` and `tmdb_5000_credits.csv`) into a single aligned, deduplicated DataFrame (`4,800` unique films).
- **Vectorization:** Converts combined metadata tokens into a sparse matrix using `CountVectorizer(max_features=5000, stop_words="english")`.
- **Similarity Metric:** Computes **Cosine Similarity** on-the-fly against the sparse matrix for each request, returning the 5 closest matches with a fraction of the RAM required by a precomputed ~185 MB similarity matrix.

## ✨ Core Features
- **AI Recommendation Engine:** Instant top-5 content-based movie recommendations.
- **Intelligent Search:** Real-time autocomplete dropdown across the entire 4,800-movie catalog.
- **Rich Movie Details:** Overview, rating, runtime, release date, budget, revenue, genres, cast, and director credits.
- **Quick Watch & Trailer Links:** One-click links to search the title on Netflix and watch official trailers on YouTube.
- **Persistent Search State:** Keeps your last query and recommendation results when navigating back from a movie details page.
- **SPA Routing & Error Handling:** Graceful empty/error states, null-safe metadata formatting, and Vercel/Netlify SPA rewrites for direct `/movie/:id` refreshes.

## 🛠️ Tech Stack
- **Frontend:** React.js (Vite), Tailwind CSS, Lucide Icons, React Router DOM, Axios
- **ML Backend API:** Python (Flask, Flask-CORS, Gunicorn)
- **Optional Proxy Server:** Node.js (Express, Axios, CORS)
- **Machine Learning:** Pandas, Scikit-Learn
- **Deployment:** Vercel (Frontend) | Render (Backend) | cron-job.org (Keep-alive health monitoring)

## 📁 Project Structure
```text
├── ML-model/      # Flask API + in-memory content-based recommendation engine
├── server/        # Optional Express proxy server for local MERN-style setup
└── client/        # React + Vite frontend
```

## 🚀 Local Setup

### 1. Clone the Repository
```bash
git clone https://github.com/ManishYadav7982/Movie-Recommendation-main-project.git
cd Movie-Recommendation-main-project
```

### 2. ML Backend (`ML-model`)
```bash
cd ML-model
pip install -r requirements.txt
python app.py
```
Runs on `http://127.0.0.1:5001` (serves both `/api/*` and legacy `/movies`, `/recommend`, `/movie/<id>` routes).

### 3. Optional Express Proxy (`server`)
```bash
cd server
npm install
npm start
```
Runs on `http://127.0.0.1:5000` (set `ML_SERVER_URL=http://127.0.0.1:5001` in `server/.env`).

### 4. Frontend (`client`)
```bash
cd client
npm install
npm run dev
```
Set `VITE_API_URL` in `client/.env`:
- `http://127.0.0.1:5001` (direct to Flask), or
- `http://127.0.0.1:5000` (via the Express proxy).

## ⚙️ Deployment Configuration
**Frontend (`client` on Vercel):**
```env
VITE_API_URL=https://moviefinder-api-frjf.onrender.com
```

**Backend (`ML-model` on Render):**
- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app --bind 0.0.0.0:$PORT --workers 1 --threads 2 --timeout 120`
```env
CORS_ORIGINS=https://moviefinder-ai.vercel.app
```

## 👨‍💻 Author
**Manish Yadav** | AI Full Stack Developer
