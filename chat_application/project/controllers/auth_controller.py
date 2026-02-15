# from flask import Blueprint,request,render_template,jsonify
# from flask_jwt_extended import create_access_token
# from ..models.user_model import USERS
#
# auth_bp = Blueprint('auth_bp',__name__,url_prefix='/auth')
#
#
# @auth_bp.route('/login')
# def login():
#     data = request.get_json()
#     username  = data.get('user')
#     password = data.get('password')
#
#     user = next((user for user in USERS if user.username ==username and user.password == password), None)
#
#     if not user:
#         return jsonify(({"msg":"Invalid username /password"})),401
#
#     # create jwt token
#     token = create_access_token(
#         identity = username,
#         additional_claims ={"role":user.role}
#     )
#     return jsonify({"token":token})

from flask import Blueprint, request, jsonify, render_template,redirect,url_for,make_response,flash
from flask_jwt_extended import (
 create_access_token,create_refresh_token,set_access_cookies,set_refresh_cookies,
 unset_access_cookies,jwt_required,get_jwt_identity
)
from sqlalchemy.sql.functions import user

from ..extension import db
from ..models.user_model import User

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")



#---------------Register-----------------------#

@auth_bp.route("/register", methods=["Get", "POST"])
def register():
    if request.method == "GET":
        return render_template("register.html")
    data = request.form or (request.get_json(silent=True) or {})
    username = data.get("username")
    password = data.get("password")
    email = data.get("email")

    if not username or not password or not email:
        return "Invalid username/password", 401
    if User.query.filter_by(email=email).first():
        return "Eamil already registered",409

    user = User(username=username,email=email, role="USER")
    user.set_password(password)

    db.session.add(user)
    db.session.commit()

    # flash(
    #     f"User {username} successfully registered, Email :{email} "
    # )
    return redirect(url_for("auth.login"))


#-------------------login-----------------------#

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html")

    # POST: accept JSON OR form
    data = request.get_json(silent=True) or request.form
    email = data.get("email")
    password = data.get("password")

    # user = next((u for u in User if u.username == username and u.password == password), None)
    user = User.query.filter_by(email=email).first()

    if not user or not user.check_password(password):
        return "Invalid username or password", 401

    access_token = create_access_token(
        identity = str(user.id),
        additional_claims = {"role":"USER"}
    )
    refresh_token = create_refresh_token(identity = str(user.id))

    resp = make_response(redirect(url_for("home.dashboard")))
    set_access_cookies(resp,access_token)
    set_refresh_cookies(resp,refresh_token)

    return resp




# ---------- REFRESH (get new access token using refresh cookie) ----------
@auth_bp.route("/refresh", methods=["POST"])
@jwt_required(refresh=True)
def refresh():
    user_id = get_jwt_identity()
    user = User.query.filter_by(id=user_id).first()

    access_token = create_access_token(
        identity = str(user.id),
        additional_claims = {"role":User.role}
    )
    resp = jsonify({"msg": "access token refreshed"})
    set_access_cookies(resp,access_token)
    return resp


# @auth_bp.route("/logout", methods=["GET"])
# def logout():
#     resp = make_response(redirect(url_for("auth.login")))
#     unset_jwt_cookies(resp)
#     return resp

@auth_bp.route("/logout", methods=["GET"])
def logout():
    resp = make_response(redirect(url_for("auth.login")))
    unset_access_cookies(resp)
    return resp



