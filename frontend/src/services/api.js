import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
  timeout: 60000, // 60 seconds for quiz generation
});

export const quizAPI = {
  // Generate quiz from Wikipedia URL
  generateQuiz: async (url) => {
    const response = await api.post('/api/generate-quiz', { url });
    return response.data;
  },

  // Get all quizzes (history)
  getAllQuizzes: async () => {
    const response = await api.get('/api/quizzes');
    return response.data;
  },

  // Get specific quiz by ID
  getQuizById: async (id) => {
    const response = await api.get(`/api/quizzes/${id}`);
    return response.data;
  },
};

export default api;
