# Phân tích và thiết kế: thời lượng xem phổ biến nhất VieON

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lượt xem | Không nhập | `Số phút đã xem: ...`, cuối `Có <n> lượt xem` | Không có |
| 2. Chọn giải pháp | Chuỗi 1, 2 hoặc 3 | `Đang dùng <tên>` | `Lỗi: Giải pháp phải là 1, 2 hoặc 3` |
| 3. Tìm phổ biến | Không nhập | `Phổ biến nhất: <m> phút, <c> lượt (<tên>)` | Rỗng: `Chưa có lượt xem nào` |
| 4. Thêm lượt xem | Số nguyên 1..45 | `Đã thêm lượt xem thứ <k>: <m> phút` | `Lỗi: Số phút phải là số nguyên từ 1 đến 45` |
| 5. Kiểm chứng | Hạt giống 0..9999, số bộ 1..5000 | Đạt: `Hạt giống <s>: <tên> đạt mọi tính chất trên <r> bộ`; vi phạm: nêu số bộ, bộ đầu tiên và các vi phạm | Seed sai: `Hạt giống phải là số nguyên từ 0 đến 9999`; số bộ sai: `Số bộ phải là số nguyên từ 1 đến 5000` |
| 6. Đo | Không nhập | Header và 3 dòng `n=<n> \| <v1> \| <v2>` | Không có |
| 7. Thoát | Không nhập | `Tạm biệt!` | Menu sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 7.` |

## 2. Luồng chương trình

1. Khởi tạo danh sách mẫu `make_minutes()`, giải pháp đang chọn là 2.
2. In menu, đọc lựa chọn.
3. Chọn 1: in danh sách và số lượt.
4. Chọn 2: đọc 1/2/3, `choose`; lỗi thì in `Lỗi:`; hợp lệ thì cập nhật hàm và tên.
5. Chọn 3: gọi giải pháp đang chọn; `None` thì in chưa có, ngược lại đếm số lần answer và in.
6. Chọn 4: `parse_number`; lỗi thì in `Lỗi:`; hợp lệ thì append và in thứ tự.
7. Chọn 5: đọc seed, đọc rounds; lỗi thì in `Lỗi:`. Hợp lệ gọi `property_check`, nếu số vi phạm 0 thì in đạt, ngược lại in số bộ vi phạm/bộ đầu tiên/các vi phạm.
8. Chọn 6: `benchmark`, in header và từng dòng.
9. Chọn 7: in goodbye và dừng.
10. Lựa chọn sai: in thông báo menu.

Mã giả:
```text
minutes = make_minutes()
solution = mode_v2
while true:
    show_menu()
    choice = input().strip()
    if choice == "1": show minutes
    else if choice == "2": parse solution
    else if choice == "3": answer = solution(minutes); count answer
    else if choice == "4": parse minute; append
    else if choice == "5": parse seed/rounds; property_check
    else if choice == "6": benchmark
    else if choice == "7": goodbye; break
    else: invalid choice
```

Các bẫy:
- Hòa 12/45 cùng 3 lượt: hai giải pháp phải trả 12.
- `45 45 3`: 45 có nhiều lượt hơn nên thắng dù 3 nhỏ hơn.
- Rỗng: `None`; `violations([], 0)` phải dừng ở rỗng.
- `property_check` truyền bản sao: hàm sửa list không được làm thay đổi bộ gốc.
- 400.000 lượt: giải pháp 2 dùng từ điển một lượt và không gọi `count`.

## 3. Hai giải pháp: ý tưởng, hình, mã giả

### Giải pháp 1 — Vét cạn đếm lại

Ý tưởng: với mỗi mức xuất hiện trong danh sách, đếm lại số lần mức đó bằng một vòng qua toàn danh sách. Giữ mức có số lượt lớn nhất; nếu hòa thì giữ mức nhỏ hơn.

Hình trên mẫu:
```text
45: đếm 3
12: đếm 3
45: đếm 3 (lặp lại)
3: đếm 2
...
Kết quả: 12 vì 12 và 45 cùng 3, 12 nhỏ hơn
```

Mã giả:
```text
if empty: return None
best = None
for value in minutes:
    count = number of other == value
    if count > best_count or (count == best_count and value < best):
        best = value
