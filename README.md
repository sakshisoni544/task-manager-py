This is a task manager app created using python

files:
database.py - handles sql connection and stores all methods to add, get, update, delete tasks
app.py - holds all routes and connects to db

routes
/tasks - POST - add task
/tasks - GET - get all tasks
/tasks/<id> - GET - get single task
/tasks/<id> - PUT - update completed status to 1
/tasks/<id> - DELETE - deletes task from table

to run this project:
run app.py file, then you will be able to access routes