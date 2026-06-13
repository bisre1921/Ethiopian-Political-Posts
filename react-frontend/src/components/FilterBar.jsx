const FilterBar = ({ activeFilter, onFilterChange, postsCount }) => {
  const filters = [
    { id: 'all', label: 'ALL POSTS' },
    { id: 'information', label: 'INFORMATION' },
    { id: 'incident', label: 'INCIDENTS' }
  ];

  return (
    <section className="flex items-center gap-md border-b border-outline-variant pb-md">
      {filters.map((filter) => (
        <button
          key={filter.id}
          onClick={() => onFilterChange(filter.id)}
          className={`px-lg py-2 rounded-full font-label-caps text-label-caps transition-standard ${
            activeFilter === filter.id
              ? 'bg-primary text-on-primary'
              : 'hover:bg-surface-container text-on-surface-variant'
          }`}
        >
          {filter.label}
        </button>
      ))}

      <div className="flex-1"></div>

      <button className="flex items-center gap-xs text-on-surface-variant hover:text-primary transition-standard">
        <span className="material-symbols-outlined">filter_list</span>
        <span className="font-label-caps text-label-caps">FILTERS</span>
      </button>
    </section>
  );
};

export default FilterBar;
