# Installation Guide

This guide will help you set up and start using the API Helper library.

## System Requirements

- **Python**: Version 3.6 or higher
- **Operating System**: Windows, macOS, or Linux
- **Internet connection**: Required for making API requests

## Step 1: Verify Python Installation

First, check if Python is installed on your system:

```bash
python --version
```

or

```bash
python3 --version
```

You should see output like `Python 3.x.x`. If not, download Python from [python.org](https://www.python.org/downloads/).

## Step 2: Download the Library

Download the `api_helper.py` file and save it to your project directory.

Your project structure should look like this:

```
my_project/
├── api_helper.py
└── your_script.py
```

## Step 3: Install Dependencies

The API Helper library requires the `requests` library. Install it using pip:

```bash
pip install requests
```

or if you have multiple Python versions:

```bash
pip3 install requests
```

**Alternative:** Install from requirements.txt

If you downloaded the complete project, you can install all dependencies at once:

```bash
pip install -r requirements.txt
```

## Step 4: Verify Installation

Create a test file called `test_installation.py`:

```python
from api_helper import APIHelper

api = APIHelper()
response = api.get("https://api.github.com/users/octocat")

print("Installation successful!")
print(f"Test API call returned: {response['login']}")
```

Run the test:

```bash
python test_installation.py
```

You should see:
```
Installation successful!
Test API call returned: octocat
```

## Step 5: Start Using API Helper

You're ready to use API Helper! Here's a quick example:

```python
from api_helper import APIHelper

# Create an instance
api = APIHelper(base_url="https://api.github.com")

# Make a request
user = api.get("/users/octocat")

# Use the data
print(f"Name: {user['name']}")
```

## Troubleshooting

### "ModuleNotFoundError: No module named 'requests'"

**Solution:** Install the requests library:
```bash
pip install requests
```

### "ModuleNotFoundError: No module named 'api_helper'"

**Solution:** Make sure `api_helper.py` is in the same directory as your script, or in a directory on your Python path.

### "ImportError: cannot import name 'APIHelper'"

**Solution:** Check that you're using the correct import statement:
```python
from api_helper import APIHelper
```

### SSL Certificate Errors

**Solution:** Update your version of requests:
```bash
pip install --upgrade requests certifi
```

## Next Steps

Now that you have API Helper installed:

1. Read the [Tutorial](docs/tutorial.md) for step-by-step examples
2. Check the [API Reference](docs/api-reference.md) for complete documentation
3. Run the [examples.py](examples.py) file to see API Helper in action

## Getting Help

If you encounter any issues:

1. Check that Python 3.6+ is installed
2. Verify that the `requests` library is installed
3. Make sure `api_helper.py` is in the correct location
4. Review the error message carefully

For questions about this documentation project, contact [your-email@example.com].
