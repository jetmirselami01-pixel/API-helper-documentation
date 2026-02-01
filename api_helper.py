"""
API Helper - A simple Python library for making HTTP requests easier
Jetmir Selami
Version: 1.0.0
"""

import requests
import json
from typing import Dict, Optional, Any
from datetime import datetime


class APIHelper:
    """
    A helper class to simplify HTTP API requests and response handling.
    
    Attributes:
        base_url (str): The base URL for API requests
        headers (dict): Default headers to include in all requests
        timeout (int): Request timeout in seconds
    """
    
    def __init__(self, base_url: str = "", headers: Optional[Dict[str, str]] = None, timeout: int = 30):
        """
        Initialize the APIHelper instance.
        
        Args:
            base_url (str): Base URL for API requests (optional)
            headers (dict): Default headers for all requests (optional)
            timeout (int): Request timeout in seconds (default: 30)
        
        Example:
            >>> api = APIHelper(base_url="https://api.example.com")
            >>> api = APIHelper(headers={"Authorization": "Bearer token123"})
        """
        self.base_url = base_url.rstrip('/')
        self.headers = headers or {}
        self.timeout = timeout
        self.last_response = None
    
    def get(self, endpoint: str, params: Optional[Dict[str, Any]] = None, 
            headers: Optional[Dict[str, str]] = None) -> Dict[str, Any]:
        """
        Make a GET request to the specified endpoint.
        
        Args:
            endpoint (str): API endpoint path
            params (dict): Query parameters (optional)
            headers (dict): Additional headers for this request (optional)
        
        Returns:
            dict: Parsed JSON response
        
        Raises:
            requests.exceptions.RequestException: If the request fails
        
        Example:
            >>> api = APIHelper(base_url="https://api.github.com")
            >>> response = api.get("/users/octocat")
            >>> print(response['login'])
            octocat
        """
        url = self._build_url(endpoint)
        merged_headers = {**self.headers, **(headers or {})}
        
        response = requests.get(url, params=params, headers=merged_headers, timeout=self.timeout)
        self.last_response = response
        response.raise_for_status()
        
        return self._parse_response(response)
    
    def post(self, endpoint: str, data: Optional[Dict[str, Any]] = None,
             json_data: Optional[Dict[str, Any]] = None,
             headers: Optional[Dict[str, str]] = None) -> Dict[str, Any]:
        """
        Make a POST request to the specified endpoint.
        
        Args:
            endpoint (str): API endpoint path
            data (dict): Form data to send (optional)
            json_data (dict): JSON data to send (optional)
            headers (dict): Additional headers for this request (optional)
        
        Returns:
            dict: Parsed JSON response
        
        Raises:
            requests.exceptions.RequestException: If the request fails
        
        Example:
            >>> api = APIHelper(base_url="https://api.example.com")
            >>> response = api.post("/users", json_data={"name": "John", "email": "jetmirselami01@gmail.com"})
        """
        url = self._build_url(endpoint)
        merged_headers = {**self.headers, **(headers or {})}
        
        response = requests.post(url, data=data, json=json_data, 
                                headers=merged_headers, timeout=self.timeout)
        self.last_response = response
        response.raise_for_status()
        
        return self._parse_response(response)
    
    def put(self, endpoint: str, data: Optional[Dict[str, Any]] = None,
            json_data: Optional[Dict[str, Any]] = None,
            headers: Optional[Dict[str, str]] = None) -> Dict[str, Any]:
        """
        Make a PUT request to the specified endpoint.
        
        Args:
            endpoint (str): API endpoint path
            data (dict): Form data to send (optional)
            json_data (dict): JSON data to send (optional)
            headers (dict): Additional headers for this request (optional)
        
        Returns:
            dict: Parsed JSON response
        
        Raises:
            requests.exceptions.RequestException: If the request fails
        """
        url = self._build_url(endpoint)
        merged_headers = {**self.headers, **(headers or {})}
        
        response = requests.put(url, data=data, json=json_data,
                               headers=merged_headers, timeout=self.timeout)
        self.last_response = response
        response.raise_for_status()
        
        return self._parse_response(response)
    
    def delete(self, endpoint: str, headers: Optional[Dict[str, str]] = None) -> Dict[str, Any]:
        """
        Make a DELETE request to the specified endpoint.
        
        Args:
            endpoint (str): API endpoint path
            headers (dict): Additional headers for this request (optional)
        
        Returns:
            dict: Parsed JSON response
        
        Raises:
            requests.exceptions.RequestException: If the request fails
        """
        url = self._build_url(endpoint)
        merged_headers = {**self.headers, **(headers or {})}
        
        response = requests.delete(url, headers=merged_headers, timeout=self.timeout)
        self.last_response = response
        response.raise_for_status()
        
        return self._parse_response(response)
    
    def get_status_code(self) -> Optional[int]:
        """
        Get the status code of the last response.
        
        Returns:
            int: HTTP status code, or None if no request has been made
        
        Example:
            >>> api = APIHelper()
            >>> api.get("https://api.github.com/users/octocat")
            >>> print(api.get_status_code())
            200
        """
        return self.last_response.status_code if self.last_response else None
    
    def get_headers(self) -> Optional[Dict[str, str]]:
        """
        Get the headers from the last response.
        
        Returns:
            dict: Response headers, or None if no request has been made
        """
        return dict(self.last_response.headers) if self.last_response else None
    
    def _build_url(self, endpoint: str) -> str:
        """Build the complete URL from base_url and endpoint."""
        if endpoint.startswith('http://') or endpoint.startswith('https://'):
            return endpoint
        
        if self.base_url:
            return f"{self.base_url}/{endpoint.lstrip('/')}"
        return endpoint
    
    def _parse_response(self, response: requests.Response) -> Dict[str, Any]:
        """Parse the response and return JSON data."""
        try:
            return response.json()
        except json.JSONDecodeError:
            return {"text": response.text, "status_code": response.status_code}


def quick_get(url: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """
    Quick GET request without creating an APIHelper instance.
    
    Args:
        url (str): Full URL to request
        params (dict): Query parameters (optional)
    
    Returns:
        dict: Parsed JSON response
    
    Example:
        >>> from api_helper import quick_get
        >>> response = quick_get("https://api.github.com/users/octocat")
        >>> print(response['name'])
    """
    api = APIHelper()
    return api.get(url, params=params)


def quick_post(url: str, json_data: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """
    Quick POST request without creating an APIHelper instance.
    
    Args:
        url (str): Full URL to request
        json_data (dict): JSON data to send (optional)
    
    Returns:
        dict: Parsed JSON response
    
    Example:
        >>> from api_helper import quick_post
        >>> response = quick_post("https://api.example.com/data", json_data={"key": "value"})
    """
    api = APIHelper()
    return api.post(url, json_data=json_data)
