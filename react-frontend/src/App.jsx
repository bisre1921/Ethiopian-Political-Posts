import { useState, useEffect } from 'react';
import Sidebar from './components/Sidebar';
import TopBar from './components/TopBar';
import MetricCards from './components/MetricCards';
import FilterBar from './components/FilterBar';
import PostList from './components/PostList';
import PostModal from './components/PostModal';
import SavedPosts from './components/SavedPosts';
import { fetchPosts } from './services/api';

function App() {
  const [posts, setPosts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [activeFilter, setActiveFilter] = useState('all');
  const [selectedPost, setSelectedPost] = useState(null);
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [currentView, setCurrentView] = useState('feed'); // 'feed' or 'saved'
  const [savedPostIds, setSavedPostIds] = useState([]);

  // Load saved posts from localStorage on mount
  useEffect(() => {
    const saved = localStorage.getItem('savedPosts');
    if (saved) {
      setSavedPostIds(JSON.parse(saved));
    }
  }, []);

  useEffect(() => {
    if (currentView === 'feed') {
      loadPosts(activeFilter);
    }
  }, [activeFilter, currentView]);

  const loadPosts = async (filter) => {
    setLoading(true);
    setError(null);
    
    try {
      const filterType = filter === 'all' ? null : filter;
      const response = await fetchPosts(filterType);
      
      if (response.success) {
        setPosts(response.data);
      } else {
        setError('Failed to load posts');
      }
    } catch (err) {
      setError('Error connecting to API. Make sure API server is running.');
      console.error('Error:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleFilterChange = (filter) => {
    setActiveFilter(filter);
  };

  const handlePostClick = (post) => {
    setSelectedPost(post);
    setIsModalOpen(true);
  };

  const handleCloseModal = () => {
    setIsModalOpen(false);
    setSelectedPost(null);
  };

  const handleBookmark = (postId) => {
    setSavedPostIds(prev => {
      const newSaved = prev.includes(postId)
        ? prev.filter(id => id !== postId)
        : [...prev, postId];
      
      // Save to localStorage
      localStorage.setItem('savedPosts', JSON.stringify(newSaved));
      return newSaved;
    });
  };

  const isPostSaved = (postId) => {
    return savedPostIds.includes(postId);
  };

  const getSavedPosts = () => {
    return posts.filter(post => savedPostIds.includes(post.id));
  };

  const handleViewChange = (view) => {
    setCurrentView(view);
    if (view === 'feed') {
      loadPosts(activeFilter);
    }
  };

  // Calculate stats
  const stats = {
    total: posts.length,
    information: posts.filter(p => p.classification === 'information').length,
    incident: posts.filter(p => p.classification === 'incident').length
  };

  return (
    <div className="flex h-screen bg-background overflow-hidden">
      <Sidebar 
        currentView={currentView} 
        onViewChange={handleViewChange}
        savedCount={savedPostIds.length}
      />
      
      <div className="flex-1 flex flex-col ml-64">
        <TopBar />
        
        <main className="flex-1 overflow-y-auto p-lg mt-16">
          <div className="max-w-7xl mx-auto space-y-lg">
            {currentView === 'feed' ? (
              <>
                {/* Header */}
                <div className="flex justify-between items-end mb-xl">
                  <div>
                    <h2 className="font-display-lg text-display-lg text-primary">
                      Political Intelligence Feed
                    </h2>
                    <p className="font-body-base text-on-surface-variant">
                      Real-time monitoring of Ethiopia's geopolitical landscape.
                    </p>
                  </div>
                </div>

                {/* Metric Cards */}
                <MetricCards stats={stats} />

                {/* Filter Bar */}
                <FilterBar 
                  activeFilter={activeFilter}
                  onFilterChange={handleFilterChange}
                  postsCount={posts.length}
                />

                {/* Error Message */}
                {error && (
                  <div className="bg-error-container border-l-4 border-error p-md rounded-lg">
                    <p className="text-on-error-container font-body-base">
                      ⚠️ {error}
                    </p>
                  </div>
                )}

                {/* Loading State */}
                {loading ? (
                  <div className="flex flex-col items-center justify-center py-xl">
                    <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary"></div>
                    <p className="mt-md text-on-surface-variant font-body-base">Loading intelligence...</p>
                  </div>
                ) : (
                  <PostList 
                    posts={posts} 
                    onPostClick={handlePostClick}
                    onBookmark={handleBookmark}
                    isPostSaved={isPostSaved}
                  />
                )}
              </>
            ) : (
              <SavedPosts 
                posts={posts}
                savedPostIds={savedPostIds}
                onPostClick={handlePostClick}
                onBookmark={handleBookmark}
                isPostSaved={isPostSaved}
              />
            )}
          </div>
        </main>
      </div>

      {/* Modal */}
      {isModalOpen && selectedPost && (
        <PostModal 
          post={selectedPost} 
          onClose={handleCloseModal}
          onBookmark={handleBookmark}
          isSaved={isPostSaved(selectedPost.id)}
        />
      )}
    </div>
  );
}

export default App;
