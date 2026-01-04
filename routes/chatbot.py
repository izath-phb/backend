from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from sqlalchemy import func
from extensions import db
from models.chatbot_knowledge import ChatbotKnowledge
from models.chatbot_message import ChatbotMessage

chatbot = Blueprint('chatbot', __name__)


def find_answer(user_question):
    result = ChatbotKnowledge.query.filter(
        ChatbotKnowledge.question.ilike(f"%{user_question}%")
    ).first()

    if result:
        return result.answer, result.category
    else:
        return "Maaf, saya belum memiliki jawaban untuk pertanyaan tersebut.", "unknown"


@chatbot.route('/ask', methods=['POST'])
@jwt_required()
def ask_chatbot():
    user_id = get_jwt_identity()['id']
    data = request.json

    user_message = data.get('message')
    if not user_message:
        return jsonify({"message": "Message is required"}), 400

    bot_reply, category = find_answer(user_message)

    chat = ChatbotMessage(
        user_id=user_id,
        user_message=user_message,
        bot_reply=bot_reply
    )

    db.session.add(chat)
    db.session.commit()

    return jsonify({
        "user_message": user_message,
        "bot_reply": bot_reply,
        "category": category
    }), 200
