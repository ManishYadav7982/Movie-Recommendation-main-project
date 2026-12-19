require("dotenv").config();
const express = require("express");
const axios = require("axios");
const cors = require("cors");

const app = express();

const PORT = process.env.PORT || 5000;
const ML_SERVER_URL = (process.env.ML_SERVER_URL || "http://127.0.0.1:5001").replace(/\/+$/, "");

app.use(cors());
app.use(express.json());

const mlClient = axios.create({
  baseURL: ML_SERVER_URL,
  timeout: 60000,
});

function handleMlError(res, error) {
  if (error.response) {
    return res.status(error.response.status).json(error.response.data);
  }
  console.error("ML server error:", error.message);
  return res.status(502).json({ error: "ML server not responding" });
}

app.get("/", (req, res) => {
  res.json({ status: "ok", service: "moviefinder-server" });
});

app.get("/health", (req, res) => {
  res.json({ status: "ok" });
});

app.post("/api/recommend", async (req, res) => {
  try {
    const response = await mlClient.post("/recommend", req.body);
    res.json(response.data);
  } catch (error) {
    handleMlError(res, error);
  }
});

app.get("/api/movies", async (req, res) => {
  try {
    const response = await mlClient.get("/movies");
    res.json(response.data);
  } catch (error) {
    handleMlError(res, error);
  }
});

app.get("/api/movie/:id", async (req, res) => {
  try {
    const { id } = req.params;
    const response = await mlClient.get(`/movie/${encodeURIComponent(id)}`);
    res.json(response.data);
  } catch (error) {
    handleMlError(res, error);
  }
});

app.listen(PORT, "0.0.0.0", () => {
  console.log(`Node server running on port ${PORT} (ML upstream: ${ML_SERVER_URL})`);
});
