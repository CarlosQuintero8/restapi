import React from 'react';
import './SearchBar.css';

const SearchBar = ({ 
  searchTerm, 
  onSearchChange, 
  selectedUser, 
  onUserChange, 
  users 
}) => {
  return (
    <div className="search-bar">
      <div className="search-controls">
        <div className="search-input-group">
          <input
            type="text"
            placeholder="🔍 Search posts by title or content..."
            value={searchTerm}
            onChange={(e) => onSearchChange(e.target.value)}
            className="search-input"
          />
        </div>
        
        <div className="filter-group">
          <select
            value={selectedUser}
            onChange={(e) => onUserChange(e.target.value)}
            className="user-filter"
          >
            <option value="">👥 All Users</option>
            {users.map(user => (
              <option key={user.id} value={user.id}>
                {user.name}
              </option>
            ))}
          </select>
        </div>
        
        {(searchTerm || selectedUser) && (
          <button
            onClick={() => {
              onSearchChange('');
              onUserChange('');
            }}
            className="clear-filters"
          >
            ✕ Clear
          </button>
        )}
      </div>
    </div>
  );
};

export default SearchBar;