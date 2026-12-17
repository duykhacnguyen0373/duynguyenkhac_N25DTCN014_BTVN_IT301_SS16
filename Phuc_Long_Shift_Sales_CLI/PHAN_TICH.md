# PHÂN TÍCH — PHÚC LONG SHIFT SALES CLI

## 1. Cấu trúc dữ liệu

- `menu` là dict có dạng `mã món: (tên món, đơn giá)`.
- `sales` là dict có dạng `mã món: tổng số ly đã bán trong ca`.
- `sales` được khởi tạo bằng `{}` khi bắt đầu ca mới.
- Mã món được chuẩn hóa bằng `strip().upper()` trước khi tra cứu và ghi nhận.

Ví dụ: `" td02 "` được chuẩn hóa thành `"TD02"`.

## 2. Input/Output từng chức năng

### Chức năng 1 — Xem thực đơn

- Input: lựa chọn `1`.
- Xử lý: duyệt `menu` theo thứ tự thêm phần tử.
- Output: mỗi món gồm mã, tên và giá.
- Bẫy: không có dữ liệu bán vẫn xem thực đơn bình thường; chức năng này không thay đổi `sales`.

### Chức năng 2 — Bán món

- Input: lựa chọn `2`, mã món và số ly.
- Xử lý:
  1. Xóa khoảng trắng đầu/cuối và đổi mã thành chữ hoa.
  2. Kiểm tra mã có trong `menu`.
  3. Chuyển số ly thành số nguyên; chỉ nhận số nguyên từ 1 đến 20.
  4. Cập nhật `sales[code] = sales.get(code, 0) + quantity`.
- Output thành công: `Đã bán <tên món>. Trong ca: <tổng ly> ly`.
- Mã không tồn tại: `Không có món <MÃ>`.
- Số ly rỗng, chữ, số thập phân, 0, số âm hoặc lớn hơn 20: `Số ly phải từ 1 đến 20`.
- Bẫy dữ liệu: `td02`, ` TD02 ` đều được tính vào khóa `TD02`.
- Dữ liệu sai không cập nhật dict `sales`.

### Chức năng 3 — Thống kê ca

- Input: lựa chọn `3`.
- Xử lý: duyệt thực đơn đúng một lần; lấy số ly bằng `sales.get(code, 0)`, tính doanh thu từng món và cộng tổng.
- Output: mỗi món đã bán một dòng theo thứ tự thực đơn, sau đó là `Tổng doanh thu: <số tiền>đ`.
- Bẫy ca chưa bán: không có dòng món nào, chỉ in `Tổng doanh thu: 0đ`.

### Chức năng 4 — Món bán chạy nhất

- Input: lựa chọn `4`.
- Xử lý: tìm số ly lớn nhất trong `sales`, sau đó duyệt `menu` để liệt kê tất cả món có số ly bằng mức lớn nhất.
- Output: danh sách mã, tên và số ly của các món đồng hạng, theo thứ tự thực đơn.
- Bẫy ca chưa bán: in `Lỗi: Ca này chưa bán món nào`.
- Bẫy đồng hạng: không chỉ lấy một món đầu tiên; tất cả món có số ly lớn nhất đều được in.

### Chức năng 5 — Thoát

- Input: lựa chọn `5`.
- Output: thông báo kết thúc và dừng vòng lặp.

## 3. Luồng chương trình

1. Tạo `menu` bằng `make_menu()`.
2. Tạo `sales = {}` cho ca mới.
3. Lặp: in menu chức năng và nhận lựa chọn.
4. Gọi chức năng tương ứng.
5. Nếu dữ liệu nhập sai, in lỗi và quay lại menu; không kết thúc chương trình.
6. Chỉ dừng khi người dùng chọn `5` hoặc luồng nhập kết thúc.

## 4. Chạy tay dict sales theo ví dụ

Ban đầu:

```python
sales = {}
```

Bán `td02`, số ly `3`:
- Chuẩn hóa `td02` thành `TD02`.
- `sales.get("TD02", 0)` bằng `0`.
- Cập nhật thành `0 + 3`.

```python
sales = {"TD02": 3}
```

Thử bán `XX99`, số ly `1`:
- `XX99` không có trong `menu`.
- Báo `Không có món XX99`.
- `sales` không đổi:

```python
sales = {"TD02": 3}
```

Nếu tiếp tục bán `TS01`, số ly `2`:

```python
sales = {"TD02": 3, "TS01": 2}
```

Nếu nhập số ly `21` cho `CF03`, báo lỗi và dict vẫn là:

```python
sales = {"TD02": 3, "TS01": 2}
```

## 5. So sánh cách cũ và cách dùng dict

Gọi:
- `n`: số lần bán trong ca.
- `m`: số món trong thực đơn.
- `k`: số món thực tế đã bán.

### Cách cũ: lưu từng lần bán vào list

- Ghi một lần bán vào cuối list: trung bình `O(1)`.
- Cuối ca đếm lại bằng cách duyệt từng lần bán và dò/đếm món: có thể `O(n × m)` nếu mỗi lần phải dò thực đơn; nếu dùng vòng lặp lồng nhau trên danh sách bán thì có thể `O(n²)`.
- Bộ nhớ lưu lịch sử: `O(n)`.

### Cách mới: đếm ngay bằng dict

- Ghi một lần bán: `sales.get(code, 0)` và gán lại theo khóa, trung bình `O(1)`.
- Sau `n` lần bán: trung bình `O(n)` tổng thời gian cập nhật.
- Thống kê cuối ca: `O(m)` vì duyệt thực đơn một lần.
- Bộ nhớ: `O(k)`, tối đa bằng số món trong thực đơn, không tăng theo số lần bán.

Với 100.000 lần bán và thực đơn cố định, dict tránh phải lưu và quét lại 100.000 bản ghi vào cuối ca. Việc cập nhật một giao dịch không duyệt thực đơn hay lịch sử bán.

## 6. Ghi chú kiểm thử

Chạy tại thư mục chứa các file:

```bash
python main.py
```

Nếu bộ đề cung cấp `kiem_tra.py`, chạy:

```bash
python kiem_tra.py
```

Các hàm nghiệp vụ trong `ban_hang.py` không gọi `input()` hoặc `print()`. Phần nhập/xuất chỉ nằm trong `main.py`.
