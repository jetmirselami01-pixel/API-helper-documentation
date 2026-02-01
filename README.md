# API Helper

A simple, lightweight Python library that makes HTTP API requests easier and more intuitive.

## Overview

API Helper simplifies common HTTP operations by providing a clean, Pythonic interface for making API requests. Instead of dealing with verbose `requests` syntax, you can make API calls with minimal code while maintaining full control over headers, parameters, and request configuration.

## Features

- **Simple interface** for GET, POST, PUT, and DELETE requests
- **Base URL support** to avoid repeating the same URL
- **Automatic JSON parsing** of responses
- **Default headers** that apply to all requests
- **Quick helper functions** for one-off requests
- **Response inspection** with easy access to status codes and headers
- **Built-in error handling** with clear exception messages

## Installation

### Requirements
- Python 3.6 or higher
- `requests` library

### Install dependencies

```bash
pip install requests
```

### Using the library

1. Download `api_helper.py` to your project directory
2. Import it in your Python script:

```python
from api_helper import APIHelper, quick_get
```

## Quick Start

### Basic GET request

```python
from api_helper import APIHelper

# Create an API helper instance
api = APIHelper()

# Make a GET request
response = api.get("https://api.github.com/users/octocat")

# Access the response data
print(response['login'])  # Output: octocat
print(response['name'])   # Output: The Octocat
```

### Using a base URL

```python
# Set a base URL to avoid repetition
api = APIHelper(base_url="https://api.github.com")

# Now you only need to specify the endpoint
user = api.get("/users/octocat")
repos = api.get("/users/octocat/repos")
```

### Quick helper functions

```python
from api_helper import quick_get

# Make a one-off request without creating an instance
response = quick_get("https://api.github.com/users/octocat")
print(response['name'])
```

## Documentation

- [API Reference](docs/api-reference.md) - Detailed documentation of all classes and methods
- [Tutorial](docs/tutorial.md) - Step-by-step guide with practical examples
- [Examples](examples.py) - Ready-to-run example scripts

## Use Cases

API Helper is perfect for:

- **Testing APIs** during development
- **Building API clients** for third-party services
- **Data collection** from web APIs
- **Automation scripts** that interact with web services
- **Learning** how to work with REST APIs

## Why API Helper?

**Before (using requests):**
```python
import requests

response = requests.get(
    "https://api.example.com/users/123",
    headers={"Authorization": "Bearer token123"},
    timeout=30
)
response.raise_for_status()
data = response.json()
```

**After (using API Helper):**
```python
from api_helper import APIHelper

api = APIHelper(
    base_url="https://api.example.com",
    headers={"Authorization": "Bearer token123"}
)
data = api.get("/users/123")
```

## Contributing

This project was created as a demonstration of technical writing and Python development skills. Feel free to suggest improvements or additional features.

## License

This project is available for educational and portfolio purposes.

## Author

Created by Jetmir Selami as part of a technical writing portfolio.

## Support

For questions or feedback about this documentation, please contact jetmirselami01@gmail.com.
