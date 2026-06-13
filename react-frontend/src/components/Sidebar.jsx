const Sidebar = ({ currentView, onViewChange, savedCount }) => {
  const navItems = [
    { id: 'feed', icon: 'rss_feed', label: 'FEED' },
    { id: 'saved', icon: 'bookmark', label: 'SAVED', count: savedCount },
    { id: 'alerts', icon: 'notifications', label: 'ALERTS', disabled: true },
    { id: 'analytics', icon: 'analytics', label: 'ANALYSIS', disabled: true },
    { id: 'profile', icon: 'account_circle', label: 'PROFILE', disabled: true },
    { id: 'settings', icon: 'settings', label: 'SETTINGS', disabled: true },
  ];

  return (
    <aside className="fixed left-0 top-0 h-full w-64 bg-surface-container-lowest border-r border-outline-variant flex flex-col py-lg px-md z-50">
      {/* Logo */}
      <div className="mb-xl px-sm">
        <h1 className="font-headline-md text-headline-md font-bold text-primary">
          DiplomatIQ
        </h1>
        <p className="font-label-caps text-on-surface-variant text-[10px] tracking-widest mt-1">
          INTELLIGENCE DASHBOARD
        </p>
      </div>

      {/* Navigation */}
      <nav className="flex-1 flex flex-col gap-sm">
        {navItems.map((item) => (
          <button
            key={item.id}
            onClick={() => !item.disabled && onViewChange(item.id)}
            disabled={item.disabled}
            className={`flex items-center justify-between gap-md px-md py-sm rounded-lg transition-standard ${
              currentView === item.id
                ? 'bg-secondary-container text-on-secondary-container'
                : item.disabled
                ? 'text-on-surface-variant opacity-50 cursor-not-allowed'
                : 'text-on-surface-variant hover:bg-surface-container-low cursor-pointer'
            }`}
          >
            <div className="flex items-center gap-md">
              <span className="material-symbols-outlined">{item.icon}</span>
              <span className="font-label-caps text-label-caps">{item.label}</span>
            </div>
            {item.count !== undefined && item.count > 0 && (
              <span className="bg-secondary text-on-secondary text-xs font-bold px-2 py-0.5 rounded-full min-w-[20px] text-center">
                {item.count}
              </span>
            )}
          </button>
        ))}
      </nav>

      {/* User Profile */}
      <div className="mt-auto pt-lg border-t border-outline-variant flex items-center gap-md px-sm">
        <div className="w-10 h-10 rounded-full bg-gradient-to-br from-secondary to-primary flex items-center justify-center text-on-primary font-bold">
          EA
        </div>
        <div className="overflow-hidden">
          <p className="font-body-sm text-on-surface font-bold truncate">
            Senior Analyst
          </p>
          <p className="font-label-caps text-[10px] text-on-surface-variant">
            East Africa Desk
          </p>
        </div>
      </div>
    </aside>
  );
};

export default Sidebar;
