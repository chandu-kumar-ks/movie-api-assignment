# Movie API Assignment

## Project Overview

This project is a REST API developed using Python Flask and SQLite for managing movie information.

The application supports CRUD operations and provides JSON responses for all API endpoints.

---

## Technologies Used

- Python
- Flask
- SQLite
- SQLAlchemy
- Pytest
- Thunder Client

---

## Features

- Get all movies
- Get movie details
- Add new movie
- Update existing movie
- Delete movie
- Unit Testing
- Integration Testing

---

## API Endpoints

### 1. Get All Movies

GET /allmovie

### 2. Get Movie Details

GET /movie-detail/<id>

### 3. Add Movie

POST /add-movie

Sample JSON:

{
    "title": "Inception",
    "description": "Sci-fi movie"
}

### 4. Update Movie

PUT /update-movie/<id>

### 5. Delete Movie

DELETE /delete-movie/<id>

---

## Project Structure

movie-api/
│
├── app.py
├── extensions.py
├── requirements.txt
├── README.md
│
├── models/
├── routes/
├── tests/
└── screenshots/

---

## Running the Project

### Install Dependencies

pip install -r requirements.txt

### Run Application

python app.py

---

## Running Tests

pytest

---

## Test Results

- Unit Tests Passed
- Integration Tests Passed

---

## Author

K S Chandu Kumar