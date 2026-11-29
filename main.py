from flask import Flask, render_template, request,redirect,url_for
from pymongo import MongoClient

app = Flask(__name__)

mongo_client = MongoClient("mongodb://localhost:27017/")
expenses = mongo_client["expense_tracker"]["expenses"]

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/home_page", methods=["GET", "POST"])
def home_page():
    if request.method == "POST":
        

        expense = {
            "expense_name": request.form.get("expense_name"),
            "amount_spend": request.form.get("amount_spend"),
            "category": request.form.get("category"),
        }
        expenses.insert_one(expense)
        return redirect(url_for("home_page",expense=expense))
    expense=request.args.get("expense")    
    return render_template("dashbord.html",user_name=expense)


if __name__ == "__main__":
    app.run(debug=True)