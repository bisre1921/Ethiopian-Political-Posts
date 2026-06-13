import axios from 'axios';

// API base URL - Laravel API
const API_BASE_URL = 'http://localhost:8000/api';

// Create axios instance with default config
const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
    'Accept': 'application/json'
  }
});

/**
 * Fetch all posts or filter by classification
 * @param {string|null} classification - Filter classification: 'information', 'incident', or null for all
 * @returns {Promise} API response
 */
export const fetchPosts = async (classification = null) => {
  try {
    const url = classification ? `/posts?classification=${classification}` : '/posts';
    const response = await apiClient.get(url);
    return response.data;
  } catch (error) {
    console.error('Error fetching posts:', error);
    throw error;
  }
};

/**
 * Fetch a single post by ID
 * @param {number} id - Post ID
 * @returns {Promise} API response
 */
export const fetchPostById = async (id) => {
  try {
    const response = await apiClient.get(`/posts/${id}`);
    return response.data;
  } catch (error) {
    console.error('Error fetching post:', error);
    throw error;
  }
};

/**
 * Fetch statistics
 * @returns {Promise} API response
 */
export const fetchStats = async () => {
  try {
    const response = await apiClient.get('/posts/stats');
    return response.data;
  } catch (error) {
    console.error('Error fetching stats:', error);
    throw error;
  }
};

export default apiClient;
