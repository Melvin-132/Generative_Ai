# CodeCraftHub

A simple personalized learning platform API built with Python and Flask. It allows developers to track courses they want to learn using a JSON file for data storage.

## Prerequisites
- Python 3.x
- Flask

## Run Steps
1. Install dependencies:
   `pip install -r requirements.txt`
2. Run the application:
   `python app.py`
3. The API will be available at `http://127.0.0.1:5000`

## API Endpoints
- `GET /api/courses` - List all courses
- `GET /api/courses/<id>` - Get a specific course
- `POST /api/courses` - Create a new course
- `PUT /api/courses/<id>` - Update a course entirely
- `PATCH /api/courses/<id>/status` - Update only the status of a course
- `DELETE /api/courses/<id>` - Delete a course

## Troubleshooting
- Ensure no other process is running on port 5000.
- Verify that the `data/courses.json` file exists and contains at least `[]`.