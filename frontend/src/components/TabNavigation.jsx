import React from 'react';

function TabNavigation({ activeTab, setActiveTab }) {
  return (
    <nav className="tab-navigation">
      <div className="container">
        <div className="tab-nav-container">
          <button
            className={`tab-button ${activeTab === 'generate' ? 'active' : ''}`}
            onClick={() => setActiveTab('generate')}
          >
            📝 Generate Quiz
          </button>
          <button
            className={`tab-button ${activeTab === 'history' ? 'active' : ''}`}
            onClick={() => setActiveTab('history')}
          >
            📚 History
          </button>
        </div>
      </div>
    </nav>
  );
}

export default TabNavigation;
