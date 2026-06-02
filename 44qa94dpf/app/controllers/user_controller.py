from flask import jsonify
from bson.objectid import ObjectId
from flask import request
from db import db

user_collection=db["users"]
def get_users():
    users=[]
    users_list=user_collection.find()
    for user in users_list:
        user["_id"]=str(user["_id"])
        users.append(user)                                                                                     
    return jsonify(users)


def add_users():
    data = request.get_json()
    
    user = {
        "name": data.get("name"),
        "email": data.get("email")
    }
    
    user_collection.insert_one(user)
    return "user inserted successfully"


def get_user_byid(id):
    user=user_collection.find_one(ObjectId(id))
    if user:
        user["_id"]=str(user["_id"])
        return jsonify(user)
    return jsonify({'message':"user not found"})

def update_user(id):
    data=request.get_json();
    updated_data={
        "name":data.get("name"),
        "email":data.get("email")           
    }
    user_collection.update_one({"_id":ObjectId(id)},{"$set":updated_data})
    return jsonify({'message':"user updated successfully"})

def delete_user(id):
    user_collection.delete_one({"_id":ObjectId(id)})
    return jsonify({'message':"user deleted"})
