"""
Điểm vào ứng dụng WorkSync bằng file app/main.py
Chạy: python app/main.py
"""
import os
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from dotenv import load_dotenv
from app import create_app

# Load environment variables
load_dotenv()

# Create Flask app
app = create_app()

if __name__ == '__main__':
    host = os.getenv('HOST', '0.0.0.0')
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('DEBUG', 'True') == 'True'
    
    print("\n" + "="*60)
    print("🚀 Starting WorkSync - Staff Shift Planner")
    print("📋 Ứng dụng Quản lý Ca làm việc & Công")
    print("="*60)
    print(f"🌐 Server: http://{host}:{port}")
    print(f"📝 Mode: {'Development' if debug else 'Production'}")
    print("="*60 + "\n")
    
    app.run(host=host, port=port, debug=debug)
