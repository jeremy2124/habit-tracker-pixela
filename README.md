# Habit Tracker (Pixela)

A Python script that tracks how many hours I code every day and shows it as a GitHub-style heat-map graph on [pixe.la](https://pixe.la). It talks to the Pixela **REST API** and uses all main HTTP methods.

## Features

- `POST` – create a user, a graph and a new daily entry
- `PUT` – update the value of a day
- `DELETE` – remove a day
- Authentication with a token in the request header (`X-USER-TOKEN`)
- Username and token loaded from environment variables

## Tech stack

Python, Requests, REST API (Pixela), python-dotenv

## Setup

```bash
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and choose your own username and token (the `.env` file is ignored by Git). Run `create_user()` and `create_graph()` once, then:

```bash
python main.py
```

## Kurzbeschreibung (Deutsch)

Python-Skript, das meine täglichen Programmierstunden über die Pixela-API als Grafik speichert. Ich habe dabei alle wichtigen HTTP-Methoden (GET, POST, PUT, DELETE), Header und Token-Authentifizierung geübt.

---

Built as part of the Udemy course *100 Days of Code: The Complete Python Pro Bootcamp*.
