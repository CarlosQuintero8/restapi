# JSONPlaceholder React Frontend

A modern, responsive React application that displays posts from the JSONPlaceholder API with search and filtering capabilities.

## Features

### 🎯 Core Functionality
- **Fetch Posts**: Retrieves all posts from JSONPlaceholder API
- **User Information**: Displays author names for each post
- **Real-time Search**: Search posts by title or content
- **User Filtering**: Filter posts by specific users
- **Responsive Design**: Works on desktop, tablet, and mobile

### 🎨 Visual Design
- **Modern UI**: Glass-morphism design with gradient backgrounds
- **Smooth Animations**: Hover effects and transitions
- **Loading States**: Beautiful loading spinner
- **Error Handling**: User-friendly error messages with retry functionality
- **Post Cards**: Clean, card-based layout for posts

### 🔍 Search & Filter Features
- **Text Search**: Search through post titles and content
- **User Filter**: Dropdown to filter by specific authors
- **Clear Filters**: Easy reset of all filters
- **Results Counter**: Shows filtered vs total posts
- **No Results State**: Helpful message when no posts match filters

## Installation & Setup

1. **Install Dependencies**:
```bash
npm install
```

2. **Start Development Server**:
```bash
npm start
```

3. **Open in Browser**:
Navigate to `http://localhost:3000`

## Project Structure

```
src/
├── components/
│   ├── PostCard.js          # Individual post display
│   ├── PostCard.css
│   ├── SearchBar.js         # Search and filter controls
│   ├── SearchBar.css
│   ├── LoadingSpinner.js    # Loading state component
│   ├── LoadingSpinner.css
│   ├── ErrorMessage.js      # Error handling component
│   └── ErrorMessage.css
├── App.js                   # Main application component
├── App.css                  # Main application styles
├── index.js                 # React entry point
└── index.css               # Global styles
```

## API Integration

The app integrates with JSONPlaceholder API:

- **Posts Endpoint**: `https://jsonplaceholder.typicode.com/posts`
- **Users Endpoint**: `https://jsonplaceholder.typicode.com/users`
- **HTTP Library**: Axios for API requests
- **Error Handling**: Comprehensive error states and retry functionality

## Key Components

### App.js
- Main application logic
- State management for posts, users, and filters
- API data fetching
- Filter logic implementation

### PostCard.js
- Individual post display
- Text truncation for long content
- Word count calculation
- User information display

### SearchBar.js
- Search input for text filtering
- User dropdown for author filtering
- Clear filters functionality

### LoadingSpinner.js
- Loading state with animated spinner
- User-friendly loading messages

### ErrorMessage.js
- Error display with retry functionality
- Network error handling

## Responsive Design

- **Desktop**: Multi-column grid layout
- **Tablet**: Responsive grid adjustment
- **Mobile**: Single column layout
- **Touch-friendly**: Large buttons and inputs

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Available Scripts

- `npm start` - Start development server
- `npm build` - Build for production
- `npm test` - Run tests
- `npm eject` - Eject from Create React App

## Performance Features

- **Efficient Filtering**: Client-side filtering for fast results
- **Optimized Rendering**: React best practices
- **Minimal API Calls**: Fetch data once, filter locally
- **Responsive Images**: Optimized for different screen sizes