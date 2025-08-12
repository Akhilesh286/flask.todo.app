from flask import redirect,render_template,request,Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_bcrypt import Bcrypt
from flask_login import LoginManager,UserMixin,login_user,logout_user,current_user,login_required
from models import db,User,Task 
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.secret_key = 'hidden gem'
db.init_app(app)
migrate = Migrate(app,db)

login_manager = LoginManager()
login_manager.init_app(app)

@login_manager.user_loader
def load_usr(id):
    return User.query.get(id)

bcrypt = Bcrypt(app)

@app.route('/')
def index():
    usr = current_user.is_authenticated
    if usr:
        return redirect("/home")
    return render_template('index.html',is_login=False)

@login_required
@app.route('/home')
def home():
    usr = current_user
    return render_template('home.html',tasks=usr.tasks,is_update=False)




@app.route('/login',methods=["GET","POST"])
def login_usr():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter(User.email==email).first()

        auth = bcrypt.check_password_hash(user.password,password)
        if auth:
            return redirect(f"/login/{user.id}")


    return render_template('index.html',is_login=True)

@app.route('/logout')
def logout():
    logout_user()
    return redirect("/")

@app.route('/create',methods=["GET","POST"])
def create():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        email = request.form["email"]

        hash_pass = bcrypt.generate_password_hash(password)
    
        user = User(username=username,password=hash_pass,email=email)
        
        db.session.add(user)
        db.session.commit()

    return render_template('index.html',is_login=False)

@app.route('/login/<int:id>')
def login(id):
    user = User.query.get(id)
    print(user)
    login_user(user)
    return redirect('/')



@login_required
@app.route("/add_tsk",methods=["GET","POST"])
def add_task():
    user = current_user
    if request.method == "POST":
        title = request.form["title"]
        discription = request.form["discription"]
        date = request.form["date"]

        date_obj = datetime.strptime(date, "%Y-%m-%d")
        completed = False
        usr_id = user.id

        task = Task(title=title,description=discription,due_date=date_obj,completed=completed,user_id=usr_id)

        db.session.add(task)
        db.session.commit()

        return redirect("/")
    
    return redirect("/home")


@login_required
@app.route("/tsk_update/<int:id>",methods=["GET","POST"])
def tsk_update(id):
    task = Task.query.get(id)
    if request.method == "GET":
        return render_template("home.html",is_update=True,tsk=task)
    elif request.method == "POST":
        task.title = request.form["title"]
        task.description = request.form["discription"]
        date = request.form["date"]

        task.date_obj = datetime.strptime(date, "%Y-%m-%d")
        task.completed = False
        
        db.session.commit()

    return redirect("/home")

@login_required
@app.route("/tsk_delete/<int:id>",methods=["GET","POST"])
def tsk_delete(id):
    task = Task.query.get(id)
    db.session.delete(task)
    db.session.commit()
    return redirect("/home")
if __name__ == "__main__":
    app.run(debug=True)