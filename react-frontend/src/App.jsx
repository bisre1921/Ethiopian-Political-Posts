import { useState, useEffect } from 'react';
import FilterBar from './components/FilterBar';
import PostList from './components/PostList';
import PostModal from './components/PostModal';
import { fetchPosts } from './services/api';
import { Sun, Moon, Sparkles } from 'lucide-react';

function App() {
  const [posts, setPosts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [activeFilter, setActiveFilter] = useState('all');
  const [selectedPost, setSelectedPost] = useState(null);
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [darkMode, setDarkMode] = useState(() => {
    // Check localStorage or system preference
    const stored = localStorage.getItem('darkMode');
    if (stored !== null) return stored === 'true';
    return window.matchMedia('(prefers-color-scheme: dark)').matches;
  });

  // Apply dark mode class to document
  useEffect(() => {
    if (darkMode) {
      document.documentElement.classList.add('dark');
    } else {
      document.documentElement.classList.remove('dark');
    }
    localStorage.setItem('darkMode', darkMode);
  }, [darkMode]);

  // Fetch posts based on active filter
  useEffect(() => {
    loadPosts(activeFilter);
  }, [activeFilter]);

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
      setError('Error connecting to API. Make sure the server is running.');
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

  const toggleDarkMode = () => {
    setDarkMode(!darkMode);
  };

  return (
    <div className="min-h-screen bg-background transition-colors duration-500">
      {/* Header */}
      <header className="border-b border-border bg-card">
        <div className="container mx-auto px-4 py-8 md:py-12">
          <div className="flex items-center justify-between mb-6">
            <div className="flex items-center gap-3 animate-fade-in">
              <div className="p-3 bg-primary rounded-2xl shadow-lg">
                <Sparkles className="w-8 h-8 text-primary-foreground" />
              </div>
              <div>
                <h1 className="text-4xl md:text-5xl font-bold text-primary mb-1">
                  Ethiopian Political Posts
                </h1>
                <p className="text-muted-foreground text-sm md:text-base">
                  Real-time election & political updates
                </p>
              </div>
            </div>

            {/* Dark Mode Toggle */}
            <button
              onClick={toggleDarkMode}
              className="group p-3 rounded-xl bg-card hover:bg-accent transition-all duration-300 border border-border hover:border-primary shadow-lg hover:shadow-primary/20 animate-scale-in"
              aria-label="Toggle dark mode"
            >
              {darkMode ? (
                <Sun className="w-6 h-6 text-primary group-hover:rotate-90 transition-transform duration-500" />
              ) : (
                <Moon className="w-6 h-6 text-primary group-hover:-rotate-12 transition-transform duration-500" />
              )}
            </button>
          </div>

          {/* Stats Bar */}
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4 animate-fade-in" style={{ animationDelay: '0.2s' }}>
            <div className="bg-card border border-border rounded-xl p-4 hover:shadow-lg transition-all duration-300 group">
              <div className="text-sm text-muted-foreground mb-1">Total Posts</div>
              <div className="text-3xl font-bold text-primary group-hover:scale-110 transition-transform">
                {posts.length}
              </div>
            </div>
            <div className="bg-card border border-border rounded-xl p-4 hover:shadow-lg transition-all duration-300 group">
              <div className="text-sm text-muted-foreground mb-1">Information</div>
              <div className="text-3xl font-bold text-success group-hover:scale-110 transition-transform">
                {posts.filter(p => p.classification === 'information').length}
              </div>
            </div>
            <div className="bg-card border border-border rounded-xl p-4 hover:shadow-lg transition-all duration-300 group">
              <div className="text-sm text-muted-foreground mb-1">Incidents</div>
              <div className="text-3xl font-bold text-destructive group-hover:scale-110 transition-transform">
                {posts.filter(p => p.classification === 'incident').length}
              </div>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="relative container mx-auto px-4 py-8">
        <FilterBar 
          activeFilter={activeFilter} 
          onFilterChange={handleFilterChange}
          postsCount={posts.length}
        />

        {error && (
          <div className="bg-destructive/10 border-l-4 border-destructive rounded-xl p-6 mb-8 animate-scale-in">
            <div className="flex items-start gap-3">
              <div className="p-2 bg-destructive/20 rounded-lg">
                <svg className="w-6 h-6 text-destructive" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
              </div>
              <div>
                <h3 className="font-semibold text-foreground mb-1">Connection Error</h3>
                <p className="text-muted-foreground">{error}</p>
              </div>
            </div>
          </div>
        )}

        {loading ? (
          <div className="flex flex-col items-center justify-center py-20 animate-fade-in">
            <div className="relative">
              <div className="w-16 h-16 border-4 border-primary/30 border-t-primary rounded-full animate-spin" />
              <div className="absolute inset-0 w-16 h-16 border-4 border-transparent border-t-accent rounded-full animate-spin" style={{ animationDirection: 'reverse', animationDuration: '1.5s' }} />
            </div>
            <p className="mt-6 text-muted-foreground font-medium">Loading posts...</p>
          </div>
        ) : (
          <PostList 
            posts={posts} 
            onPostClick={handlePostClick}
          />
        )}
      </main>

      {/* Modal */}
      {isModalOpen && selectedPost && (
        <PostModal 
          post={selectedPost} 
          onClose={handleCloseModal}
        />
      )}

      {/* Footer */}
      <footer className="border-t border-border bg-card mt-20">
        <div className="container mx-auto px-4 py-6 text-center">
          <p className="text-muted-foreground text-sm">
            Ethiopian Political Posts System • Powered by AI Classification
          </p>
        </div>
      </footer>
    </div>
  );
}

export default App;
