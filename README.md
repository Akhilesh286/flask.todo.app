# Todo app with flask 
This is a todo app build using flask sqlachemy and sqlite for database 
For design i used bootsrap 

This is a login based todo saver you can createa user and add todos it will save them on database 
This also comes with basic **CRUD** operations 

* CREATE
* READ
* UPDATE
* DELETE

## install guide

<pre>
  <code>
git clone https://github.com/Akhilesh286/flask.todo.app.git
cd flask.todo.app
  </code>
</pre>
installing depentancies
<pre>
  <code>
pip install requerments.txt
flask db init
flask db migrate -m "todo app"
flask db upgrade
  </code>
</pre>

<pre>
  <code>
python3 app.py
  </code>
</pre>

## screenshot

![preview](./todo-preview.png)
