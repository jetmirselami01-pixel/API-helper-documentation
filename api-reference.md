# API Reference

Complete reference documentation for the API Helper library.

## Table of Contents

- [APIHelper Class](#apihelper-class)
- [Helper Functions](#helper-functions)
- [Response Handling](#response-handling)
- [Error Handling](#error-handling)

---

## APIHelper Class

The main class for making HTTP requests with a persistent configuration.

### Constructor

```python
APIHelper(base_url="", headers=None, timeout=30)
```

Creates a new APIHelper instance with optional default configuration.

**Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `base_url` | str | `""` | Base URL for all requests. Endpoints will be appended to this. |
| `headers` | dict | `None` | Default headers included in all requests. |
| `timeout` | int | `30` | Request timeout in seconds. |

**Returns:** APIHelper instance

**Example:**

```python
# Basic instance
api = APIHelper()

# With base URL
api = APIHelper(base_url="https://api.example.com")

# With authentication headers
api = APIHelper(
    base_url="https://api.example.com",
    headers={"Authorization": "Bearer your-token-here"}
)

# With custom timeout
api = APIHelper(timeout=60)
```

---

### Methods

#### get()

```python
get(endpoint, params=None, headers=None)
```

Make a GET request to retrieve data from an API.

**Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `endpoint` | str | required | API endpoint path or full URL. |
| `params` | dict | `None` | Query parameters to append to the URL. |
| `headers` | dict | `None` | Additional headers for this specific request. |

**Returns:** Dictionary containing the parsed JSON response

**Raises:** `requests.exceptions.RequestException` if the request fails

**Example:**

```python
api = APIHelper(base_url="https://api.github.com")

# Simple GET request
user = api.get("/users/octocat")

# GET with query parameters
repos = api.get("/users/octocat/repos", params={"sort": "updated", "per_page": 5})

# GET with additional headers
data = api.get("/users/octocat", headers={"Accept": "application/json"})
```

---

#### post()

```python
post(endpoint, data=None, json_data=None, headers=None)
```

Make a POST request to send data to an API.

**Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `endpoint` | str | required | API endpoint path or full URL. |
| `data` | dict | `None` | Form data to send in the request body. |
| `json_data` | dict | `None` | JSON data to send in the request body. |
| `headers` | dict | `None` | Additional headers for this specific request. |

**Returns:** Dictionary containing the parsed JSON response

**Raises:** `requests.exceptions.RequestException` if the request fails

**Example:**

```python
api = APIHelper(base_url="https://api.example.com")

# POST with JSON data
response = api.post("/users", json_data={
    "name": "John Doe",
    "email": "john@example.com"
})

# POST with form data
response = api.post("/upload", data={"field": "value"})
```

---

#### put()

```python
put(endpoint, data=None, json_data=None, headers=None)
```

Make a PUT request to update existing data.

**Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `endpoint` | str | required | API endpoint path or full URL. |
| `data` | dict | `None` | Form data to send in the request body. |
| `json_data` | dict | `None` | JSON data to send in the request body. |
| `headers` | dict | `None` | Additional headers for this specific request. |

**Returns:** Dictionary containing the parsed JSON response

**Raises:** `requests.exceptions.RequestException` if the request fails

**Example:**

```python
api = APIHelper(base_url="https://api.example.com")

# Update a user
response = api.put("/users/123", json_data={
    "name": "Jane Doe",
    "email": "jane@example.com"
})
```

---

#### delete()

```python
delete(endpoint, headers=None)
```

Make a DELETE request to remove data.

**Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `endpoint` | str | required | API endpoint path or full URL. |
| `headers` | dict | `None` | Additional headers for this specific request. |

**Returns:** Dictionary containing the parsed JSON response

**Raises:** `requests.exceptions.RequestException` if the request fails

**Example:**

```python
api = APIHelper(base_url="https://api.example.com")

# Delete a user
response = api.delete("/users/123")
```

---

#### get_status_code()

```python
get_status_code()
```

Get the HTTP status code from the last response.

**Parameters:** None

**Returns:** Integer status code, or `None` if no request has been made

**Example:**

```python
api = APIHelper()
api.get("https://api.github.com/users/octocat")

status = api.get_status_code()
print(status)  # Output: 200
```

---

#### get_headers()

```python
get_headers()
```

Get the response headers from the last request.

**Parameters:** None

**Returns:** Dictionary of response headers, or `None` if no request has been made

**Example:**

```python
api = APIHelper()
api.get("https://api.github.com/users/octocat")

headers = api.get_headers()
print(headers['Content-Type'])  # Output: application/json; charset=utf-8
```

---

## Helper Functions

Convenience functions for making one-off requests without creating an APIHelper instance.

### quick_get()

```python
quick_get(url, params=None)
```

Make a quick GET request without instantiating APIHelper.

**Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `url` | str | required | Full URL to request. |
| `params` | dict | `None` | Query parameters. |

**Returns:** Dictionary containing the parsed JSON response

**Example:**

```python
from api_helper import quick_get

response = quick_get("https://api.github.com/users/octocat")
print(response['login'])
```

---

### quick_post()

```python
quick_post(url, json_data=None)
```

Make a quick POST request without instantiating APIHelper.

**Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `url` | str | required | Full URL to request. |
| `json_data` | dict | `None` | JSON data to send. |

**Returns:** Dictionary containing the parsed JSON response

**Example:**

```python
from api_helper import quick_post

response = quick_post("https://api.example.com/data", json_data={"key": "value"})
```

---

## Response Handling

All methods return a dictionary containing the parsed JSON response from the API. If the response cannot be parsed as JSON, the library returns a dictionary with the following structure:

```python
{
    "text": "raw response text",
    "status_code": 200
}
```

**Accessing response data:**

```python
api = APIHelper()
response = api.get("https://api.github.com/users/octocat")

# Access data like a dictionary
print(response['login'])
print(response['name'])
print(response.get('bio', 'No bio available'))
```

---

## Error Handling

API Helper uses the same exceptions as the `requests` library. Common exceptions include:

### requests.exceptions.RequestException

Base exception for all request errors.

**Example:**

```python
from api_helper import APIHelper
import requests

api = APIHelper()

try:
    response = api.get("https://api.example.com/endpoint")
except requests.exceptions.RequestException as e:
    print(f"Request failed: {e}")
```

### Common HTTP Status Errors

- **404 Not Found** - The endpoint doesn't exist
- **401 Unauthorized** - Authentication required or failed
- **403 Forbidden** - You don't have permission to access this resource
- **500 Internal Server Error** - The server encountered an error

**Example with error handling:**

```python
from api_helper import APIHelper
import requests

api = APIHelper(base_url="https://api.github.com")

try:
    user = api.get("/users/nonexistentuser12345")
except requests.exceptions.HTTPError as e:
    if api.get_status_code() == 404:
        print("User not found!")
    else:
        print(f"HTTP error occurred: {e}")
except requests.exceptions.RequestException as e:
    print(f"Error making request: {e}")
```

---

## Best Practices

### Use base_url for multiple requests

```python
# Good - reuse base URL
api = APIHelper(base_url="https://api.example.com")
user = api.get("/users/1")
posts = api.get("/posts")
```

### Set default headers for authentication

```python
# Good - set auth header once
api = APIHelper(
    base_url="https://api.example.com",
    headers={"Authorization": "Bearer your-token"}
)
```

### Always handle errors

```python
# Good - handle potential errors
try:
    response = api.get("/endpoint")
except requests.exceptions.RequestException as e:
    print(f"Request failed: {e}")
```

### Check status codes when needed

```python
response = api.get("/endpoint")
if api.get_status_code() == 200:
    print("Success!")
```
