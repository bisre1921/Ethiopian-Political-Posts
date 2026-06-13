const PostCard = ({ post, onClick, onBookmark, isSaved }) => {
  const formatDate = (dateString) => {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', {
      month: 'short',
      day: 'numeric',
      year: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    }).toUpperCase();
  };

  // Helper function to extract English part (before Amharic)
  const getEnglishPart = (text) => {
    // Look for Amharic characters pattern
    const amharicPattern = /[\u1200-\u137F]+/;
    const match = text.match(amharicPattern);
    
    if (match) {
      // Get text before the first Amharic character
      const index = text.indexOf(match[0]);
      return text.substring(0, index).trim();
    }
    
    // If no Amharic found, return truncated text
    return truncateText(text, 150);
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

  const truncateText = (text, maxLength = 150) => {
    if (text.length <= maxLength) return text;
    return text.substring(0, maxLength) + '...';
  };

  const isIncident = post.classification === 'incident';

  return (
    <article 
      className="bg-surface-container-lowest rounded-xl card-elevation p-md flex flex-col h-full hover:-translate-y-1 transition-standard cursor-pointer"
      onClick={onClick}
    >
      {/* Header */}
      <div className="flex justify-between items-start mb-md">
        <div className="flex flex-col">
          <span className="font-label-caps text-[10px] text-on-surface-variant uppercase tracking-tighter">
            {formatDate(post.post_date)}
          </span>
          <h3 className="font-headline-md text-headline-md text-primary mt-1 leading-tight">
            {post.page_name}
          </h3>
        </div>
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
      </div>

      {/* Content */}
      <div className="flex-1 mb-md space-y-sm">
        {/* English content (first part) */}
        <p className="font-body-sm text-on-surface leading-relaxed">
          {getEnglishPart(post.content)}
        </p>
        
        {/* Amharic content (if exists) - with vertical line */}
        {getAmharicPart(post.content) && (
          <p className={`font-body-sm leading-relaxed italic border-l-2 pl-sm py-xs ${
            isIncident ? 'border-error text-on-surface-variant' : 'border-secondary text-on-surface-variant'
          }`}>
            {getAmharicPart(post.content)}
          </p>
        )}
      </div>

      {/* Media */}
      {post.media_url && (
        <div className="mb-md rounded-lg overflow-hidden">
          <img 
            src={post.media_url} 
            alt="Post media" 
            className="w-full h-32 object-cover"
            onError={(e) => e.target.style.display = 'none'}
          />
        </div>
      )}

      {/* Footer */}
      <div className="flex items-center justify-between pt-md border-t border-outline-variant">
        <div className="flex gap-base">
          <button 
            className="p-2 hover:bg-surface-container transition-standard rounded-lg text-on-surface-variant"
            onClick={(e) => {
              e.stopPropagation();
              // Handle share
            }}
            title="Share"
          >
            <span className="material-symbols-outlined text-[20px]">share</span>
          </button>
          <button 
            className={`p-2 hover:bg-surface-container transition-standard rounded-lg ${
              isSaved ? 'text-secondary' : 'text-on-surface-variant'
            }`}
            onClick={(e) => {
              e.stopPropagation();
              onBookmark(post.id);
            }}
            title={isSaved ? 'Remove bookmark' : 'Bookmark'}
          >
            <span 
              className="material-symbols-outlined text-[20px]"
              style={{ fontVariationSettings: isSaved ? "'FILL' 1" : "'FILL' 0" }}
            >
              bookmark
            </span>
          </button>
        </div>
        <button className="text-secondary font-label-caps text-label-caps hover:underline transition-standard">
          VIEW DETAILS
        </button>
      </div>
    </article>
  );
};

export default PostCard;
