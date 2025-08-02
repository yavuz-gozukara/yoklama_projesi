import os

class Config:
    SECRET_KEY = 'sizin_gizli_anahtarınız_buraya_gelecek'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///site.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = 'uploads'
    ALLOWED_EXTENSIONS = {'csv', 'xlsx', 'xls'}
    MAX_ABSENCE_PERCENTAGE = 30
    QR_REFRESH_SECONDS = 5
    QR_REFRESH_INTERVAL = 5
    QR_CODE_DURATION = 30