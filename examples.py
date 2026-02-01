"""
Example usage scripts for API Helper library
"""

from api_helper import APIHelper, quick_get

# Example 1: Simple GET request
print("=" * 50)
print("Example 1: Simple GET Request")
print("=" * 50)

api = APIHelper()
response = api.get("https://api.github.com/users/octocat")
print(f"User: {response['login']}")
print(f"Name: {response['name']}")
print(f"Status Code: {api.get_status_code()}")
print()

# Example 2: Using base URL
print("=" * 50)
print("Example 2: Using Base URL")
print("=" * 50)

github_api = APIHelper(base_url="https://api.github.com")
user = github_api.get("/users/torvalds")
print(f"User: {user['login']}")
print(f"Public Repos: {user['public_repos']}")
print()

# Example 3: Quick GET helper function
print("=" * 50)
print("Example 3: Quick GET Helper")
print("=" * 50)

data = quick_get("https://api.github.com/users/guido")
print(f"User: {data['login']}")
print(f"Bio: {data.get('bio', 'No bio available')}")
print()

# Example 4: GET with query parameters
print("=" * 50)
print("Example 4: GET with Parameters")
print("=" * 50)

api = APIHelper(base_url="https://api.github.com")
repos = api.get("/users/octocat/repos", params={"sort": "updated", "per_page": 3})
print(f"Found {len(repos)} repositories:")
for repo in repos:
    print(f"  - {repo['name']}")
print()

# Example 5: Using custom headers
print("=" * 50)
print("Example 5: Custom Headers")
print("=" * 50)

api = APIHelper(
    base_url="https://api.github.com",
    headers={"Accept": "application/vnd.github.v3+json"}
)
user = api.get("/users/octocat")
print(f"Request successful with custom headers!")
print(f"Response headers include: {list(api.get_headers().keys())[:5]}")
