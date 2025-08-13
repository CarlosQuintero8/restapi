import React from 'react';
import './ErrorMessage.css';

const ErrorMessage = ({ message, onRetry }) => {
  return (
    <div className="error-container">
      <div className="error-content">
        <div className="error-icon">⚠️</div>
        <h2>Oops! Something went wrong</h2>
        <p>{message}</p>
        <button onClick={onRetry} className="retry-button">
          🔄 Try Again
        </button>
      </div>
    </div>
  );
};

export default ErrorMessage;