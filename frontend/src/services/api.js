import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
});

// Textbook API methods
export const textbookAPI = {
  // Get all chapters
  getAllChapters: () => api.get('/textbook/chapters'),

  // Get specific chapter by ID
  getChapterById: (chapterId) => api.get(`/textbook/chapters/${chapterId}`),

  // Get specific section by ID
  getSectionById: (sectionId) => api.get(`/textbook/sections/${sectionId}`),

  // Get full textbook content
  getTextbookContent: () => api.get('/textbook/'),
};

// RAG API methods
export const ragAPI = {
  // Submit a query to the RAG system
  submitQuery: (query, context = null, chapterId = null) => {
    return api.post('/rag/query', {
      query,
      context,
      chapterId
    });
  },

  // Validate a query
  validateQuery: (query) => api.post('/rag/validate', { query }),
};

// Analytics API methods
export const analyticsAPI = {
  // Log an interaction
  logInteraction: (data) => api.post('/analytics/interaction', data),

  // Get interaction stats
  getStats: () => api.get('/analytics/stats'),
};

export default api;