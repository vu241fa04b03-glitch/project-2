from flask import Blueprint
from app.controllers.user_controller import get_users,get_user_byid,add_users,delete_user,update_user

user_bp=Blueprint('user',__name__)

user_bp.route('/',methods=["GET"])(get_users)
user_bp.route('/<id>',methods=["GET"])(get_user_byid)
user_bp.route('/',methods=["POST"])(add_users)
user_bp.route('/<id>',methods=["PUT"])(update_user)
user_bp.route('/<id>',methods=["DELETE"])(delete_user)

