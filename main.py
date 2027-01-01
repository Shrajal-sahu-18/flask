from flask import Flask ,render_template,request

app = Flask(__name__)

@app.route("/")
def hello_world():
    return render_template("index.html")

@app.route("/login",methods =["GET","POST"])
def login():
    if request.method == "POST":
        print("Mehtod is Post")
        username = request.form["username"]
        password = request.form["password"]
        return f"<p>Welcome {username}!</p>"
    