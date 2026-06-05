# WorkSync - Ứng dụng Quản lý Ca làm việc & Công

## 📋 Giới thiệu
WorkSync là ứng dụng web quản lý ca làm việc và công cho các công ty hoặc tổ chức. 
Ứng dụng cung cấp hai giao diện: một cho Manager quản lý ca, và một cho Staff xem lịch cá nhân.

## ✨ Tính năng chính

### 👨‍💼 Manager
- ✅ Thêm/quản lý nhân viên
- ✅ Tạo ca làm việc
- ✅ Phân công ca cho nhân viên
- ✅ Duyệt yêu cầu nghỉ phép
- ✅ Tạo báo cáo công theo tháng
- ✅ Quản lý bảng lương

### 👤 Staff (Nhân viên)
- ✅ Xem lịch cá nhân
- ✅ Xác nhận ca làm việc
- ✅ Yêu cầu đổi ca
- ✅ Yêu cầu nghỉ phép
- ✅ Xem bảng lương dự kiến
- ✅ Xem lịch sử nghỉ phép

## 🚀 Hướng dẫn cài đặt

### 1. Kích hoạt Virtual Environment
```bash
# Windows
venv\Scripts\activate.bat

# Linux/Mac
source venv/bin/activate
```

### 2. Cài đặt Dependencies
```bash
pip install -r requirements.txt
```

### 3. Chạy ứng dụng
```bash
python src/main.py
```

Ứng dụng sẽ chạy tại: `http://localhost:5000`

## 📁 Cấu trúc dự án
```
WorkSync/
├── src/                    # Mã nguồn chính
│   ├── manager/           # Module quản lý
│   ├── staff/            # Module nhân viên
│   ├── database/         # Lớp cơ sở dữ liệu
│   ├── utils/            # Các hàm tiện ích
│   └── main.py          # Điểm vào ứng dụng
├── config/               # Tệp cấu hình
│   └── settings.py      # Cấu hình ứng dụng
├── tests/               # Các bài kiểm thử
├── venv/                # Virtual environment
├── requirements.txt     # Danh sách dependency
└── README.md           # Tài liệu này
```

## 🛠️ Technologies
- **Framework:** Flask
- **Database:** SQLite + SQLAlchemy ORM
- **Python:** 3.10+

## 📝 Hướng phát triển tiếp
- [ ] Tích hợp database
- [ ] Xây dựng API REST
- [ ] Tạo giao diện web (Frontend)
- [ ] Xác thực người dùng
- [ ] Thông báo qua email
- [ ] Báo cáo chi tiết

## 📞 Hỗ trợ
Nếu có vấn đề, vui lòng tạo issue hoặc liên hệ.

---
**Made with ❤️ by WorkSync Team**
