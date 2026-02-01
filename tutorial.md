# API Helper Tutorial

This tutorial will walk you through using the API Helper library with practical, real-world examples.

## Prerequisites

Before starting this tutorial, make sure you have:
- Python 3.6 or higher installed
- The `requests` library installed (`pip install requests`)
- The `api_helper.py` file in your project directory

## Tutorial Overview

1. [Making Your First Request](#making-your-first-request)
2. [Working with Query Parameters](#working-with-query-parameters)
3. [Using Base URLs](#using-base-urls)
4. [Setting Default Headers](#setting-default-headers)
5. [Handling POST Requests](#handling-post-requests)
6. [Error Handling](#error-handling)
7. [Inspecting Responses](#inspecting-responses)

---

## Making Your First Request

Let's start with a simple GET request to the GitHub API to retrieve user information.

**Step 1:** Import the library

```python
from api_helper import APIHelper
```

**Step 2:** Create an APIHelper instance

```python
api = APIHelper()
```

**Step 3:** Make a GET request

```python
response = api.get("https://api.github.com/users/octocat")
print(response)
```

**Step 4:** Access the data

```python
print(f"Username: {response['login']}")
print(f"Name: {response['name']}")
print(f"Public repos: {response['public_repos']}")
```

**Complete example:**

```python
from api_helper import APIHelper

# Create an API helper
api = APIHelper()

# Get GitHub user data
user = api.get("https://api.github.com/users/octocat")

# Display the information
print(f"Username: {user['login']}")
print(f"Name: {user['name']}")
print(f"Bio: {user['bio']}")
print(f"Public Repositories: {user['public_repos']}")
print(f"Followers: {user['followers']}")
```

**Output:**
```
Username: octocat
Name: The Octocat
Bio: None
Public Repositories: 8
Followers: 9999
```

---

## Working with Query Parameters

Many APIs accept query parameters to filter or modify results. Here's how to use them with API Helper.

**Example: Searching GitHub repositories**

```python
from api_helper import APIHelper

api = APIHelper()

# Search for Python repositories
params = {
    "q": "language:python",
    "sort": "stars",
    "order": "desc",
    "per_page": 5
}

results = api.get("https://api.github.com/search/repositories", params=params)

# Display the top repositories
print("Top 5 Python repositories:")
for repo in results['items']:
    print(f"- {repo['name']} ({repo['stargazers_count']} stars)")
```

**Example: Filtering user repositories**

```python
from api_helper import APIHelper

api = APIHelper()

# Get a user's repositories sorted by update date
repos = api.get(
    "https://api.github.com/users/torvalds/repos",
    params={"sort": "updated", "per_page": 3}
)

print("Latest repositories:")
for repo in repos:
    print(f"- {repo['name']}: {repo['description']}")
```

---

## Using Base URLs

When working with the same API repeatedly, you can set a base URL to avoid repetition.

**Without base URL (repetitive):**

```python
api = APIHelper()
user = api.get("https://api.github.com/users/octocat")
repos = api.get("https://api.github.com/users/octocat/repos")
followers = api.get("https://api.github.com/users/octocat/followers")
```

**With base URL (better):**

```python
api = APIHelper(base_url="https://api.github.com")

user = api.get("/users/octocat")
repos = api.get("/users/octocat/repos")
followers = api.get("/users/octocat/followers")
```

**Complete example:**

```python
from api_helper import APIHelper

# Create API helper with base URL
github = APIHelper(base_url="https://api.github.com")

# Get user information
user = github.get("/users/octocat")
print(f"User: {user['login']}")

# Get user's repositories
repos = github.get("/users/octocat/repos", params={"per_page": 5})
print(f"\nRepositories ({len(repos)}):")
for repo in repos:
    print(f"  - {repo['name']}")

# Get user's followers (first 3)
followers = github.get("/users/octocat/followers", params={"per_page": 3})
print(f"\nFollowers ({len(followers)}):")
for follower in followers:
    print(f"  - {follower['login']}")
```

---

## Setting Default Headers

Some APIs require authentication or specific headers. You can set default headers when creating the APIHelper instance.

**Example: API with authentication**

```python
from api_helper import APIHelper

# Create API helper with authentication header
api = APIHelper(
    base_url="https://api.example.com",
    headers={"Authorization": "Bearer your-api-token-here"}
)

# All requests will include the Authorization header
user_data = api.get("/user/profile")
settings = api.get("/user/settings")
```

**Example: Custom accept header**

```python
from api_helper import APIHelper

# Request JSON format explicitly
api = APIHelper(
    base_url="https://api.github.com",
    headers={"Accept": "application/vnd.github.v3+json"}
)

user = api.get("/users/octocat")
```

**Example: Multiple default headers**

```python
from api_helper import APIHelper

api = APIHelper(
    base_url="https://api.example.com",
    headers={
        "Authorization": "Bearer token123",
        "Content-Type": "application/json",
        "User-Agent": "MyApp/1.0"
    }
)

response = api.get("/endpoint")
```

---

## Handling POST Requests

POST requests are used to send data to an API, such as creating new records.

**Example: Sending JSON data**

```python
from api_helper import APIHelper

api = APIHelper(base_url="https://jsonplaceholder.typicode.com")

# Create a new post
new_post = {
    "title": "My First Post",
    "body": "This is the content of my post.",
    "userId": 1
}

response = api.post("/posts", json_data=new_post)

print(f"Created post with ID: {response['id']}")
print(f"Title: {response['title']}")
```

**Example: Updating data with PUT**

```python
from api_helper import APIHelper

api = APIHelper(base_url="https://jsonplaceholder.typicode.com")

# Update an existing post
updated_post = {
    "title": "Updated Title",
    "body": "Updated content here.",
    "userId": 1
}

response = api.put("/posts/1", json_data=updated_post)
print(f"Updated post: {response['title']}")
```

**Example: Deleting data**

```python
from api_helper import APIHelper

api = APIHelper(base_url="https://jsonplaceholder.typicode.com")

# Delete a post
response = api.delete("/posts/1")
print("Post deleted successfully")
```

---

## Error Handling

Always handle potential errors when making API requests.

**Basic error handling:**

```python
from api_helper import APIHelper
import requests

api = APIHelper()

try:
    response = api.get("https://api.github.com/users/nonexistentuser999999")
except requests.exceptions.HTTPError as e:
    print(f"HTTP error occurred: {e}")
except requests.exceptions.RequestException as e:
    print(f"Error occurred: {e}")
```

**Checking specific status codes:**

```python
from api_helper import APIHelper
import requests

api = APIHelper(base_url="https://api.github.com")

try:
    user = api.get("/users/octocat")
    print(f"User found: {user['login']}")
except requests.exceptions.HTTPError as e:
    status_code = api.get_status_code()
    
    if status_code == 404:
        print("User not found")
    elif status_code == 403:
        print("Access forbidden - check your API credentials")
    elif status_code == 500:
        print("Server error - try again later")
    else:
        print(f"HTTP error {status_code}: {e}")
```

**Handling network errors:**

```python
from api_helper import APIHelper
import requests

api = APIHelper()

try:
    response = api.get("https://api.example.com/endpoint")
except requests.exceptions.ConnectionError:
    print("Failed to connect to the API. Check your internet connection.")
except requests.exceptions.Timeout:
    print("The request timed out. The server might be slow.")
except requests.exceptions.RequestException as e:
    print(f"An error occurred: {e}")
```

---

## Inspecting Responses

API Helper provides methods to inspect the last response.

**Checking status codes:**

```python
from api_helper import APIHelper

api = APIHelper()
response = api.get("https://api.github.com/users/octocat")

# Check if the request was successful
if api.get_status_code() == 200:
    print("Request successful!")
    print(f"User: {response['login']}")
```

**Examining response headers:**

```python
from api_helper import APIHelper

api = APIHelper()
response = api.get("https://api.github.com/users/octocat")

# Get all response headers
headers = api.get_headers()

# Check specific headers
print(f"Content-Type: {headers.get('Content-Type')}")
print(f"Rate Limit Remaining: {headers.get('X-RateLimit-Remaining')}")
```

**Complete example with inspection:**

```python
from api_helper import APIHelper

api = APIHelper(base_url="https://api.github.com")

# Make a request
user = api.get("/users/octocat")

# Inspect the response
print("Response Details:")
print(f"Status Code: {api.get_status_code()}")
print(f"Content-Type: {api.get_headers()['Content-Type']}")
print(f"\nUser Data:")
print(f"Username: {user['login']}")
print(f"Name: {user['name']}")
```

---

## Putting It All Together

Here's a complete example that demonstrates multiple features:

```python
from api_helper import APIHelper
import requests

# Create API helper with base URL and headers
github = APIHelper(
    base_url="https://api.github.com",
    headers={"Accept": "application/vnd.github.v3+json"}
)

def get_user_info(username):
    """Get comprehensive information about a GitHub user"""
    try:
        # Get user data
        user = github.get(f"/users/{username}")
        
        # Get user's repositories
        repos = github.get(
            f"/users/{username}/repos",
            params={"sort": "updated", "per_page": 5}
        )
        
        # Display information
        print(f"\n{'='*50}")
        print(f"GitHub User: {user['login']}")
        print(f"{'='*50}")
        print(f"Name: {user['name']}")
        print(f"Bio: {user['bio'] or 'No bio'}")
        print(f"Public Repos: {user['public_repos']}")
        print(f"Followers: {user['followers']}")
        print(f"\nRecent Repositories:")
        for repo in repos:
            print(f"  - {repo['name']}: {repo['description'] or 'No description'}")
        
        # Show API rate limit status
        headers = github.get_headers()
        print(f"\nAPI Rate Limit Remaining: {headers.get('X-RateLimit-Remaining')}")
        
    except requests.exceptions.HTTPError as e:
        if github.get_status_code() == 404:
            print(f"User '{username}' not found")
        else:
            print(f"HTTP error: {e}")
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")

# Test the function
get_user_info("octocat")
get_user_info("torvalds")
```

---

## Next Steps

Now that you've completed this tutorial, you can:

1. **Explore the [API Reference](api-reference.md)** for detailed documentation of all methods
2. **Try the [examples.py](../examples.py)** file for more code samples
3. **Build your own API client** for your favorite web service
4. **Extend the library** with additional features for your specific needs

## Common Use Cases

**Weather API:**
```python
api = APIHelper(base_url="https://api.openweathermap.org/data/2.5")
weather = api.get("/weather", params={"q": "London", "appid": "your-api-key"})
```

**JSON Placeholder (for testing):**
```python
api = APIHelper(base_url="https://jsonplaceholder.typicode.com")
posts = api.get("/posts")
```

**Custom REST API:**
```python
api = APIHelper(
    base_url="https://your-api.com/v1",
    headers={"Authorization": "Bearer your-token"}
)
data = api.get("/endpoint")
```
