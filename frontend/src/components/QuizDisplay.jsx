import React, { useState } from 'react';
import QuestionCard from './QuestionCard';

function QuizDisplay({ quiz, onClose }) {
  const [quizMode, setQuizMode] = useState(false);
  const [showAnswers, setShowAnswers] = useState(false);
  const [userAnswers, setUserAnswers] = useState({});
  const [score, setScore] = useState(null);

  const handleStartQuiz = () => {
    setQuizMode(true);
    setShowAnswers(false);
    setUserAnswers({});
    setScore(null);
  };

  const handleAnswerSelect = (questionId, answer) => {
    setUserAnswers(prev => ({
      ...prev,
      [questionId]: answer
    }));
  };

  const handleSubmitQuiz = () => {
    let correct = 0;
    quiz.quiz.forEach(question => {
      if (userAnswers[question.id] === question.answer) {
        correct++;
      }
    });
    setScore(correct);
    setShowAnswers(true);
  };

  const handleViewAnswers = () => {
    setQuizMode(false);
    setShowAnswers(false);
    setUserAnswers({});
    setScore(null);
  };

  return (
    <div className="quiz-display">
      {/* Quiz Header */}
      <div className="quiz-header">
        <h2>{quiz.title}</h2>
        {quiz.summary && <p className="quiz-summary">{quiz.summary}</p>}

        {/* Quiz Controls */}
        <div className="quiz-controls">
          {!quizMode ? (
            <>
              <button className="btn btn-primary" onClick={handleStartQuiz}>
                🎯 Take Quiz
              </button>
              {onClose && (
                <button className="btn btn-outline" onClick={onClose}>
                  Close
                </button>
              )}
            </>
          ) : (
            <>
              {!showAnswers ? (
                <button
                  className="btn btn-secondary"
                  onClick={handleSubmitQuiz}
                  disabled={Object.keys(userAnswers).length < quiz.quiz.length}
                >
                  Submit Quiz
                </button>
              ) : (
                <div className="score-display">
                  🎉 Score: {score} / {quiz.quiz.length} ({Math.round((score / quiz.quiz.length) * 100)}%)
                </div>
              )}
              <button className="btn btn-outline" onClick={handleViewAnswers}>
                View All Answers
              </button>
            </>
          )}
        </div>

        {/* Meta Information */}
        <div className="quiz-meta">
          {quiz.key_entities && (
            <>
              {quiz.key_entities.people && quiz.key_entities.people.length > 0 && (
                <div className="meta-section">
                  <h4>👤 Key People</h4>
                  <div className="meta-tags">
                    {quiz.key_entities.people.slice(0, 5).map((person, idx) => (
                      <span key={idx} className="tag">{person}</span>
                    ))}
                  </div>
                </div>
              )}

              {quiz.key_entities.organizations && quiz.key_entities.organizations.length > 0 && (
                <div className="meta-section">
                  <h4>🏢 Organizations</h4>
                  <div className="meta-tags">
                    {quiz.key_entities.organizations.slice(0, 5).map((org, idx) => (
                      <span key={idx} className="tag">{org}</span>
                    ))}
                  </div>
                </div>
              )}

              {quiz.key_entities.locations && quiz.key_entities.locations.length > 0 && (
                <div className="meta-section">
                  <h4>📍 Locations</h4>
                  <div className="meta-tags">
                    {quiz.key_entities.locations.slice(0, 5).map((loc, idx) => (
                      <span key={idx} className="tag">{loc}</span>
                    ))}
                  </div>
                </div>
              )}
            </>
          )}

          {quiz.sections && quiz.sections.length > 0 && (
            <div className="meta-section">
              <h4>📑 Sections</h4>
              <div className="meta-tags">
                {quiz.sections.slice(0, 6).map((section, idx) => (
                  <span key={idx} className="tag">{section}</span>
                ))}
              </div>
            </div>
          )}
        </div>
      </div>

      {/* Questions */}
      <div className="questions-section">
        <h3>Questions ({quiz.quiz.length})</h3>
        {quiz.quiz.map((question, index) => (
          <QuestionCard
            key={question.id}
            question={question}
            index={index}
            quizMode={quizMode}
            onAnswerSelect={handleAnswerSelect}
            userAnswer={userAnswers[question.id]}
            showAnswer={showAnswers}
          />
        ))}
      </div>

      {/* Related Topics */}
      {quiz.related_topics && quiz.related_topics.length > 0 && (
        <div className="related-topics">
          <h3>🔗 Related Topics for Further Reading</h3>
          <div className="topics-grid">
            {quiz.related_topics.map((topic, idx) => (
              <a
                key={idx}
                href={`https://en.wikipedia.org/wiki/${topic.replace(/ /g, '_')}`}
                target="_blank"
                rel="noopener noreferrer"
                className="topic-link"
              >
                {topic}
              </a>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}

export default QuizDisplay;
