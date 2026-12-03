"""Habit Tracker (Pixela)

Tracks daily coding hours as a graph on pixe.la using its REST API.
Run the script once a day and enter how many hours you coded.
"""
import os
from datetime import datetime

import requests
from dotenv import load_dotenv

load_dotenv()

PIXELA_ENDPOINT = "https://pixe.la/v1/users"
USERNAME = os.environ["PIXELA_USERNAME"]
TOKEN = os.environ["PIXELA_TOKEN"]
GRAPH_ID = os.environ.get("PIXELA_GRAPH_ID", "graph1")

headers = {"X-USER-TOKEN": TOKEN}


def create_user():
    """One-time step: create a Pixela user (POST)."""
    user_params = {
        "token": TOKEN,
        "username": USERNAME,
        "agreeTermsOfService": "yes",
        "notMinor": "yes",
    }
    response = requests.post(url=PIXELA_ENDPOINT, json=user_params)
    print(response.text)


def create_graph():
    """One-time step: create the graph (POST with auth header)."""
    graph_config = {
        "id": GRAPH_ID,
        "name": "Coding Graph",
        "unit": "hour",
        "type": "float",
        "color": "ajisai",
    }
    response = requests.post(url=f"{PIXELA_ENDPOINT}/{USERNAME}/graphs", json=graph_config, headers=headers)
    print(response.text)


def add_pixel(hours: str, date: datetime):
    """Add today's value to the graph (POST)."""
    pixel_data = {"date": date.strftime("%Y%m%d"), "quantity": hours}
    response = requests.post(url=f"{PIXELA_ENDPOINT}/{USERNAME}/graphs/{GRAPH_ID}", json=pixel_data, headers=headers)
    print(response.text)


def update_pixel(hours: str, date: datetime):
    """Change the value of an existing day (PUT)."""
    url = f"{PIXELA_ENDPOINT}/{USERNAME}/graphs/{GRAPH_ID}/{date.strftime('%Y%m%d')}"
    response = requests.put(url=url, json={"quantity": hours}, headers=headers)
    print(response.text)


def delete_pixel(date: datetime):
    """Remove a day from the graph (DELETE)."""
    url = f"{PIXELA_ENDPOINT}/{USERNAME}/graphs/{GRAPH_ID}/{date.strftime('%Y%m%d')}"
    response = requests.delete(url=url, headers=headers)
    print(response.text)


if __name__ == "__main__":
    today = datetime.now()
    add_pixel(input("How many hours did you code today? "), today)
