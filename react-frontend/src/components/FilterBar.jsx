import { Filter, CheckCircle2, AlertTriangle, Grid3x3 } from 'lucide-react';

const FilterBar = ({ activeFilter, onFilterChange, postsCount }) => {
  const filters = [
    { 
      id: 'all', 
      label: 'All Posts', 
      icon: Grid3x3,
      gradient: 'from-primary to-accent'
    },
    { 
      id: 'information', 
      label: 'Information', 
      icon: CheckCircle2,
      gradient: 'from-success to-emerald-500'
    },
    { 
      id: 'incident', 
      label: 'Incidents', 
      icon: AlertTriangle,
      gradient: 'from-destructive to-orange-500'
    }
  ];

  return (
    <div className="bg-card border border-border rounded-2xl p-6 mb-8 animate-fade-in">
      <div className="flex flex-col lg:flex-row lg:items-center lg:justify-between gap-6">
        {/* Filter Label */}
        <div className="flex items-center gap-3">
          <div className="p-2 bg-primary/10 rounded-lg">
            <Filter className="w-5 h-5 text-primary" />
          </div>
          <div>
            <h3 className="font-semibold text-foreground">Filter Posts</h3>
            <p className="text-sm text-muted-foreground">{postsCount} posts found</p>
          </div>
        </div>

        {/* Filter Buttons */}
        <div className="flex flex-wrap gap-3">
          {filters.map((filter, index) => {
            const Icon = filter.icon;
            const isActive = activeFilter === filter.id;
            
            return (
              <button
                key={filter.id}
                onClick={() => onFilterChange(filter.id)}
                className={`
                  group relative px-6 py-3 rounded-xl font-medium transition-all duration-300
                  ${isActive 
                    ? `bg-primary text-primary-foreground shadow-lg scale-105` 
                    : 'bg-card text-foreground border border-border hover:border-primary hover:bg-accent'
                  }
                  animate-slide-in-right
                `}
                style={{ animationDelay: `${index * 0.1}s` }}
              >
                <div className="flex items-center gap-2">
                  <Icon className={`w-5 h-5 transition-transform duration-300 ${isActive ? '' : 'group-hover:scale-110'}`} />
                  <span>{filter.label}</span>
                </div>
              </button>
            );
          })}
        </div>
      </div>
    </div>
  );
};

export default FilterBar;
