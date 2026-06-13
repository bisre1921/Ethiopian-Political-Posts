const MetricCards = ({ stats }) => {
  const cards = [
    {
      label: 'TOTAL POSTS',
      value: stats.total,
      icon: 'database',
      trend: '+2',
      trendIcon: 'trending_up',
      bgIcon: 'poll',
      iconColor: 'text-primary',
      trendColor: 'text-secondary'
    },
    {
      label: 'INFORMATION',
      value: stats.information,
      icon: 'info',
      subtitle: 'Stable flow',
      bgIcon: 'assignment',
      iconColor: 'text-secondary',
      trendColor: 'text-on-surface-variant'
    },
    {
      label: 'INCIDENTS',
      value: stats.incident,
      icon: 'warning',
      trend: 'High Alert',
      trendIcon: 'priority_high',
      bgIcon: 'emergency_home',
      iconColor: 'text-on-tertiary-container',
      trendColor: 'text-error'
    }
  ];

  return (
    <section className="grid grid-cols-1 md:grid-cols-3 gap-lg">
      {cards.map((card, index) => (
        <div
          key={index}
          className="bg-surface-container-lowest p-lg rounded-xl card-elevation flex flex-col justify-between h-32 relative overflow-hidden group cursor-pointer hover:-translate-y-1 transition-standard"
        >
          {/* Header */}
          <div className="flex justify-between items-start z-10">
            <span className="font-label-caps text-on-surface-variant">
              {card.label}
            </span>
            <span className={`material-symbols-outlined ${card.iconColor}`}>
              {card.icon}
            </span>
          </div>

          {/* Value */}
          <div className="flex items-baseline gap-sm z-10">
            <span className="text-4xl font-bold text-primary">{card.value}</span>
            {card.trend && (
              <span className={`${card.trendColor} font-bold text-sm flex items-center`}>
                {card.trendIcon && (
                  <span className="material-symbols-outlined text-[14px]">
                    {card.trendIcon}
                  </span>
                )}
                {card.trend}
              </span>
            )}
            {card.subtitle && (
              <span className="text-on-surface-variant text-sm">{card.subtitle}</span>
            )}
          </div>

          {/* Background Icon */}
          <div className="absolute -bottom-2 -right-4 opacity-5 group-hover:opacity-10 transition-opacity">
            <span className="material-symbols-outlined text-[120px]">
              {card.bgIcon}
            </span>
          </div>
        </div>
      ))}
    </section>
  );
};

export default MetricCards;
