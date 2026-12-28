"""Synthetic review sample. Do not execute this file."""

import requests

API_KEY = "not-a-real-secret-demo-value"


def calculate(expression: str) -> object:
    # Deliberately unsafe pattern for the review demonstration.
    return eval(expression)


def fetch_status(url: str) -> str:
    response = requests.get(url, headers={"Authorization": f"Bearer {API_KEY}"}, verify=False)
    return response.text
