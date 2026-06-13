import PostCard from './PostCard';

const SavedPosts = ({ posts, savedPostIds, onPostClick, onBookmark, isPostSaved }) => {
  const savedPosts = posts.filter(post => savedPostIds.includes(post.id));

  return (
    <div className="space-y-lg">
      {/* Header */}
      <div className="flex justify-between items-end mb-xl">
        <div>
          <h2 className="font-display-lg text-display-lg text-primary">
            Saved Posts
          </h2>
          <p className="font-body-base text-on-surface-variant">
            Your bookmarked intelligence reports and updates.
          </p>
        </div>
        {savedPosts.length > 0 && (
          <div className="flex items-center gap-sm">
            <span className="material-symbols-outlined text-secondary">
              bookmark
            </span>
            <span className="font-headline-md text-headline-md text-on-surface">
              {savedPosts.length} {savedPosts.length === 1 ? 'item' : 'items'}
            </span>
          </div>
        )}
      </div>

      {/* Content */}
      {savedPosts.length === 0 ? (
        <div className="flex flex-col items-center justify-center py-xl">
          <span className="material-symbols-outlined text-[120px] text-on-surface-variant opacity-20">
            bookmark
          </span>
          <p className="text-on-surface font-headline-md text-headline-md mt-md">
            No saved posts yet
          </p>
          <p className="text-on-surface-variant font-body-base mt-sm">
            Bookmark posts from the feed to save them for later
          </p>
        </div>
      ) : (
        <section className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-lg">
          {savedPosts.map((post) => (
            <PostCard 
              key={post.id} 
              post={post} 
              onClick={() => onPostClick(post)}
              onBookmark={onBookmark}
              isSaved={isPostSaved(post.id)}
            />
          ))}
        </section>
      )}
    </div>
  );
};

export default SavedPosts;
