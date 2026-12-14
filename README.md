# SKILL CLASS – HỆ THỐNG QUẢN LÝ LỚP KỸ NĂNG
## 1. Thông tin sinh viên
- Họ và tên: Nguyễn Ngọc Khánh Linh
- Mã sinh viên: 25S1020061
- Lớp: Tin 1A
- Suất kiểm tra: Tiết 2, chiều thứ 2

## 2. Mục tiêu

- Quản lý thông tin các lớp kỹ năng.
- Hỗ trợ sinh viên đăng ký lớp học.
- Kiểm tra sĩ số tối đa của từng lớp.
- Theo dõi số lượng sinh viên đã đăng ký.
- Tính tổng học phí đã thu.
- Hỗ trợ chuyển sinh viên giữa các lớp và đảm bảo dữ liệu nhất quán.

## 3. Chức năng chính

| Chức năng | Mô tả |
|---|---|
| Đăng ký lớp | Thêm sinh viên vào lớp nếu đáp ứng điều kiện đăng ký. |
| Xem danh sách lớp | Hiển thị mã lớp, tên lớp, số sinh viên và sĩ số tối đa. |
| Thống kê học phí | Tính tổng học phí đã thu từ các lượt đăng ký. |
| Chuyển lớp | Chuyển sinh viên từ lớp cũ sang lớp mới khi thỏa mãn điều kiện. |

## 4. Công nghệ sử dụng

- Ngôn ngữ lập trình: Python.
- Quản lý mã nguồn: Git.
- Lưu trữ và cộng tác mã nguồn: GitHub.

## 5. Thông tin học phí

Học phí cho mỗi lượt đăng ký được xác định theo công thức:

`HOC_PHI = 10000 × (chữ số cuối MSSV + 1)`

Với mã sinh viên 25S1020061, học phí là **20.000 VNĐ/lượt đăng ký**.

## 6. Thông tin sinh viên

- Họ và tên: [Họ và tên]
- Mã sinh viên: 25S1020061
- Lớp: [Tên lớp]

## 7. Cấu trúc dự án

```text
skill-class-25S1020061/
│
├── app.py
├── README.md
└── .gitignore
```


## 8. Quản lý phiên bản

Dự án sử dụng Git và GitHub để quản lý mã nguồn. Mỗi chức năng được phát triển trên một nhánh riêng, sau đó được đưa vào nhánh `main` thông qua Pull Request để theo dõi lịch sử phát triển.
