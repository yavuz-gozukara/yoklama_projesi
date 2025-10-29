import os

class Config:
    SECRET_KEY = '' # python -c 'import secrets; print(secrets.token_hex())'
    SQLALCHEMY_DATABASE_URI = 'postgresql+psycopg2://username:password@localhost:port/dbname'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = 'uploads'
    ALLOWED_EXTENSIONS = {'csv', 'xlsx', 'xls'}
    MAX_ABSENCE_PERCENTAGE = 30
    QR_REFRESH_SECONDS = 5
    QR_REFRESH_INTERVAL = 5
    QR_CODE_DURATION = 30
