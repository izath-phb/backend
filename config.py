import os

class Config:
    SECRET_KEY = "smart-health-sense-secret"
    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:@localhost/smart_health_sense"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    JWT_SECRET_KEY = "jwt-smart-health-sense"
    UPLOAD_FOLDER = "static/uploads"

