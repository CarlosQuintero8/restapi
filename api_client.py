#!/usr/bin/env python3
"""
JSONPlaceholder API Client

This script demonstrates how to interact with the JSONPlaceholder REST API,
which is a free fake API for testing and prototyping.

JSONPlaceholder provides endpoints for:
- Posts (/posts)
- Comments (/comments) 
- Albums (/albums)
- Photos (/photos)
- Todos (/todos)
- Users (/users)

The API supports GET, POST, PUT, PATCH, and DELETE requests.
"""

import requests
import json
from typing import Dict, List, Optional

class JSONPlaceholderClient:
    """Client for interacting with JSONPlaceholder API"""
    
    BASE_URL = "https://jsonplaceholder.typicode.com"
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'Content-Type': 'application/json',
            'User-Agent': 'Python-API-Client/1.0'
        })
    
    def get_posts(self, post_id: Optional[int] = None) -> Dict:
        """
        Retrieve posts from the API
        
        Args:
            post_id: Optional specific post ID to retrieve
            
        Returns:
            Dict containing the API response data
        """
        try:
            if post_id:
                url = f"{self.BASE_URL}/posts/{post_id}"
            else:
                url = f"{self.BASE_URL}/posts"
            
            response = self.session.get(url)
            
            # Handle different HTTP status codes
            if response.status_code == 200:
                return {
                    'success': True,
                    'data': response.json(),
                    'status_code': response.status_code
                }
            elif response.status_code == 404:
                return {
                    'success': False,
                    'error': 'Post not found',
                    'status_code': response.status_code
                }
            else:
                return {
                    'success': False,
                    'error': f'HTTP {response.status_code}: {response.text}',
                    'status_code': response.status_code
                }
                
        except requests.exceptions.ConnectionError:
            return {
                'success': False,
                'error': 'Connection error - check your internet connection',
                'status_code': None
            }
        except requests.exceptions.Timeout:
            return {
                'success': False,
                'error': 'Request timeout',
                'status_code': None
            }
        except Exception as e:
            return {
                'success': False,
                'error': f'Unexpected error: {str(e)}',
                'status_code': None
            }
    
    def create_post(self, title: str, body: str, user_id: int) -> Dict:
        """
        Create a new post via POST request
        
        Args:
            title: Post title
            body: Post content
            user_id: ID of the user creating the post
            
        Returns:
            Dict containing the API response data
        """
        try:
            url = f"{self.BASE_URL}/posts"
            
            post_data = {
                'title': title,
                'body': body,
                'userId': user_id
            }
            
            response = self.session.post(url, json=post_data)
            
            if response.status_code == 201:
                return {
                    'success': True,
                    'data': response.json(),
                    'status_code': response.status_code,
                    'message': 'Post created successfully'
                }
            else:
                return {
                    'success': False,
                    'error': f'HTTP {response.status_code}: {response.text}',
                    'status_code': response.status_code
                }
                
        except requests.exceptions.ConnectionError:
            return {
                'success': False,
                'error': 'Connection error - check your internet connection',
                'status_code': None
            }
        except Exception as e:
            return {
                'success': False,
                'error': f'Unexpected error: {str(e)}',
                'status_code': None
            }
    
    def extract_post_info(self, posts_data: List[Dict]) -> List[Dict]:
        """
        Extract specific information from posts data
        
        Args:
            posts_data: List of post dictionaries from API
            
        Returns:
            List of dictionaries with extracted information
        """
        extracted_info = []
        
        for post in posts_data:
            info = {
                'id': post.get('id'),
                'title': post.get('title', '').title(),
                'user_id': post.get('userId'),
                'word_count': len(post.get('body', '').split()),
                'title_length': len(post.get('title', ''))
            }
            extracted_info.append(info)
        
        return extracted_info


def main():
    """Main function to demonstrate API usage"""
    
    print("=== JSONPlaceholder API Client Demo ===\n")
    
    # Initialize the client
    client = JSONPlaceholderClient()
    
    # 1. GET Request - Retrieve posts
    print("1. Retrieving all posts...")
    posts_response = client.get_posts()
    
    if posts_response['success']:
        posts_data = posts_response['data']
        print(f"✓ Successfully retrieved {len(posts_data)} posts")
        
        # Process and extract specific information
        print("\n2. Processing and extracting information...")
        extracted_info = client.extract_post_info(posts_data[:5])  # First 5 posts
        
        print("Extracted information from first 5 posts:")
        for info in extracted_info:
            print(f"  Post {info['id']}: '{info['title']}' "
                  f"(User: {info['user_id']}, Words: {info['word_count']})")
    else:
        print(f"✗ Failed to retrieve posts: {posts_response['error']}")
        return
    
    # Get a specific post
    print("\n3. Retrieving specific post (ID: 1)...")
    single_post = client.get_posts(post_id=1)
    
    if single_post['success']:
        post = single_post['data']
        print(f"✓ Post Title: {post['title']}")
        print(f"  User ID: {post['userId']}")
        print(f"  Body preview: {post['body'][:100]}...")
    else:
        print(f"✗ Failed to retrieve post: {single_post['error']}")
    
    # 4. POST Request - Create new post
    print("\n4. Creating a new post...")
    new_post_response = client.create_post(
        title="My Test Post",
        body="This is a test post created by the Python API client. It demonstrates how to send POST requests to the JSONPlaceholder API.",
        user_id=1
    )
    
    if new_post_response['success']:
        new_post = new_post_response['data']
        print(f"✓ {new_post_response['message']}")
        print(f"  New Post ID: {new_post['id']}")
        print(f"  Title: {new_post['title']}")
    else:
        print(f"✗ Failed to create post: {new_post_response['error']}")
    
    # Test error handling
    print("\n5. Testing error handling (invalid post ID)...")
    invalid_post = client.get_posts(post_id=999999)
    
    if not invalid_post['success']:
        print(f"✓ Error handling works: {invalid_post['error']} "
              f"(Status: {invalid_post['status_code']})")
    
    print("\n=== Demo completed ===")


if __name__ == "__main__":
    main()