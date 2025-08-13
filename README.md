# JSONPlaceholder API Project

A full-stack application demonstrating REST API interaction with both Python backend and React frontend components.

## 🚀 Project Overview

This project consists of two main parts:
1. **Python API Client** - Backend script for interacting with JSONPlaceholder REST API
2. **React Frontend** - Modern web application for displaying and filtering API data

## 📁 Project Structure

```
rest-api/
├── api_client.py           # Python REST API client
├── requirements.txt        # Python dependencies
├── package.json           # Node.js dependencies
├── public/                # React public files
├── src/                   # React source code
│   ├── components/        # React components
│   ├── App.js            # Main React app
│   └── index.js          # React entry point
└── README.md             # This file
```

## 🐍 Python Backend

### Features
- GET requests to retrieve posts
- POST requests to create new posts
- Data processing and extraction
- Comprehensive error handling
- Type hints and documentation

### Setup & Usage
```bash
# Install Python dependencies
pip install -r requirements.txt

# Run the Python client
python api_client.py
```

## ⚛️ React Frontend

### Features
- Modern, responsive UI with glass-morphism design
- Real-time search through post titles and content
- Filter posts by user/author
- Loading states and error handling
- Mobile-friendly responsive design

### Setup & Usage
```bash
# Install Node.js dependencies
npm install

# Start development server
npm start
```

The React app will open at `http://localhost:3000`

## 🌐 API Information

This project uses the **JSONPlaceholder** REST API:
- **Base URL**: `https://jsonplaceholder.typicode.com`
- **Endpoints Used**:
  - `GET /posts` - Retrieve all posts
  - `GET /posts/{id}` - Retrieve specific post
  - `GET /users` - Retrieve user information
  - `POST /posts` - Create new post (simulated)

## 🛠️ Technologies Used

### Backend
- Python 3.x
- Requests library
- Type hints
- Error handling

### Frontend
- React 18
- Axios for HTTP requests
- Modern CSS with animations
- Responsive design
- Component-based architecture

## 📱 Features Demonstrated

### Python Client
- ✅ GET requests with error handling
- ✅ POST requests for data creation
- ✅ Data processing and extraction
- ✅ HTTP status code handling
- ✅ Network error management

### React Frontend
- ✅ API data fetching and display
- ✅ Search functionality
- ✅ User filtering
- ✅ Responsive design
- ✅ Loading and error states
- ✅ Modern UI/UX

## 🚦 Getting Started

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd rest-api
```

2. **Run Python backend**
```bash
pip install -r requirements.txt
python api_client.py
```

3. **Run React frontend**
```bash
npm install
npm start
```

## 📝 License

This project is for educational and demonstration purposes.

## 🤝 Contributing

Feel free to fork this project and submit pull requests for any improvements.