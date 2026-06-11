import { useEffect } from 'react';
import { X, Calendar, ExternalLink, CheckCircle2, AlertTriangle, FileText, Image as ImageIcon } from 'lucide-react';

const PostModal = ({ post, onClose }) => {
  // Close modal on Escape key press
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
      year: 'numeric', 
      month: 'long', 
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  const handleBackdropClick = (e) => {
    if (e.target === e.currentTarget) {
      onClose();
    }
  };

  const isInformation = post.classification === 'information';

  return (
    <div 
      className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-background/80 backdrop-blur-sm animate-fade-in"
      onClick={handleBackdropClick}
    >
      {/* Modal Container */}
      <div className="relative w-full max-w-3xl max-h-[90vh] bg-card border border-border rounded-3xl shadow-2xl overflow-hidden animate-scale-in">
        
        {/* Header */}
        <div className="bg-primary p-6 text-primary-foreground">
          <div className="flex items-start justify-between">
            <div className="flex-1">
              <div className={`
                inline-flex items-center gap-2 px-4 py-2 rounded-full text-sm font-semibold mb-3 bg-background/20 border border-primary-foreground/20
              `}>
                {isInformation ? (
                  <CheckCircle2 className="w-4 h-4" />
                ) : (
                  <AlertTriangle className="w-4 h-4" />
                )}
                <span className="capitalize">{post.classification}</span>
              </div>
              <h2 className="text-2xl font-bold mb-1">{post.page_name}</h2>
              <div className="flex items-center gap-2 text-primary-foreground/80">
                <Calendar className="w-4 h-4" />
                <span className="text-sm">{formatDate(post.post_date)}</span>
              </div>
            </div>

            {/* Close Button */}
            <button
              onClick={onClose}
              className="p-2 hover:bg-primary-foreground/20 rounded-xl transition-all duration-300 hover:rotate-90 group"
              aria-label="Close modal"
            >
              <X className="w-6 h-6 group-hover:scale-110 transition-transform" />
            </button>
          </div>
        </div>

        {/* Body */}
        <div className="p-6 overflow-y-auto max-h-[calc(90vh-200px)] scrollbar-thin">
          {/* Media */}
          {post.media_url && (
            <div className="relative mb-6 rounded-2xl overflow-hidden group/media animate-scale-in">
              <img 
                src={post.media_url} 
                alt="Post media" 
                className="w-full max-h-96 object-contain bg-muted/50"
                onError={(e) => e.target.parentElement.style.display = 'none'}
              />
              <div className="absolute bottom-4 right-4 p-3 glass rounded-xl opacity-0 group-hover/media:opacity-100 transition-opacity duration-300">
                <ImageIcon className="w-5 h-5 text-foreground" />
              </div>
            </div>
          )}

          {/* Content */}
          <div className="space-y-6">
            <div className="animate-fade-in" style={{ animationDelay: '0.1s' }}>
              <div className="flex items-center gap-2 mb-3">
                <div className="p-2 bg-primary/10 rounded-lg">
                  <FileText className="w-5 h-5 text-primary" />
                </div>
                <h3 className="font-semibold text-foreground">Content</h3>
              </div>
              <div className="bg-muted/30 border border-border rounded-xl p-6">
                <p className="text-foreground leading-relaxed whitespace-pre-wrap">
                  {post.content}
                </p>
              </div>
            </div>

            {/* Source Link */}
            <div className="animate-fade-in" style={{ animationDelay: '0.2s' }}>
              <a 
                href={post.source_url} 
                target="_blank" 
                rel="noopener noreferrer"
                className="group flex items-center justify-between p-4 bg-card border border-border rounded-xl hover:bg-accent hover:border-primary transition-all duration-300"
              >
                <div className="flex items-center gap-3">
                  <div className="p-2 bg-primary/10 rounded-lg group-hover:bg-primary/20 transition-colors">
                    <ExternalLink className="w-5 h-5 text-primary group-hover:rotate-45 transition-transform duration-300" />
                  </div>
                  <div>
                    <div className="text-sm text-muted-foreground mb-1">Original Source</div>
                    <div className="font-medium text-foreground group-hover:text-primary transition-colors">
                      View on Facebook
                    </div>
                  </div>
                </div>
                <ExternalLink className="w-5 h-5 text-muted-foreground group-hover:text-primary group-hover:translate-x-1 transition-all" />
              </a>
            </div>
          </div>
        </div>

        {/* Footer */}
        <div className="border-t border-border bg-card p-6 flex justify-end gap-3">
          <button
            onClick={onClose}
            className="px-6 py-3 rounded-xl bg-primary text-primary-foreground font-semibold hover:shadow-lg hover:scale-105 transition-all duration-300 group"
          >
            <span className="group-hover:mr-2 transition-all">Close</span>
          </button>
        </div>
      </div>
    </div>
  );
};

export default PostModal;
