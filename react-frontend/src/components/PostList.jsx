import PostCard from './PostCard';
import { Inbox } from 'lucide-react';

const PostList = ({ posts, onPostClick }) => {
  if (posts.length === 0) {
    return (
      <div className="flex flex-col items-center justify-center py-20 animate-scale-in">
        <div className="p-6 bg-muted/50 rounded-full mb-6">
          <Inbox className="w-16 h-16 text-muted-foreground" />
        </div>
        <h3 className="text-2xl font-bold text-foreground mb-2">No posts found</h3>
        <p className="text-muted-foreground text-center max-w-md">
          Try adjusting your filter or check back later for new updates
        </p>
      </div>
    );
  }

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      {posts.map((post, index) => (
        <div
          key={post.id}
          className="animate-fade-in"
          style={{ animationDelay: `${index * 0.05}s` }}
        >
          <PostCard 
            post={post} 
            onClick={() => onPostClick(post)}
          />
        </div>
      ))}
    </div>
  );
};

export default PostList;
