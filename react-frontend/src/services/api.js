import axios from 'axios';

// API base URL - change this if your Laravel API runs on a different port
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
 * Fetch all posts or filter by type
 * @param {string|null} type - Filter type: 'information', 'incident', or null for all
 * @returns {Promise} API response
 */
export const fetchPosts = async (type = null) => {
  try {
    const url = type ? `/posts?type=${type}` : '/posts';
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
