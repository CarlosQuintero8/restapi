import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './App.css';
import PostCard from './components/PostCard';
import SearchBar from './components/SearchBar';
import LoadingSpinner from './components/LoadingSpinner';
import ErrorMessage from './components/ErrorMessage';

function App() {
  const [posts, setPosts] = useState([]);
  const [filteredPosts, setFilteredPosts] = useState([]);
  const [users, setUsers] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [searchTerm, setSearchTerm] = useState('');
  const [selectedUser, setSelectedUser] = useState('');

  useEffect(() => {
    fetchData();
  }, []);

  useEffect(() => {
    filterPosts();
  }, [posts, searchTerm, selectedUser]);

  const fetchData = async () => {
    try {
      setLoading(true);
      setError(null);

      const [postsResponse, usersResponse] = await Promise.all([
        axios.get('https://jsonplaceholder.typicode.com/posts'),
        axios.get('https://jsonplaceholder.typicode.com/users')
      ]);

      setPosts(postsResponse.data);
      setUsers(usersResponse.data);
    } catch (err) {
      setError('Failed to fetch data from API. Please try again later.');
      console.error('API Error:', err);
    } finally {
      setLoading(false);
    }
  };

  const filterPosts = () => {
    let filtered = posts;

    // Filter by search term
    if (searchTerm) {
      filtered = filtered.filter(post =>
        post.title.toLowerCase().includes(searchTerm.toLowerCase()) ||
        post.body.toLowerCase().includes(searchTerm.toLowerCase())
      );
    }

    // Filter by selected user
    if (selectedUser) {
      filtered = filtered.filter(post => post.userId === parseInt(selectedUser));
    }

    setFilteredPosts(filtered);
  };

  const getUserName = (userId) => {
    const user = users.find(u => u.id === userId);
    return user ? user.name : `User ${userId}`;
  };

  const handleRetry = () => {
    fetchData();
  };

  if (loading) {
    return <LoadingSpinner />;
  }

  if (error) {
    return <ErrorMessage message={error} onRetry={handleRetry} />;
  }

  return (
    <div className="App">
      <header className="app-header">
        <h1>📝 JSONPlaceholder Posts</h1>
        <p>Explore posts from the JSONPlaceholder API</p>
      </header>

      <main className="app-main">
        <SearchBar
          searchTerm={searchTerm}
          onSearchChange={setSearchTerm}
          selectedUser={selectedUser}
          onUserChange={setSelectedUser}
          users={users}
        />

        <div className="posts-stats">
          <span>Showing {filteredPosts.length} of {posts.length} posts</span>
        </div>

        <div className="posts-grid">
          {filteredPosts.length > 0 ? (
            filteredPosts.map(post => (
              <PostCard
                key={post.id}
                post={post}
                userName={getUserName(post.userId)}
              />
            ))
          ) : (
            <div className="no-results">
              <h3>No posts found</h3>
              <p>Try adjusting your search criteria</p>
            </div>
          )}
        </div>
      </main>

      <footer className="app-footer">
        <p>Data provided by <a href="https://jsonplaceholder.typicode.com" target="_blank" rel="noopener noreferrer">JSONPlaceholder</a></p>
      </footer>
    </div>
  );
}

export default App;