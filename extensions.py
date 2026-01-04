from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager

import firebase_admin
from firebase_admin import credentials

db = SQLAlchemy()
jwt = JWTManager()

@jwt.token_in_blocklist_loader
def check_if_token_revoked(jwt_header, jwt_payload):
    from models.jwt_blacklist import JWTBlacklist
    return JWTBlacklist.query.filter_by(jti=jwt_payload['jti']).first() is not None

# =========================
# FIREBASE ADMIN INIT
# =========================
if not firebase_admin._apps:
    cred = credentials.Certificate("firebase-service-account.json")
    firebase_admin.initialize_app(cred)
