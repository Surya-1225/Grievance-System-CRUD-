from flask import Flask, render_template, request,redirect,url_for

from datetime import datetime
from pymongo import MongoClient
from bson.objectid import ObjectId

backend = Flask(__name__)

# client db setuo
client = MongoClient("mongodb://localhost:27017/")
db =client["Grievance_db"]
collection = db["grievances"]
# ==================================

@backend.route("/")
def index():
   grievances = collection.find()
   return render_template("index.html", grievances = grievances)

@backend.route("/add", methods = ["GET", "POST"])
def add():
    if request.method == "POST":
        data = {
            "name": request.form["name"],
            "subject" : request.form["subject"],
            "description": request.form["description"],
            "date": datetime.now()
        }
        collection.insert_one(data)
        return redirect(url_for("index"))
    return render_template("add.html")


@backend.route("/edit/<id>",methods = ["GET", "POST"])
def edit(id):
    grievance = collection.find_one({"_id":ObjectId(id)})
    if request.method == "POST":
        update_data ={
        "name": request.form["name"],
            "subject" : request.form["subject"],
            "description": request.form["description"]

    }
        collection.update_one({"_id": ObjectId(id)}, {"$set": update_data})
        return redirect(url_for("index"))
    return render_template("edit.html", grievance=grievance)
    
@backend.route("/delete/<id>")
def delete(id):
    collection.delete_one({"_id": ObjectId(id)})
    return redirect(url_for("index"))

if __name__ =="__main__":
    backend.run(debug=True)
