import ast
import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from flask import Flask, jsonify, request
from flask_cors import CORS
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
MOVIES_CSV = Path(os.getenv("MOVIES_CSV_PATH", BASE_DIR / "tmdb_5000_movies.csv"))
CREDITS_CSV = Path(os.getenv("CREDITS_CSV_PATH", BASE_DIR / "tmdb_5000_credits.csv"))


def _safe_names(text, limit=None):
    try:
        items = ast.literal_eval(text)
    except (ValueError, SyntaxError):
        return []
    names = [item["name"] for item in items if isinstance(item, dict) and "name" in item]
    return names[:limit] if limit is not None else names


def _fetch_directors(text):
    try:
        items = ast.literal_eval(text)
    except (ValueError, SyntaxError):
        return []
    return [
        item["name"]
        for item in items
        if isinstance(item, dict) and item.get("job") == "Director" and "name" in item
    ]


def _collapse(names):
    return [name.replace(" ", "") for name in names]


def _load_data():
    movies_raw = pd.read_csv(MOVIES_CSV)
    credits_raw = pd.read_csv(CREDITS_CSV)

    # Keep all metadata in a single aligned DataFrame so row index matches both
    # the feature matrix and /movie/<id> lookups.
    merged = movies_raw.merge(credits_raw, on="title", suffixes=("", "_credits"))
    merged = merged[
        [
            "movie_id",
            "title",
            "overview",
            "genres",
            "keywords",
            "cast",
            "crew",
            "release_date",
            "runtime",
            "vote_average",
            "budget",
            "revenue",
        ]
    ].copy()

    # Only drop rows missing fields required for content-based matching.
    merged = merged.dropna(subset=["overview", "genres", "keywords", "cast", "crew"])
    merged = merged.drop_duplicates(subset=["movie_id"]).reset_index(drop=True)

    merged["genres_list"] = merged["genres"].apply(_safe_names)
    merged["keywords_list"] = merged["keywords"].apply(_safe_names)
    merged["cast_list"] = merged["cast"].apply(lambda x: _safe_names(x, limit=5))
    merged["crew_list"] = merged["crew"].apply(_fetch_directors)

    tags = (
        merged["overview"].astype(str).apply(str.split)
        + merged["genres_list"].apply(_collapse)
        + merged["keywords_list"].apply(_collapse)
        + merged["cast_list"].apply(lambda x: _collapse(x[:3]))
        + merged["crew_list"].apply(_collapse)
    )
    tags_text = tags.apply(lambda tokens: " ".join(tokens))

    # Sparse CountVectorizer matrix uses only a few MB of RAM instead of a ~185 MB pickle.
    vectorizer = CountVectorizer(max_features=5000, stop_words="english")
    feature_matrix = vectorizer.fit_transform(tags_text)

    title_to_index = {}
    for idx, title in enumerate(merged["title"]):
        key = str(title).strip().lower()
        title_to_index.setdefault(key, idx)

    return merged, feature_matrix, title_to_index


movies_df, feature_matrix, title_to_index = _load_data()
movie_titles = movies_df["title"].tolist()

app = Flask(__name__)

# Support comma-separated CORS_ORIGINS in production (defaults to "*" for easy setup).
raw_origins = os.getenv("CORS_ORIGINS", "*").strip()
origins = "*" if raw_origins == "*" else [o.strip() for o in raw_origins.split(",") if o.strip()]
CORS(app, origins=origins)


def _clean_str(value):
    return None if pd.isna(value) else str(value)


def _clean_int(value):
    return None if pd.isna(value) else int(value)


def _clean_float(value):
    return None if pd.isna(value) else float(value)


@app.route("/", methods=["GET"])
@app.route("/health", methods=["GET"])
@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "movies_loaded": len(movies_df)})


@app.route("/recommend", methods=["POST"])
@app.route("/api/recommend", methods=["POST"])
def recommend():
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not isinstance(data.get("movie"), str):
        return jsonify({"error": "Request body must include a 'movie' string"}), 400

    query = data["movie"].strip().lower()
    if not query:
        return jsonify([])

    idx = title_to_index.get(query)
    if idx is None:
        return jsonify([])

    scores = cosine_similarity(feature_matrix[idx], feature_matrix).ravel()
    top_indices = scores.argsort()[::-1]

    recommendations = []
    for candidate_idx in top_indices:
        if candidate_idx == idx:
            continue
        recommendations.append(
            {
                "id": int(candidate_idx),
                "title": movie_titles[candidate_idx],
            }
        )
        if len(recommendations) == 5:
            break

    return jsonify(recommendations)


@app.route("/movies", methods=["GET"])
@app.route("/api/movies", methods=["GET"])
def get_movies():
    return jsonify(movie_titles)


@app.route("/movie/<int:movie_index>", methods=["GET"])
@app.route("/api/movie/<int:movie_index>", methods=["GET"])
def movie_details(movie_index):
    if movie_index < 0 or movie_index >= len(movies_df):
        return jsonify({"error": "Movie not found"}), 404

    row = movies_df.iloc[movie_index]
    return jsonify(
        {
            "id": int(movie_index),
            "movie_id": _clean_int(row["movie_id"]),
            "title": _clean_str(row["title"]),
            "overview": _clean_str(row["overview"]),
            "release_date": _clean_str(row["release_date"]),
            "runtime": _clean_int(row["runtime"]),
            "vote_average": _clean_float(row["vote_average"]),
            "budget": _clean_int(row["budget"]),
            "revenue": _clean_int(row["revenue"]),
            "genres": row["genres_list"],
            "cast": row["cast_list"],
            "crew": row["crew_list"],
        }
    )


if __name__ == "__main__":
    port = int(os.getenv("PORT") or os.getenv("ML_PORT", 5001))
    host = os.getenv("ML_HOST", "0.0.0.0")
    debug = os.getenv("FLASK_DEBUG", "false").lower() == "true"
    app.run(host=host, port=port, debug=debug)
