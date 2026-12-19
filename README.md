# 🎬 MovieFinder - AI-Powered Discovery

MovieFinder is a high-performance, full-stack movie recommendation platform that uses Machine Learning to provide personalized cinematic suggestions. Designed with a premium aesthetic, it offers a seamless experience for searching, exploring metadata, and finding your next favorite movie.

## 🌟 Live Demo
- **Frontend**: [Your App Name (Netlify/Vercel)](#) *(Add link here)*
- **API Backend**: [Your API Name (Render/Heroku)](#) *(Add link here)*

## 🧠 Machine Learning Model (Unsupervised Learning)
The core recommendation engine relies on **Unsupervised Learning**, specifically a **Content-Based Filtering** approach.
- **Feature Extraction:** Analyzes textual metadata (genres, keywords, cast, crew, and plot overviews) from the TMDb 5000 Movies dataset.
- **Vectorization:** Converts natural language data into numerical vectors using `CountVectorizer`.
- **Similarity Metric:** Calculates the **Cosine Similarity** distance between high-dimensional movie vectors to instantly find and suggest the 5 closest matches without relying on pre-labeled target data.

## ✨ Core Features
- **AI Recommendation Engine**: Intelligent matching using content-based filtering.
- **Intelligent Search**: Real-time filtering with a persistent dropdown toggle for quick database access.
- **Deep Metadata**: View comprehensive movie details including Budget, Revenue, Runtime, and Vote Average.
- **Cast & Crew**: Detailed production and acting credits for over 5,000 films.
- **In-App Trailer Modal**: Watch official YouTube trailers directly in a blur-overlay modal.
- **Direct "Watch" Integration**: One-click deep-linking to search for the title on Netflix.
- **Persistent Search Results**: Intelligent routing that remembers your 5-10 recommended matches even after viewing details.

## 🛠️ Tech Stack
- **Frontend**: React.js (Vite), Tailwind CSS, Lucide Icons, React Router DOM.
- **Backend API**: Python (Flask), Flask-CORS.
- **Machine Learning**: Pandas, Scikit-Learn.
- **Deployment**: Vercel/Netlify (Frontend) | Render/Railway (Backend).

## 🚀 Local Setup

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/moviefinder.git
cd moviefinder
```

### 2. Backend Setup (Flask + ML)
```bash
cd server
pip install -r requirements.txt
python app.py
```

### 3. Frontend Setup (React)
```bash
cd client
npm install
npm run dev
```

## ⚙️ Deployment Configuration
To run this project in a live environment, the following configurations were implemented:

**Environment Variables (.env)**
Ensure the frontend points to your deployed backend API:
```env
VITE_API_URL=https://your-api-name.onrender.com
```

**CORS Policy (Python)**
The Flask backend is configured to accept requests from the deployed frontend:
```python
CORS(app, origins=["https://your-app-name.netlify.app"])
```

## 👨‍💻 Author
**Manish Yadav** | AI Full Stack Developer
