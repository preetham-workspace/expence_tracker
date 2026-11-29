from pymongo import MongoClient

client=MongoClient("mongodb://localhost:27017/")

db = client["expense_tracker"]

expenses = db["expenses"]

new_expense={
    "name":"preetham",
    "amount":500
}

expenses._insert_one(new_expense)
