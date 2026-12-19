import { Routes, Route } from "react-router-dom";
import { useState, useEffect } from "react";
import axios from "axios";
import Home from "./views/Home";
import MovieDetails from "./components/MovieDetails";
import { API_BASE_URL } from "./api";

export default function App() {
  const [allMovies, setAllMovies] = useState([]);
  const [searchData, setSearchData] = useState({
    results: [],
    lastQuery: "",
    hasSearched: false
  });

  useEffect(() => {
    axios.get(`${API_BASE_URL}/api/movies`)
      .then(res => {
        if (Array.isArray(res.data)) {
          setAllMovies(res.data);
        }
      })
      .catch(() => { });
  }, []);

  return (
    <Routes>
      <Route path="/" element={<Home searchData={searchData} setSearchData={setSearchData} allMovies={allMovies} />} />
      <Route path="/movie/:id" element={<MovieDetails />} />
    </Routes>
  );
}