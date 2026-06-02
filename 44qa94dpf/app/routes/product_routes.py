from flask import Blueprint
from app.controllers.user_controller import get_users,get_user_byid,add_users,delete_user,update_user

user_bp=Blueprint('product',__name__)

user_bp.route('/',methods=["GET"])(get_product)
user_bp.route('/<id>',methods=["GET"])(get_user_byid)
user_bp.route('/',methods=["POST"])(add_product)
user_bp.route('/<id>',methods=["PUT"])(update_product)
user_bp.route('/<id>',methods=["DELETE"])(delete_product)

