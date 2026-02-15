from flask import Flask,Blueprint,render_template
from flask_jwt_extended import jwt_required,get_jwt_identity
from ..models.user_model import User

chat_bp = Blueprint('chat',__name__)

@chat_bp.route('/chat')
@jwt_required()
def chat():
    current_user_id = int(get_jwt_identity())
    users = User.query.filter(User.id != current_user_id).all()
    print(users)

    return render_template(
        "chat.html",
        current_user = current_user_id,
        users = users
    )

