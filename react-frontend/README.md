# Ethiopian Posts Frontend - React Application

Interactive web interface for viewing and filtering Ethiopian political posts.

## Features

- Display posts in responsive card layout
- Filter by classification (All, Information, Incident)
- Click posts to view full details in modal
- Real-time API integration with Laravel backend
- Support for Amharic and English content

## Requirements

- Node.js 18+ and npm
- Laravel API running on http://localhost:8000

## Installation

```bash
# Install dependencies
npm install

# Start development server
npm run dev
```

The application will open at `http://localhost:5173`

## Build for Production

```bash
# Create production build
npm run build

# Preview production build
npm run preview
```

## Project Structure

```
src/
├── components/
│   ├── FilterBar.jsx      # Filter buttons
│   ├── PostList.jsx       # Posts grid container
│   ├── PostCard.jsx       # Individual post card
│   └── PostModal.jsx      # Post details modal
├── services/
│   └── api.js             # API integration layer
├── App.jsx                # Main application component
├── App.css                # Styles
└── main.jsx               # Entry point
```

## API Configuration

The API URL is configured in `src/services/api.js`:

```javascript
const API_BASE_URL = 'http://localhost:8000/api';
```

Change this if your Laravel API runs on a different URL.

## Components

### FilterBar
- Displays filter buttons (All, Information, Incident)
- Shows posts count
- Highlights active filter

### PostList
- Renders posts in responsive grid
- Handles empty state

### PostCard
- Displays post preview
- Shows classification badge
- Truncates long content
- Displays media thumbnail

### PostModal
- Shows full post details
- Link to original source
- Full media display
- Keyboard navigation (ESC to close)

## Styling

The application uses a modern gradient design with:
- Purple gradient background
- White content cards
- Color-coded classification badges
- Smooth hover animations
- Responsive layout

## Browser Support

- Modern browsers (Chrome, Firefox, Safari, Edge)
- Mobile responsive
- UTF-8 support for Amharic text
