import React, { useState } from 'react';

function QuestionCard({ question, index, quizMode, onAnswerSelect, userAnswer, showAnswer }) {
  const [selectedOption, setSelectedOption] = useState(userAnswer || null);

  const handleOptionClick = (option) => {
    if (quizMode && !showAnswer) {
      setSelectedOption(option);
      onAnswerSelect(question.id, option);
    }
  };

  const getOptionClass = (option) => {
    if (!quizMode) {
      return '';
    }

    if (showAnswer) {
      if (option === question.answer) {
        return 'correct';
      }
      if (option === selectedOption && option !== question.answer) {
        return 'incorrect';
      }
    } else {
      if (option === selectedOption) {
        return 'selected';
      }
    }
    return '';
  };

  return (
    <div className="question-card">
      <div className="question-header">
        <span className="question-number">{index + 1}</span>
        <span className={`difficulty-badge difficulty-${question.difficulty}`}>
          {question.difficulty}
        </span>
      </div>

      <p className="question-text">{question.question}</p>

      {question.section && (
        <p style={{ fontSize: '0.875rem', color: '#6b7280', marginBottom: '1rem' }}>
          📖 Section: {question.section}
        </p>
      )}

      <ul className="options-list">
        {question.options.map((option, idx) => (
          <li
            key={idx}
            className={`option-item ${getOptionClass(option)}`}
            onClick={() => handleOptionClick(option)}
            style={{ cursor: quizMode && !showAnswer ? 'pointer' : 'default' }}
          >
            <strong>{String.fromCharCode(65 + idx)}.</strong> {option}
          </li>
        ))}
      </ul>

      {(!quizMode || showAnswer) && (
        <div className="answer-section">
          <p className="answer-label">✓ Correct Answer: {question.answer}</p>
          {question.explanation && (
            <p className="explanation">{question.explanation}</p>
          )}
        </div>
      )}
    </div>
  );
}

export default QuestionCard;
