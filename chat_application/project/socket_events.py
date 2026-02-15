from flask_socketio import emit, join_room
from flask import request
from flask_jwt_extended import decode_token
from .extension import socketio, db
from .models.message_model import Message


def get_user_id_from_cookie():
    # Flask-JWT-Extended stores access token in this cookie name (cookie mode)
    token = request.cookies.get("access_token_cookie")
    if not token:
        return None

    decoded = decode_token(token)
    # identity is stored in "sub"
    return int(decoded["sub"])


@socketio.on("connect")
def handle_connect():
    user_id = get_user_id_from_cookie()
    if not user_id:
        return False  # reject connection if not logged in

    join_room(str(user_id))  # private room for this user
    print(f"User {user_id} connected")


@socketio.on("private_message")
def handle_private_message(data):
    print("✅ private_message received:", data)
    sender_id = get_user_id_from_cookie()
    if not sender_id:
        return

    receiver_id = int(data.get("receiver_id"))
    content = (data.get("message") or "").strip()
    if not content:
        return

    # save message in DB
    msg = Message(sender_id=sender_id, receiver_id=receiver_id, content=content)
    db.session.add(msg)
    db.session.commit()

    payload = {
        "sender_id": sender_id,
        "receiver_id": receiver_id,
        "message": content
    }

    # send to receiver + sender
    emit("new_message", payload, room=str(receiver_id))
    emit("new_message", payload, room=str(sender_id))
