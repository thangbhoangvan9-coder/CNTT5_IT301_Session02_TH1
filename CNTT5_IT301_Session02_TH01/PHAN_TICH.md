# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách | orders (list[list]) | Danh sách có số thứ tự, mỗi dòng: `i. mã | tên | quận | tiền`; dòng cuối: `Tổng: <n> đơn, thu hộ <tiền>` | `Danh sách đơn đang trống.` (khi rỗng) |
| 2. Thêm đơn | code, name, district, cod_text (str từ input) | `Đã thêm đơn <MÃ>. Hiện có <n> đơn.` | `Lỗi: Mã đơn không được để trống` / `Lỗi: Mã đơn <MÃ> đã tồn tại` / `Lỗi: Người nhận không được để trống` / `Lỗi: Quận không được để trống` / `Lỗi: Tiền thu hộ phải là số nguyên không âm` |
| 3. Tra cứu | code (str từ input) | `Tìm thấy: mã | tên | quận | tiền (đã so sánh <k> mã).` | `Không tìm thấy đơn <MÃ> (đã so sánh <k> mã).` |
| 4. Đếm quận | district (str từ input) | `Quận <tên> có <k> đơn.` | `Lỗi: Quận không được để trống` |
| Menu | lựa chọn (str từ input) | Gọi chức năng tương ứng | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` (khi nhập sai/Enter/abc/7/2.5) |

## 2. Luồng chương trình

```
MAIN:
1. orders = make_orders()  # lấy bản sao dữ liệu mẫu
2. Lặp vô hạn:
   a. show_menu()  # in menu
   b. print "Chọn chức năng (1-5):"
   c. choice = input().strip()
   d. Nếu choice == "1": show_orders(orders)
      Nếu choice == "2": add_menu(orders)
      Nếu choice == "3": find_menu(orders)
      Nếu choice == "4": district_menu(orders)
      Nếu choice == "5": in "Đã lưu ca làm việc. Tạm biệt!"; break
      Ngược lại: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."

SHOW_ORDERS(orders):
1. Nếu orders rỗng: in "Danh sách đơn đang trống."; return
2. Với i từ 1 đến len(orders): in f"{i}. {format_order(orders[i-1])}"
3. count, total = total_cod(orders)
4. In f"Tổng: {count} đơn, thu hộ {money(total)}"

ADD_MENU(orders):
1. Hỏi lần lượt: "Nhập mã đơn:", "Nhập người nhận:", "Nhập quận:", "Nhập tiền thu hộ:"
2. Gọi add_order(orders, code, name, district, cod_text)
3. Nếu thành công: in thông báo thêm thành công
4. Nếu ValueError: in f"Lỗi: {e}"

FIND_MENU(orders):
1. Hỏi: "Nhập mã đơn:"
2. order, steps = find_order(orders, code)
3. Nếu order: in f"Tìm thấy: {format_order(order)} (đã so sánh {steps} mã)."
4. Ngược lại: in f"Không tìm thấy đơn {code.strip().upper()} (đã so sánh {steps} mã)."

DISTRICT_MENU(orders):
1. Hỏi: "Nhập quận:"
2. Nếu district.strip() rỗng: in "Lỗi: Quận không được để trống"; return
3. count = count_by_district(orders, district)
4. In f"Quận {district.strip()} có {count} đơn."
```

## 3. Số lần so sánh của tra cứu

| Trường hợp | 5 đơn mẫu | n đơn |
|---|---|---|
| Mã ở đầu (GH1001) | 1 | 1 (tốt nhất) |
| Mã ở cuối (GH1005) | 5 | n (xấu nhất khi tìm thấy) |
| Mã không có (GH9999) | 5 | n (xấu nhất khi không tìm thấy) |
| Mã viết thường/space (gh1003) | 3 | Vị trí tương ứng |

**Giải thích:** Hàm `find_order` duyệt từ đầu list, đếm `steps` mỗi lần so sánh mã. Dừng ngay khi thấy mã khớp. Với n đơn:
- Tốt nhất: 1 so sánh (mã ở đầu)
- Xấu nhất: n so sánh (mã ở cuối hoặc không có)

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1. Xem danh sách + tổng | O(n) | Duyệt 1 lần để in n đơn + sum tiền thu hộ O(n) |
| 2. Thêm đơn | O(n) | Kiểm tra trùng mã duyệt O(n); thêm O(1) |
| 3. Tra cứu | O(n) | Duyệt tuyến tính từ đầu, dừng sớm khi thấy |
| 4. Đếm quận | O(n) | Duyệt 1 lần đếm quận khớp |

**Lưu ý:** Tất cả chức năng đều dùng list, không dùng set/dict (chưa học). Tìm kiếm tuyến tính O(n) phù hợp với quy mô vài chục nghìn đơn; mùa sale cần tối ưu hơn (bảng băm O(1)).
