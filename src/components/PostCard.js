import React from 'react';
import './PostCard.css';

const PostCard = ({ post, userName }) => {
  const truncateText = (text, maxLength) => {
    if (text.length <= maxLength) return text;
    return text.substring(0, maxLength) + '...';
  };

  return (
    <div className="post-card">
      <div className="post-header">
        <span className="post-id">#{post.id}</span>
        <span className="post-author">👤 {userName}</span>
      </div>
      
      <h3 className="post-title">
        {post.title.charAt(0).toUpperCase() + post.title.slice(1)}
      </h3>
      
      <p className="post-body">
        {truncateText(post.body, 120)}
      </p>
      
      <div className="post-footer">
        <span className="word-count">
          📝 {post.body.split(' ').length} words
        </span>
        <span className="user-id">
          User ID: {post.userId}
        </span>
      </div>
    </div>
  );
};

export default PostCard;