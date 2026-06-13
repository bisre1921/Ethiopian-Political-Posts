import { useEffect } from 'react';

const PostModal = ({ post, onClose, onBookmark, isSaved }) => {
  useEffect(() => {
    const handleEscape = (e) => {
      if (e.key === 'Escape') {
        onClose();
      }
    };

    document.addEventListener('keydown', handleEscape);
    document.body.style.overflow = 'hidden';

    return () => {
      document.removeEventListener('keydown', handleEscape);
      document.body.style.overflow = 'unset';
    };
  }, [onClose]);

  const formatDate = (dateString) => {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', {
      month: 'long',
      day: 'numeric',
      year: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  // Helper function to extract English part (before Amharic)
  const getEnglishPart = (text) => {
    const amharicPattern = /[\u1200-\u137F]+/;
    const match = text.match(amharicPattern);
    
    if (match) {
      const index = text.indexOf(match[0]);
      return text.substring(0, index).trim();
    }
    
    return text;
  };

  // Helper function to extract Amharic part
  const getAmharicPart = (text) => {
    const amharicPattern = /[\u1200-\u137F][\u1200-\u137F\s\u1361-\u1368።፣፤፥፦፧፨]*/g;
    const matches = text.match(amharicPattern);
    
    if (matches && matches.length > 0) {
      return matches.join(' ').trim();
    }
    
    return null;
  };

  const handleBackdropClick = (e) => {
    if (e.target === e.currentTarget) {
      onClose();
    }
  };

  const isIncident = post.classification === 'incident';

  return (
    <div 
      className="fixed inset-0 bg-black/50 backdrop-blur-sm flex items-center justify-center z-[100] p-lg"
      onClick={handleBackdropClick}
    >
      <div className="bg-surface-container-lowest rounded-xl max-w-3xl w-full max-h-[90vh] overflow-y-auto shadow-2xl">
        {/* Header */}
        <div className="sticky top-0 bg-surface-container-lowest border-b border-outline-variant p-lg flex justify-between items-start">
          <div className="flex-1">
            <div className="flex items-center gap-md mb-sm">
              <span className={`px-sm py-1 rounded-full font-label-caps text-[10px] flex items-center gap-1 ${
                isIncident 
                  ? 'bg-error-container text-on-error-container' 
                  : 'bg-secondary-container text-on-secondary-container'
              }`}>
                <span className="material-symbols-outlined text-[14px]" style={{ fontVariationSettings: "'FILL' 1" }}>
                  {isIncident ? 'warning' : 'info'}
                </span>
                {post.classification.toUpperCase()}
              </span>
              <span className="font-label-caps text-[10px] text-on-surface-variant">
                {formatDate(post.post_date)}
              </span>
            </div>
            <h2 className="font-display-lg text-display-lg text-primary">
              {post.page_name}
            </h2>
          </div>
          <button
            onClick={onClose}
            className="p-2 hover:bg-surface-container transition-standard rounded-lg text-on-surface-variant"
          >
            <span className="material-symbols-outlined">close</span>
          </button>
        </div>

        {/* Content */}
        <div className="p-lg space-y-lg">
          {/* Media */}
          {post.media_url && (
            <div className="rounded-lg overflow-hidden">
              <img 
                src={post.media_url} 
                alt="Post media" 
                className="w-full max-h-96 object-contain bg-surface-container"
                onError={(e) => e.target.style.display = 'none'}
              />
            </div>
          )}

          {/* Post Content */}
          <div className="space-y-md">
            <div>
              <h3 className="font-headline-md text-headline-md text-primary mb-sm">
                Content
              </h3>
              
              {/* English content */}
              <p className="font-body-base text-on-surface leading-relaxed mb-sm">
                {getEnglishPart(post.content)}
              </p>
              
              {/* Amharic content with vertical line */}
              {getAmharicPart(post.content) && (
                <p className={`font-body-base leading-relaxed italic border-l-2 pl-sm py-xs ${
                  isIncident ? 'border-error text-on-surface-variant' : 'border-secondary text-on-surface-variant'
                }`}>
                  {getAmharicPart(post.content)}
                </p>
              )}
            </div>

            {/* Metadata */}
            <div className="grid grid-cols-2 gap-md pt-md border-t border-outline-variant">
              <div>
                <p className="font-label-caps text-on-surface-variant mb-xs">
                  SOURCE
                </p>
                <p className="font-body-base text-on-surface">
                  {post.page_name}
                </p>
              </div>
              <div>
                <p className="font-label-caps text-on-surface-variant mb-xs">
                  DATE
                </p>
                <p className="font-body-base text-on-surface">
                  {formatDate(post.post_date)}
                </p>
              </div>
              <div className="col-span-2">
                <p className="font-label-caps text-on-surface-variant mb-xs">
                  ORIGINAL URL
                </p>
                <a 
                  href={post.source_url} 
                  target="_blank" 
                  rel="noopener noreferrer"
                  className="font-body-base text-secondary hover:underline flex items-center gap-xs"
                >
                  {post.source_url}
                  <span className="material-symbols-outlined text-[16px]">open_in_new</span>
                </a>
              </div>
            </div>
          </div>

          {/* Actions */}
          <div className="flex gap-sm pt-md border-t border-outline-variant">
            <button className="flex-1 px-md py-sm bg-surface-container hover:bg-surface-container-high transition-standard rounded-lg font-label-caps text-label-caps text-on-surface flex items-center justify-center gap-sm">
              <span className="material-symbols-outlined">share</span>
              SHARE
            </button>
            <button 
              onClick={(e) => {
                e.stopPropagation();
                onBookmark(post.id);
              }}
              className={`flex-1 px-md py-sm transition-standard rounded-lg font-label-caps text-label-caps flex items-center justify-center gap-sm ${
                isSaved 
                  ? 'bg-secondary text-on-secondary hover:opacity-90' 
                  : 'bg-surface-container text-on-surface hover:bg-surface-container-high'
              }`}
            >
              <span 
                className="material-symbols-outlined"
                style={{ fontVariationSettings: isSaved ? "'FILL' 1" : "'FILL' 0" }}
              >
                bookmark
              </span>
              {isSaved ? 'SAVED' : 'BOOKMARK'}
            </button>
            <button 
              onClick={onClose}
              className="flex-1 px-md py-sm bg-primary hover:opacity-90 transition-standard rounded-lg font-label-caps text-label-caps text-on-primary flex items-center justify-center gap-sm"
            >
              CLOSE
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default PostModal;
