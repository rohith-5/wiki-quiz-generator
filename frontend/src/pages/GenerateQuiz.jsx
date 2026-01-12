import React, { useState } from 'react';
import { quizAPI } from '../services/api';
import QuizDisplay from '../components/QuizDisplay';

function GenerateQuiz() {
  const [url, setUrl] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [quiz, setQuiz] = useState(null);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setQuiz(null);

    if (!url.trim()) {
      setError('Please enter a Wikipedia URL');
      return;
    }

    // Basic URL validation
    if (!url.includes('wikipedia.org/wiki/')) {
      setError('Please enter a valid Wikipedia article URL');
      return;
    }

    setLoading(true);

    try {
      const data = await quizAPI.generateQuiz(url);
      setQuiz(data);
      setUrl(''); // Clear input
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to generate quiz. Please try again.');
      console.error('Error generating quiz:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="generate-quiz-page">
      {/* URL Input Section */}
      <div className="url-input-section">
        <h2>Generate Quiz from Wikipedia</h2>
        <p style={{ color: 'var(--text-secondary)', marginBottom: '1rem' }}>
          Enter a Wikipedia article URL to generate an AI-powered quiz
        </p>

        <form onSubmit={handleSubmit} className="url-input-form">
          <input
            type="text"
            className="url-input"
            placeholder="https://en.wikipedia.org/wiki/Alan_Turing"
            value={url}
            onChange={(e) => setUrl(e.target.value)}
            disabled={loading}
          />
          <button
            type="submit"
            className="btn btn-primary"
            disabled={loading}
          >
            {loading ? 'Generating...' : '🚀 Generate Quiz'}
          </button>
        </form>

        {error && (
          <div className="error-message" style={{ marginTop: '1rem' }}>
            ⚠️ {error}
          </div>
        )}
      </div>

      {/* Loading State */}
      {loading && (
        <div className="loading-container">
          <div className="spinner"></div>
          <p className="loading-text">
            Scraping Wikipedia and generating quiz questions... This may take 30-60 seconds.
          </p>
        </div>
      )}

      {/* Quiz Display */}
      {quiz && !loading && (
        <QuizDisplay quiz={quiz} />
      )}

      {/* Sample URLs */}
      {!quiz && !loading && (
        <div className="card" style={{ marginTop: '2rem' }}>
          <h3 style={{ marginBottom: '1rem' }}>Try These Examples:</h3>
          <ul style={{ listStyle: 'none', padding: 0 }}>
            {[
              'https://en.wikipedia.org/wiki/Alan_Turing',
              'https://en.wikipedia.org/wiki/World_War_II',
              'https://en.wikipedia.org/wiki/Artificial_intelligence',
              'https://en.wikipedia.org/wiki/Albert_Einstein',
              'https://en.wikipedia.org/wiki/Python_(programming_language)'
            ].map((sampleUrl, idx) => (
              <li key={idx} style={{ marginBottom: '0.5rem' }}>
                <button
                  onClick={() => setUrl(sampleUrl)}
                  style={{
                    background: 'transparent',
                    color: 'var(--primary-color)',
                    padding: '0.5rem',
                    textAlign: 'left',
                    width: '100%',
                    borderRadius: '0.25rem'
                  }}
                >
                  {sampleUrl}
                </button>
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}

export default GenerateQuiz;
