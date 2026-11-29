from flask import request,render_template,Flask
from pymongo import MongoClient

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
    user_income=request.form.get("user_imcome")
    user_email=request.form.get("user_email")
    store_user_data(data_location=data_location("user"),
                    user_name=user_name,
                    user_income=user_income,
                    user_email=user_email
                    )
    return render_template("completed.html",user_name=user_name)





def data_location(type):
    client=MongoClient("mongodb://localhost:27017/")

    db = client["expense_tracker"]

    expenses = db[type]

    return expenses

def store_user_data(data_location,user_name,user_income,user_email):
    new_user={
        "user_name":user_name,
        "user_income":user_income,
        "user_email":user_email
    }
    data_location.insert_one(new_user)
    return 


















if __name__=="__main__":
    app.run(debug=True)