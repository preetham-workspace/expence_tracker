from flask import request,render_template,Flask

app= Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/login")
def login():
    return render_template("login.html")


@app.route("/data_handeler",methods=["POST"])
def data_handel():
    user_name=request.form.get("user_name")
    
    return render_template("completed.html",user_name=user_name)


if __name__=="__main__":
    app.run(debug=True)