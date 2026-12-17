# PHAN TICH - AN KHANG PRESCRIPTION CLI

## 1. Thiet ke du lieu

Su dung hai dict lien ket:

- `orders_by_id`: khoa la ma don; gia tri gom `phone` va `medicines` (list cac cap `(ma_thuoc, so_luong)`).
- `order_ids_by_phone`: khoa la so dien thoai da chuan hoa; gia tri la list ma don theo thu tu tao.

Vi du:

```python
orders_by_id = {
    "DT0001": {"phone": "0912345678", "medicines": [("PARA", 2), ("VITC", 1)]},
    "DT0002": {"phone": "0987654321", "medicines": [("AMOX", 1), ("PARA", 1)]},
    "DT0003": {"phone": "0912345678", "medicines": [("VITC", 3)]},
}
order_ids_by_phone = {
    "0912345678": ["DT0001", "DT0003"],
    "0987654321": ["DT0002"],
}
```

`setdefault(phone, [])` tao list rong neu khach chua co don, sau do append ma don. Set `seen` trong `parse_medicines` phat hien ma trung sau khi chuyen ma ve chu hoa.

## 2. Input/Output va luong xu ly

### Chuc nang 1 - Tao don

**Input:** so dien thoai va chuoi dong thuoc, vi du `0912345678` va `PARA x2, VITC x1`.

**Xu ly:** bo khoang trang trong so dien thoai; kiem tra dung 10 chu so va bat dau bang 0. Tach chuoi thuoc theo dau phay; moi phan phai co ma 2-8 ky tu chu/cap so, dau `x`, va so luong 1-10. Chuan hoa ma thanh chu hoa va dung set de chan trung. Chi sau khi tat ca hop le moi sinh ma va cap nhat hai dict.

**Output thanh cong:** `Đã tạo đơn: DTxxxx`.

**Output loi:**
- Dien thoai sai: `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`.
- Dong thuoc sai (thieu x, so luong ngoai 1-10, ma sai do dai/ky tu, dong rong): `Lỗi: Dòng thuốc sai dạng: <phần sai>`.
- Ma thuoc lap, khong phan biet hoa thuong: `Lỗi: Thuốc lặp trong đơn: <MÃ>`.

### Chuc nang 2 - Tra cuu theo khach

**Input:** so dien thoai; chon muc 1 hoac 2.

- Muc 1: lay truc tiep list ma don tu `order_ids_by_phone[phone]`, hien thi theo thu tu tao.
- Muc 2: chi duyet cac ma don cua khach; cong don so luong tung ma thuoc. Dict tong hop giu thu tu xuat hien; khi bang tong, `max` chon ma dau tien.

**Output:** `Các đơn: DT0001, DT0003` hoac `Mua nhiều nhất: VITC (4)`.

Neu khach khong co don (ke ca da huy het): `Lỗi: Khách <số> chưa có đơn`.

### Chuc nang 3 - Huy don

**Input:** ma don.

**Xu ly:** tim don trong `orders_by_id`; xoa don va xoa ma tu list cua khach. Neu list rong thi xoa ca khoa so dien thoai.

**Output:** `Đã hủy đơn: DTxxxx`; neu khong ton tai: `Lỗi: Không có đơn <MÃ>`.

### Chuc nang 4 - Thoat

Khong can input phu; in thong bao thoat va ket thuc vong lap.

Lua chon menu/menu phu khong hop le chi in `Lựa chọn không hợp lệ`, sau do tiep tuc chuong trinh.

## 3. Phan tich cac bay du lieu

1. **Thuoc lap khac hoa thuong:** `PARA x1, VITC x2, para x3` chuyen ca hai ma PARA ve cung mot dang; set phat hien trung va tu choi don.
2. **Dong sai dang:** `AMOX 2`, `A x1`, `AMOX x0`, `AMOX x11`, `A@OX x1`, va `PARA x1,,VITC x1` deu bi tu choi. Phan sai duoc bao trong thong diep.
3. **Ma don lien tuc:** kiem tra phone va toan bo dong thuoc truoc khi goi `next_order_id`; don loi khong sua dict, nen ma tiep theo khong bi nhay.
4. **Huy don cuoi cua khach:** sau khi xoa ma cuoi, khoa phone cung bi xoa. Tra cuu sau do bao khach chua co don; huy lai ma cu thi bao khong co don.
5. **Quy mo 30.000 don:** tra cuu ma don theo phone chi truy cap dict va list cua khach, khong quet tat ca don.

## 4. Hai dict sau cac thao tac trong man hinh mau

Trang thai ban dau tu `make_book()`:

```python
orders_by_id = {
  "DT0001": {"phone": "0912345678", "medicines": [("PARA", 2), ("VITC", 1)]},
  "DT0002": {"phone": "0987654321", "medicines": [("AMOX", 1), ("PARA", 1)]},
  "DT0003": {"phone": "0912345678", "medicines": [("VITC", 3)]}
}
order_ids_by_phone = {
  "0912345678": ["DT0001", "DT0003"],
  "0987654321": ["DT0002"]
}
```

- Tra cuu `0912345678`, muc 1: in `DT0001, DT0003`; khong thay doi dict.
- Tra cuu `0912345678`, muc 2: tong PARA=2, VITC=4; in `VITC (4)`; khong thay doi dict.
- Tao don `0987654321` voi `PARA x1, VITC x2, para x3`: bi tu choi do PARA lap; hai dict giu nguyen, ma tiep theo van la `DT0004`.
- Tao don `0987654321` voi `AMOX 2`: bi tu choi do sai dinh dang; hai dict giu nguyen, ma tiep theo van la `DT0004`.

Vi du neu thao tac tao don hop le `0987654321`, `COLD x2`, hai dict sau thao tac la:

```python
orders_by_id["DT0004"] = {
  "phone": "0987654321", "medicines": [("COLD", 2)]
}
order_ids_by_phone["0987654321"] = ["DT0002", "DT0004"]
```

Neu huy `DT0002` va sau do huy `DT0004`, don dict khong con hai khoa nay va dict theo phone khong con khoa `0987654321`.

## 5. Vi sao chi tao ma sau khi kiem tra?

Ma don la so thu tu cua cac don hop le. Neu cap ma truoc khi kiem tra, mot don sai se chiem mat mot so va lam ma don bi nhay. Vi vay chuong trinh chuan hoa phone va phan tich/kiem tra tat ca dong thuoc truoc; chi khi khong co loi moi tinh ma tiep theo va cap nhat hai dict. Qua do moi don hop le co ma lien tuc.

## 6. Big-O

Goi `N` la tong so don cua nha thuoc, `k` la so don cua mot khach, `m` la so dong thuoc trong mot don.

- Duyet list toan bo de loc don theo khach: `O(N)` moi lan tra cuu.
- Tra cuu voi dict `order_ids_by_phone`: trung binh `O(1)` de tim khoa, sau do `O(k)` de lay/in danh sach ma don. Tim thuoc mua nhieu nhat: `O(k * m)`.
- Tao don: kiem tra va phan tich `O(m)`; cap nhat dict trung binh `O(1)` va append trung binh `O(1)`.
- Huy don: tim ma trong dict trung binh `O(1)`; xoa ma khoi list cua khach `O(k)`.

Voi 3.000 lan tra cuu va 30.000 don, cach dict chi xu ly cac don cua khach can tra (tong chi phi gan voi tong cac `k` duoc truy cap), thay vi lap lai 30.000 phan tu cho moi lan tra cuu.
