import React, { useState } from 'react';
import { Routes, Route } from 'react-router-dom';
import './App.css';
import Header from './components/Header';
import TabNavigation from './components/TabNavigation';
import GenerateQuiz from './pages/GenerateQuiz';
import History from './pages/History';

function App() {
  const [activeTab, setActiveTab] = useState('generate');

  return (
    <div className="app">
      <Header />
      <TabNavigation activeTab={activeTab} setActiveTab={setActiveTab} />
      <main className="main-content">
        <div className="container">
          {activeTab === 'generate' ? <GenerateQuiz /> : <History />}
        </div>
      </main>
    </div>
  );
}

export default App;
