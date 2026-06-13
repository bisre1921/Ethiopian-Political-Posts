const TopBar = () => {
  return (
    <header className="fixed top-0 right-0 left-64 h-16 bg-surface-bright border-b border-outline-variant flex items-center justify-between px-lg z-40">
      {/* Search Bar */}
      <div className="flex items-center flex-1 max-w-xl">
        <div className="relative w-full">
          <span className="material-symbols-outlined absolute left-3 top-1/2 -translate-y-1/2 text-on-surface-variant">
            search
          </span>
          <input
            type="text"
            placeholder="Search political intelligence..."
            className="w-full pl-10 pr-4 py-2 bg-surface-container-low border-none rounded-lg focus:ring-2 focus:ring-secondary/20 transition-standard font-body-base text-body-base outline-none"
          />
        </div>
      </div>

      {/* Right Section */}
      <div className="flex items-center gap-lg">
        <div className="flex items-center gap-md">
          <button className="material-symbols-outlined text-on-surface-variant hover:text-primary transition-standard">
            help
          </button>
          <button className="material-symbols-outlined text-on-surface-variant hover:text-primary transition-standard">
            language
          </button>
          <button className="material-symbols-outlined text-on-surface-variant hover:text-primary transition-standard">
            apps
          </button>
        </div>

        <div className="h-8 w-[1px] bg-outline-variant"></div>

        <div className="flex items-center gap-sm">
          <div className="w-8 h-8 rounded-full bg-gradient-to-br from-secondary to-primary flex items-center justify-center text-on-primary font-bold text-sm">
            AI
          </div>
          <span className="font-body-base text-on-surface font-medium">
            Addis Insight
          </span>
        </div>
      </div>
    </header>
  );
};

export default TopBar;