return best
```

### Giải pháp 2 — Từ điển

Ý tưởng: duyệt danh sách một lần, dùng từ điển `value -> số lượt`; sau đó duyệt các key để chọn count lớn nhất, hòa lấy value nhỏ nhất.

Mã giả:
```text
counts = {}
for value in minutes:
    counts[value] = counts.get(value, 0) + 1
best = None
for value in counts:
    if count > best_count or (count == best_count and value < best):
        best = value
return best
```

## 4. Bốn tính chất và lời giải sai bị bắt

| Tính chất | Lời giải sai bị bắt | Bộ dữ liệu làm lộ |
|---|---|---|
| Rỗng phải trả None | Lời giải `return 0` khi rỗng | `[]` -> 0 |
| Không có trong dữ liệu | Lời giải trả mức không xuất hiện, ví dụ `return 0` | `[5, 5, 9]` -> 0 |
| Chưa phải nhiều nhất | Lời giải trả phần tử đầu tiên | `[2, 4, 1, 1, 1]` -> 2, nhưng 1 có 3 lượt |
| Chưa phải nhỏ nhất trong các mức hòa | Lời giải trả mức cuối cùng hoặc mức xuất hiện đầu tiên | `[9, 5]` -> 9, nhưng 5 và 9 cùng 1 lượt |

## 5. Kiểm chứng bản nháp

| Hạt giống | Số bộ | Kết quả | Nguyên nhân |
|---|---|---|---|
| 7 | 300 | Bản nháp vi phạm 46/300; bộ đầu `[1, 2, 3]`; `chưa phải nhỏ nhất trong các mức hòa` | `mode_draft` dùng `>=`, nên khi hòa nó thay best bằng mức xuất hiện sau; `[1,2,3]` có 1 lượt mỗi mức, cuối cùng 3 được giữ |
| 8 | 300 | Bản nháp vi phạm 43/300; bộ đầu `[1, 1, 4, 4]`; `chưa phải nhỏ nhất trong các mức hòa` | Hòa 1 và 4 cùng 2 lượt; `>=` giữ 4 vì 4 xuất hiện sau | |

## 6. So sánh 5 tiêu chí và số đo

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | O(n²); trên máy đo 500=~4.7 ms, 1000=~18.7 ms, 2000=~74.5 ms | O(n); 500=~0.02 ms, 1000=~0.04 ms, 2000=~0.08 ms |
| Bộ nhớ phụ | O(1) thêm ngoài danh sách | O(k), k là số mức khác nhau |
| Độ dễ đọc | Dễ hình dung “đếm lại từng mức” nhưng hai vòng lồng | Rõ ràng bằng từ điển, cần hiểu dict |
| Dễ bảo trì | Logic đếm/so sánh nằm trong một hàm, nhưng sửa quy tắc phải sửa nhiều chỗ | Tách đếm và chọn; thêm quy tắc dễ hơn |
| Phù hợp bối cảnh | Chỉ phù hợp danh sách rất nhỏ hoặc kiểm thử | Phù hợp VieON với 400.000 lượt; đáp ứng giới hạn 2 giây |

Phiên bản Python, máy đo:

Máy soạn đề trong yêu cầu: Python 3.13.18. Số đo chức năng 6 trên máy bạn phải được ghi sau khi chạy; ở đây mẫu đề cho 500/1000/2000 là 4.7/18.7/74.5 ms và 0.02/0.04/0.08 ms.

Khi n gấp đôi:
- Giải pháp 1: thời gian khoảng 4 lần (n²), 500→1000 khoảng 4; 1000→2000 khoảng 4.
- Giải pháp 2: thời gian khoảng 2 lần (n), 500→1000 khoảng 2; 1000→2000 khoảng 2.

## 7. Lựa chọn

Chọn giải pháp 2 làm mặc định và cho bối cảnh thực tế. Nó O(n), dùng từ điển và xử lý 400.000 lượt trong giới hạn; giải pháp 1 chỉ giữ làm tham chiếu để đối chiếu kết quả.
