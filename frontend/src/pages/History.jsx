import React, { useState, useEffect } from 'react';
import { quizAPI } from '../services/api';
import QuizDisplay from '../components/QuizDisplay';

function History() {
  const [quizzes, setQuizzes] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [selectedQuiz, setSelectedQuiz] = useState(null);
  const [modalLoading, setModalLoading] = useState(false);

  useEffect(() => {
    fetchQuizzes();
  }, []);

  const fetchQuizzes = async () => {
    try {
      const data = await quizAPI.getAllQuizzes();
      setQuizzes(data);
    } catch (err) {
      setError('Failed to load quiz history');
      console.error('Error fetching quizzes:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleViewDetails = async (quizId) => {
    setModalLoading(true);
    try {
      const data = await quizAPI.getQuizById(quizId);
      setSelectedQuiz(data);
    } catch (err) {
      setError('Failed to load quiz details');
      console.error('Error fetching quiz details:', err);
    } finally {
      setModalLoading(false);
    }
  };

  const handleCloseModal = () => {
    setSelectedQuiz(null);
  };

  const formatDate = (dateString) => {
    const date = new Date(dateString);
    return date.toLocaleString('en-US', {
      year: 'numeric',
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  if (loading) {
    return (
      <div className="loading-container">
        <div className="spinner"></div>
        <p className="loading-text">Loading quiz history...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="error-message">
        ⚠️ {error}
      </div>
    );
  }

  if (quizzes.length === 0) {
    return (
      <div className="empty-state">
        <h3>No Quizzes Yet</h3>
        <p>Generate your first quiz to see it here!</p>
      </div>
    );
  }

  return (
    <div className="history-page">
      <h2 style={{ marginBottom: '1.5rem', fontSize: '1.75rem' }}>
        📚 Quiz History ({quizzes.length})
      </h2>

      <div className="history-table-container">
        <table className="history-table">
          <thead>
            <tr>
              <th style={{ width: '50px' }}>#</th>
              <th>Title</th>
              <th style={{ width: '400px' }}>URL</th>
              <th style={{ width: '120px' }}>Questions</th>
              <th style={{ width: '180px' }}>Created</th>
              <th style={{ width: '100px' }}>Action</th>
            </tr>
          </thead>
          <tbody>
            {quizzes.map((quiz, index) => (
              <tr key={quiz.id}>
                <td>{index + 1}</td>
                <td style={{ fontWeight: 600 }}>{quiz.title}</td>
                <td>
                  <a
                    href={quiz.url}
                    target="_blank"
                    rel="noopener noreferrer"
                    style={{ fontSize: '0.875rem', wordBreak: 'break-all' }}
                  >
                    {quiz.url.length > 50 ? quiz.url.substring(0, 50) + '...' : quiz.url}
                  </a>
                </td>
                <td style={{ textAlign: 'center' }}>{quiz.question_count}</td>
                <td style={{ fontSize: '0.875rem' }}>{formatDate(quiz.created_at)}</td>
                <td>
                  <button
                    className="view-button"
                    onClick={() => handleViewDetails(quiz.id)}
                  >
                    Details
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {/* Modal */}
      {selectedQuiz && (
        <div className="modal-overlay" onClick={handleCloseModal}>
          <div className="modal-content" onClick={(e) => e.stopPropagation()}>
            <div className="modal-header">
              <h2>Quiz Details</h2>
              <button className="close-button" onClick={handleCloseModal}>
                ✕
              </button>
            </div>
            <div className="modal-body">
              {modalLoading ? (
                <div className="loading-container">
                  <div className="spinner"></div>
                </div>
              ) : (
                <QuizDisplay quiz={selectedQuiz} onClose={handleCloseModal} />
              )}
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

export default History;
