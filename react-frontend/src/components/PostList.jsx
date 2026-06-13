import PostCard from './PostCard';

const PostList = ({ posts, onPostClick, onBookmark, isPostSaved }) => {
  if (posts.length === 0) {
    return (
      <div className="flex flex-col items-center justify-center py-xl">
        <span className="material-symbols-outlined text-[120px] text-on-surface-variant opacity-20">
          inbox
        </span>
        <p className="text-on-surface font-headline-md text-headline-md mt-md">
          No posts found
        </p>
        <p className="text-on-surface-variant font-body-base mt-sm">
          Try adjusting the filter or check back later
        </p>
      </div>
    );
  }

  return (
    <section className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-lg">
      {posts.map((post) => (
        <PostCard 
          key={post.id} 
          post={post} 
          onClick={() => onPostClick(post)}
          onBookmark={onBookmark}
          isSaved={isPostSaved(post.id)}
        />
      ))}
    </section>
  );
};

export default PostList;
