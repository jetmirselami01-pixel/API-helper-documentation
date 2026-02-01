# Quick Reference

A quick cheat sheet for common API Helper operations.

## Import

```python
from api_helper import APIHelper, quick_get, quick_post
```

## Creating an Instance

```python
# Basic
api = APIHelper()

# With base URL
api = APIHelper(base_url="https://api.example.com")

# With headers
api = APIHelper(headers={"Authorization": "Bearer token"})

# With timeout
api = APIHelper(timeout=60)

# Everything together
api = APIHelper(
    base_url="https://api.example.com",
    headers={"Authorization": "Bearer token"},
    timeout=60
)
```

## Making Requests

### GET Requests

```python
# Simple GET
response = api.get("https://api.example.com/endpoint")

# GET with endpoint (when using base_url)
response = api.get("/users/123")

# GET with query parameters
response = api.get("/search", params={"q": "python", "limit": 10})

# GET with additional headers
response = api.get("/data", headers={"Accept": "application/json"})
```

### POST Requests

```python
# POST with JSON data
response = api.post("/users", json_data={"name": "John", "email": "john@example.com"})

# POST with form data
response = api.post("/upload", data={"field": "value"})

# POST with headers
response = api.post("/endpoint", json_data=data, headers={"Content-Type": "application/json"})
```

### PUT Requests

```python
# Update with JSON
response = api.put("/users/123", json_data={"name": "Jane"})

# Update with form data
response = api.put("/records/456", data={"status": "active"})
```

### DELETE Requests

```python
# Delete a resource
response = api.delete("/users/123")

# Delete with headers
response = api.delete("/items/456", headers={"X-Custom-Header": "value"})
```

## Quick Helper Functions

```python
# Quick GET (no instance needed)
response = quick_get("https://api.example.com/data")
response = quick_get("https://api.example.com/search", params={"q": "test"})

# Quick POST (no instance needed)
response = quick_post("https://api.example.com/data", json_data={"key": "value"})
```

## Inspecting Responses

```python
# Get status code
status = api.get_status_code()  # Returns: 200, 404, etc.

# Get response headers
headers = api.get_headers()  # Returns: dict of headers

# Check specific header
content_type = headers['Content-Type']
```

## Working with Response Data

```python
# Access response data
response = api.get("/users/123")

# Dictionary access
name = response['name']
email = response['email']

# Safe access with default
bio = response.get('bio', 'No bio available')

# Loop through list responses
users = api.get("/users")
for user in users:
    print(user['name'])
```

## Error Handling

```python
import requests

try:
    response = api.get("/endpoint")
except requests.exceptions.HTTPError as e:
    # HTTP error (4xx, 5xx)
    print(f"HTTP error: {e}")
except requests.exceptions.ConnectionError:
    # Network problem
    print("Connection failed")
except requests.exceptions.Timeout:
    # Request timed out
    print("Request timed out")
except requests.exceptions.RequestException as e:
    # Any other error
    print(f"Error: {e}")
```

## Common Patterns

### API with Authentication

```python
api = APIHelper(
    base_url="https://api.example.com",
    headers={"Authorization": "Bearer your-token-here"}
)
```

### Check Status Before Using Data

```python
response = api.get("/endpoint")
if api.get_status_code() == 200:
    print(response['data'])
else:
    print("Request failed")
```

### Multiple Requests to Same API

```python
github = APIHelper(base_url="https://api.github.com")

user = github.get("/users/octocat")
repos = github.get("/users/octocat/repos")
followers = github.get("/users/octocat/followers")
```

### Pagination

```python
api = APIHelper(base_url="https://api.example.com")

page = 1
while True:
    results = api.get("/items", params={"page": page, "per_page": 100})
    if not results:
        break
    process(results)
    page += 1
```

## HTTP Status Codes

| Code | Meaning |
|------|---------|
| 200 | OK - Request successful |
| 201 | Created - Resource created successfully |
| 204 | No Content - Successful with no response body |
| 400 | Bad Request - Invalid request |
| 401 | Unauthorized - Authentication required |
| 403 | Forbidden - Access denied |
| 404 | Not Found - Resource doesn't exist |
| 500 | Internal Server Error - Server error |
| 503 | Service Unavailable - Server temporarily unavailable |

## Common Use Cases

### GitHub API

```python
github = APIHelper(base_url="https://api.github.com")
user = github.get("/users/octocat")
```

### JSONPlaceholder (Testing)

```python
api = APIHelper(base_url="https://jsonplaceholder.typicode.com")
posts = api.get("/posts")
```

### REST API with Auth

```python
api = APIHelper(
    base_url="https://your-api.com/v1",
    headers={"Authorization": "Bearer token", "Content-Type": "application/json"}
)
data = api.get("/endpoint")
```

## Tips

- Always set a `base_url` when making multiple requests to the same API
- Use default `headers` for authentication tokens
- Handle errors with try/except blocks
- Check `get_status_code()` to verify request success
- Use `params` for query parameters instead of building URLs manually
- The `timeout` parameter prevents requests from hanging indefinitely
