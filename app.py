from flask import Flask, jsonify, request
from database import add_task, get_tasks, update_task, delete_task,get_task,connect_db
app = Flask(__name__)
connect_db()

@app.route('/tasks', methods=['POST'])
def add_task_db():
    if not request.is_json:
        return jsonify({"error": "json is required"}), 400
    data = request.json
    title = data.get('title')
    result = add_task(title)
    if result == 0:
        return ({"error": "error adding data"})
    return ({"message": 'task added'})
    

@app.route("/tasks")
def tasks():
    return jsonify(get_tasks())

@app.route("/tasks/<int:id>", methods=["PUT"])
def update_status(id):
    result = update_task(id)
    if result == 0:
        return ({"error": "no task found with this ID"})
    return ({"message": 'task updated'})

@app.route("/tasks/<int:id>", methods=['DELETE'])
def delete_task_db(id):
    result = delete_task(id)
    if result == 0:
        return ({"error": "no task found with this ID"})
    return ({"message": 'task deleted'})

@app.route("/tasks/<int:id>")
def get_single_task(id):
    return jsonify(get_task(id))

    
if __name__ == "__main__":
    app.run(debug=True)

