import { Calendar, ExternalLink, Image as ImageIcon, CheckCircle2, AlertTriangle } from 'lucide-react';

const PostCard = ({ post, onClick }) => {
  const formatDate = (dateString) => {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', { 
      year: 'numeric', 
      month: 'short', 
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  const truncateText = (text, maxLength = 150) => {
    if (text.length <= maxLength) return text;
    return text.substring(0, maxLength) + '...';
  };

  const isInformation = post.classification === 'information';

  return (
    <div
      onClick={onClick}
      className="group relative bg-card border border-border rounded-2xl p-6 cursor-pointer 
                hover:shadow-xl hover:border-primary
                transition-all duration-500 hover:-translate-y-1
                overflow-hidden"
    >
      {/* Content */}
      <div className="relative z-10">
        {/* Header */}
        <div className="flex items-start justify-between mb-4">
          <div className="flex-1">
            <h3 className="font-bold text-foreground text-lg mb-2 line-clamp-2 group-hover:text-primary transition-colors">
              {post.page_name}
            </h3>
            <div className="flex items-center gap-2 text-sm text-muted-foreground">
              <Calendar className="w-4 h-4" />
              <span>{formatDate(post.post_date)}</span>
            </div>
          </div>

          {/* Classification Badge */}
          <div className={`
            flex items-center gap-1.5 px-3 py-1.5 rounded-full text-xs font-semibold
            ${isInformation 
              ? 'bg-success/10 text-success border border-success/20' 
              : 'bg-destructive/10 text-destructive border border-destructive/20'
            }
            group-hover:scale-110 transition-transform duration-300
          `}>
            {isInformation ? (
              <CheckCircle2 className="w-3.5 h-3.5" />
            ) : (
              <AlertTriangle className="w-3.5 h-3.5" />
            )}
            <span className="capitalize">{post.classification}</span>
          </div>
        </div>

        {/* Media Preview */}
        {post.media_url && (
          <div className="relative mb-4 rounded-xl overflow-hidden bg-muted/50 group/image">
            <img 
              src={post.media_url} 
              alt="Post media" 
              className="w-full h-48 object-cover group-hover/image:scale-105 transition-transform duration-500"
              loading="lazy"
              onError={(e) => {
                e.target.style.display = 'none';
                e.target.parentElement.style.display = 'none';
              }}
            />
            <div className="absolute bottom-3 right-3 p-2 bg-background/90 rounded-lg opacity-0 group-hover/image:opacity-100 transition-opacity duration-300">
              <ImageIcon className="w-4 h-4 text-foreground" />
            </div>
          </div>
        )}

        {/* Content */}
        <p className="text-muted-foreground leading-relaxed mb-4 line-clamp-3">
          {truncateText(post.content)}
        </p>

        {/* Footer */}
        <div className="flex items-center justify-between pt-4 border-t border-border">
          <button className="flex items-center gap-2 text-primary font-medium hover:gap-3 transition-all duration-300 group/btn">
            <span>View Details</span>
            <ExternalLink className="w-4 h-4 group-hover/btn:rotate-45 transition-transform duration-300" />
          </button>
          
          <div className="w-2 h-2 rounded-full bg-primary" />
        </div>
      </div>
    </div>
  );
};

export default PostCard;
