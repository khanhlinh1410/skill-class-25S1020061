# SKILL CLASS – HỆ THỐNG QUẢN LÝ LỚP KỸ NĂNG

## 1. Thông tin sinh viên

- **Họ và tên:** Nguyễn Ngọc Khánh Linh
- **Mã sinh viên:** 25S1020061
- **Lớp:** Tin 2A

## 2. Giới thiệu

Chương trình quản lý đăng ký và chuyển lớp kỹ năng được xây dựng bằng Python. Hệ thống hỗ trợ quản lý danh sách lớp, đăng ký học, theo dõi sĩ số, tính học phí và chuyển sinh viên giữa các lớp.

## 3. Chức năng chính

| Chức năng | Mô tả |
|---|---|
| Đăng ký lớp | Cho phép sinh viên đăng ký lớp khi lớp còn chỗ và sinh viên chưa đăng ký lớp đó. |
| Xem danh sách lớp | Hiển thị mã lớp, tên lớp, số sinh viên đã đăng ký và sĩ số tối đa. |
| Tính học phí | Tính tổng học phí dựa trên số lượt đăng ký của tất cả các lớp. |
| Chuyển lớp | Chuyển sinh viên từ lớp cũ sang lớp mới khi đáp ứng đầy đủ điều kiện. |

## 4. Công nghệ sử dụng

- Ngôn ngữ lập trình: Python.
- Quản lý mã nguồn: Git.
- Lưu trữ và quản lý dự án: GitHub.
- Kiểm thử: Python Unittest.

## 5. Thông tin học phí

Học phí được tính theo công thức:

`HOC_PHI = 10000 × (chữ số cuối MSSV + 1)`

Với MSSV `25S1020061`, chữ số cuối là `1`.

Do đó:

`HOC_PHI = 10000 × (1 + 1) = 20000 VNĐ`

## 6. Dữ liệu lớp học

| Mã lớp | Tên lớp | Sĩ số tối đa |
|---|---|---:|
| L01 | Kỹ năng thuyết trình | 2 |
| L02 | Tiếng Anh giao tiếp | 3 |
| L03 | Thiết kế đồ họa | 2 |

## 7. Cấu trúc dự án

```text
skill-class-25S1020061/
│
├── app.py
├── test_dang_ky.py
├── test_xem_lop.py
├── test_chuyen_lop.py
├── README.md
└── .gitignore
├── test_app.py
```

## 8. Hướng dẫn chạy chương trình

Yêu cầu: Máy tính đã cài đặt Python.

Chạy chương trình:

```bash
python app.py
```

Chạy toàn bộ kiểm thử:

```bash
python -m unittest discover -v
```

## 9. Kết quả kiểm thử

Chương trình có 4 nhóm kiểm thử:

- `test_app.py`: Kiểm thử tổng thể ứng dụng.
- `test_dang_ky.py`: Kiểm thử chức năng đăng ký lớp.
- `test_xem_lop.py`: Kiểm thử chức năng xem lớp và tính học phí.
- `test_chuyen_lop.py`: Kiểm thử chức năng chuyển lớp.

Kết quả kiểm thử: 17/17 kiểm thử thành công.
## 10. Quản lý phiên bản

Dự án sử dụng Git và GitHub để quản lý mã nguồn.

Mỗi chức năng được phát triển trên một nhánh riêng, có các commit mô tả rõ ràng. Sau khi hoàn thành, chức năng được đưa vào nhánh `main` thông qua Pull Request để theo dõi quá trình phát triển và kiểm tra mã nguồn.
