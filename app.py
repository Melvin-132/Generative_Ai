from datetime import date
from flask import Flask, jsonify, request
from services.course_store import load_courses, save_courses
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

VALID_STATUSES = {
    "Not Started",
    "In Progress",
    "Completed"
}

def get_next_id(courses):
    if not courses:
        return 1
    return max(course["id"] for course in courses) + 1

def validate_course_data(data):
    required_fields = [
        "name",
        "description",
        "target_completion_date",
        "status"
    ]
    missing_fields = [
        field for field in required_fields
        if field not in data
    ]
    if missing_fields:
        return f"Missing fields: {', '.join(missing_fields)}"
    if data["status"] not in VALID_STATUSES:
        return "Invalid status"
    try:
        date.fromisoformat(data["target_completion_date"])
    except ValueError:
        return "target_completion_date must use YYYY-MM-DD format"
    return None

@app.get("/api/courses")
def list_courses():
    courses = load_courses()
    status = request.args.get("status")
    if status:
        courses = [
            course for course in courses
            if course["status"] == status
        ]
    return jsonify(courses)

@app.get("/api/courses/<int:course_id>")
def get_course(course_id):
    courses = load_courses()
    course = next(
        (course for course in courses if course["id"] == course_id),
        None
    )
    if course is None:
        return jsonify({"error": "Course not found"}), 404
    return jsonify(course)

@app.post("/api/courses")
def create_course():
    data = request.get_json(silent=True) or {}
    error = validate_course_data(data)
    if error:
        return jsonify({"error": error}), 400
    courses = load_courses()
    course = {
        "id": get_next_id(courses),
        "name": data["name"],
        "description": data["description"],
        "target_completion_date": data["target_completion_date"],
        "status": data["status"]
    }
    courses.append(course)
    save_courses(courses)
    return jsonify(course), 201

@app.put("/api/courses/<int:course_id>")
def update_course(course_id):
    data = request.get_json(silent=True) or {}
    error = validate_course_data(data)
    if error:
        return jsonify({"error": error}), 400
    courses = load_courses()
    course = next(
        (course for course in courses if course["id"] == course_id),
        None
    )
    if course is None:
        return jsonify({"error": "Course not found"}), 404
    course.update({
        "name": data["name"],
        "description": data["description"],
        "target_completion_date": data["target_completion_date"],
        "status": data["status"]
    })
    save_courses(courses)
    return jsonify(course)

@app.patch("/api/courses/<int:course_id>/status")
def update_course_status(course_id):
    data = request.get_json(silent=True) or {}
    status = data.get("status")
    if status not in VALID_STATUSES:
        return jsonify({
            "error": "Status must be Not Started, In Progress, or Completed"
        }), 400
    courses = load_courses()
    course = next(
        (course for course in courses if course["id"] == course_id),
        None
    )
    if course is None:
        return jsonify({"error": "Course not found"}), 404
    course["status"] = status
    save_courses(courses)
    return jsonify(course)

@app.delete("/api/courses/<int:course_id>")
def delete_course(course_id):
    courses = load_courses()
    course = next(
        (course for course in courses if course["id"] == course_id),
        None
    )
    if course is None:
        return jsonify({"error": "Course not found"}), 404
    courses.remove(course)
    save_courses(courses)
    return "", 204

@app.route("/api/courses/stats", methods=["GET"])
def get_course_stats():
    courses = load_courses()

    stats = {
        "total_courses": len(courses),
        "by_status": {
            "Not Started": 0,
            "In Progress": 0,
            "Completed": 0
        }
    }

    for course in courses:
        status = course.get("status")

        if status in stats["by_status"]:
            stats["by_status"][status] += 1

    return jsonify(stats), 200

if __name__ == "__main__":
    app.run(debug=True)