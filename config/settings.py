"""
Cấu hình dự án WorkSync - Quản lý ca làm việc
"""
import os
from datetime import timedelta

# Database
DATABASE_URL = "sqlite:///worksync.db"
SQLALCHEMY_TRACK_MODIFICATIONS = False

# Flask
SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key-change-in-production")
DEBUG = os.environ.get("FLASK_ENV") == "development"

# Session
PERMANENT_SESSION_LIFETIME = timedelta(days=7)
SESSION_COOKIE_SECURE = True
SESSION_COOKIE_HTTPONLY = True

# Shift Management
MAX_HOURS_PER_WEEK = 48
SHIFT_TYPES = ["Morning", "Afternoon", "Night"]
SHIFT_HOURS = {
    "Morning": (6, 14),      # 6:00 - 14:00
    "Afternoon": (14, 22),   # 14:00 - 22:00
    "Night": (22, 6),        # 22:00 - 06:00 (next day)
}
