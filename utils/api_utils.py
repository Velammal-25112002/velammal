import json
from playwright.sync_api import APIRequestContext

class ApiUtils:
    """Utility class for common API operations."""

    @staticmethod
    def post(request: APIRequestContext, url: str, **kwargs):
        """
        Send POST request using keyword arguments.
        Automatically converts 'payload' to JSON if provided.
        """
        if "payload" in kwargs:
            kwargs["data"] = json.dumps(kwargs.pop("payload"))
        return request.post(url, **kwargs)

    @staticmethod
    def put(request: APIRequestContext, url: str, **kwargs):
        """
        Send PUT request using keyword arguments.
        Automatically converts 'payload' to JSON if provided.
        """
        if "payload" in kwargs:
            kwargs["data"] = json.dumps(kwargs.pop("payload"))
        return request.put(url, **kwargs)
