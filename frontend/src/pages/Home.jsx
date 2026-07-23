import React, { useState } from 'react';
import { Link } from 'react-router-dom';
import { FaSearch, FaMusic, FaChevronLeft, FaChevronRight } from 'react-icons/fa';
import './Home.css';

function Home() {
  const [searchQuery, setSearchQuery] = useState('');
  const [searchResults, setSearchResults] = useState([
    { id: 1, title: 'Blinding Lights', artist: 'The Weeknd', album: 'After Hours', year: 2019 },
    { id: 2, title: 'Shape of You', artist: 'Ed Sheeran', album: '÷', year: 2017 },
    { id: 3, title: 'Anti-Hero', artist: 'Taylor Swift', album: 'Midnights', year: 2022 },
    { id: 4, title: 'As It Was', artist: 'Harry Styles', album: 'Harry\'s House', year: 2022 },
    { id: 5, title: 'Heat Waves', artist: 'Glass Animals', album: 'Dreamland', year: 2020 },
    { id: 6, title: 'Levitating', artist: 'Dua Lipa', album: 'Future Nostalgia', year: 2020 },
    { id: 7, title: 'Dance the Night', artist: 'Dua Lipa', album: 'Barbie', year: 2023 },
    { id: 8, title: 'Flowers', artist: 'Miley Cyrus', album: 'Endless Summer Vacation', year: 2023 },
  ]);
  const [loading, setLoading] = useState(false);
  const [currentPage, setCurrentPage] = useState(1);
  const [sortBy, setSortBy] = useState('title'); // title, artist, year
  const itemsPerPage = 6;

  const handleSearch = (e) => {
    e.preventDefault();
    setLoading(true);
    setCurrentPage(1);
    // Simulate API call
    setTimeout(() => {
      const filtered = searchResults.filter(
        (song) =>
          song.title.toLowerCase().includes(searchQuery.toLowerCase()) ||
          song.artist.toLowerCase().includes(searchQuery.toLowerCase())
      );
      setSearchResults(filtered.length > 0 ? filtered : searchResults);
      setLoading(false);
    }, 500);
  };

  const handleSort = (field) => {
    setSortBy(field);
    const sorted = [...searchResults].sort((a, b) => {
      if (field === 'title' || field === 'artist') {
        return a[field].localeCompare(b[field]);
      } else if (field === 'year') {
        return a[field] - b[field];
      }
      return 0;
    });
    setSearchResults(sorted);
    setCurrentPage(1);
  };

  // Pagination
  const totalPages = Math.ceil(searchResults.length / itemsPerPage);
  const startIndex = (currentPage - 1) * itemsPerPage;
  const endIndex = startIndex + itemsPerPage;
  const currentSongs = searchResults.slice(startIndex, endIndex);

  const goToPage = (page) => {
    if (page >= 1 && page <= totalPages) {
      setCurrentPage(page);
    }
  };

  const renderPageButtons = () => {
    const buttons = [];
    for (let i = 1; i <= totalPages; i++) {
      buttons.push(
        <button
          key={i}
          className={`page-button ${i === currentPage ? 'active' : ''}`}
          onClick={() => goToPage(i)}
        >
          {i}
        </button>
      );
    }
    return buttons;
  };

  return (
    <div className="home-container">
      <div className="home-header">
        <h1>🎵 Music Mania</h1>
        <p>Find your favorite songs, artists, and discover new music</p>
        <Link to="/admin" className="admin-link">Admin Panel</Link>
      </div>

      {/* Search Bar */}
      <div className="search-section">
        <form onSubmit={handleSearch} className="search-form">
          <div className="search-input-wrapper">
            <FaSearch className="search-icon" />
            <input
              type="text"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              placeholder="Search songs, artists, albums..."
              className="search-input"
            />
          </div>
          <button type="submit" className="search-button">Search</button>
        </form>
      </div>

      {/* Sort Controls */}
      <div className="sort-controls">
        <label>Sort by:</label>
        <div className="sort-buttons">
          <button
            className={`sort-btn ${sortBy === 'title' ? 'active' : ''}`}
            onClick={() => handleSort('title')}
          >
            📝 Title
          </button>
          <button
            className={`sort-btn ${sortBy === 'artist' ? 'active' : ''}`}
            onClick={() => handleSort('artist')}
          >
            🎤 Artist
          </button>
          <button
            className={`sort-btn ${sortBy === 'year' ? 'active' : ''}`}
            onClick={() => handleSort('year')}
          >
            📅 Year
          </button>
        </div>
      </div>

      {loading && <div className="loading">🔄 Loading...</div>}

      {/* Search Results */}
      <div className="results-container">
        {currentSongs.length === 0 && !loading ? (
          <p className="no-results">😢 No songs found. Try another search!</p>
        ) : (
          <div className="songs-grid">
            {currentSongs.map((song) => (
              <div key={song.id} className="song-card">
                <div className="song-card-header">
                  <FaMusic className="song-icon" />
                </div>
                <div className="song-card-content">
                  <h3 className="song-title">{song.title}</h3>
                  <p className="song-artist">🎤 {song.artist}</p>
                  <p className="song-album">💿 {song.album}</p>
                  <p className="song-year">📅 {song.year}</p>
                </div>
                <button className="play-button">▶️ Play</button>
              </div>
            ))}
          </div>
        )}
      </div>

      {/* Pagination */}
      {totalPages > 1 && (
        <div className="pagination-section">
          <div className="pagination-info">
            Page {currentPage} of {totalPages} | Total: {searchResults.length} songs
          </div>
          <div className="pagination-controls">
            <button
              className="pagination-nav-btn"
              onClick={() => goToPage(currentPage - 1)}
              disabled={currentPage === 1}
            >
              <FaChevronLeft /> Previous
            </button>

            <div className="page-buttons">
              {renderPageButtons()}
            </div>

            <button
              className="pagination-nav-btn"
              onClick={() => goToPage(currentPage + 1)}
              disabled={currentPage === totalPages}
            >
              Next <FaChevronRight />
            </button>
          </div>
        </div>
      )}
    </div>
  );
}

export default Home;