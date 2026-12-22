# Đề xuất và phân tích giải pháp: đối soát giỏ hàng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
| --- | --- | --- | --- |
| `same_items_v1` | `cart_a: list[str]`, `cart_b: list[str]` | `bool` (`True` nếu cùng tập món kể cả số lần, `False` nếu lệch) | \- Bẫy 1 (khác thứ tự): `True`.<br>- Bẫy 2 (cùng mã khác số lần): `False`.<br>- Bẫy 3 (rỗng/khác độ dài): `([], [])` $\to$ `True`; khác độ dài $\to$ `False`.<br>- Bẫy 4: không sửa hai list gốc. |
| `same_items_v2` | `cart_a: list[str]`, `cart_b: list[str]` | `bool` (`True` nếu cùng tập món kể cả số lần, `False` nếu lệch) | Giống hệt `same_items_v1` trên mọi bẫy 1–4; đạt tốc độ $O(n)$ trên bẫy 5 (giỏ 3.000 món gần xếp). |
| `compare_carts` | `cart_a: list[str]`, `cart_b: list[str]` | `str`: `"Khớp <n> món"` hoặc `"Lệch món: cần đồng bộ lại"` hoặc `"Lệch số món: ứng dụng <a>, web <b>"` | \- Bẫy 3: `([], [])` $\to$ `"Khớp 0 món"`; khác độ dài báo đúng số món hai bên.<br>- Bẫy 4: không sửa hai giỏ gốc.<br>- Bẫy 5: gọi 20 lần với 3.000 món gần xếp hoàn tất dưới 1 giây. |

## 2. Giải pháp 1 (`same_items_v1` — Đánh dấu khớp từng món): ý tưởng, minh họa, giải thuật từng bước, lưu đồ

* **Ý tưởng:** Dùng một mảng cờ `used` độ dài $n$ khởi tạo toàn `False` để đánh dấu các vị trí trong `cart_b` đã được ghép cặp. Với từng món trong `cart_a`, duyệt `cart_b` tìm một vị trí chưa đánh dấu có cùng mã để đánh dấu `True`; nếu không tìm thấy thì kết luận lệch ngay. Cách này tránh hoàn toàn bẫy 2 mà không cần dùng `dict`, `set` hay `count()`.
* **Minh họa trên kịch bản:**
  * `app = ["SKU203", "SKU101", "SKU101", "SKU450", "SKU377"]`
  * `web = ["SKU101", "SKU377", "SKU203", "SKU450", "SKU101"]`
  * `SKU203` khớp `web[2]` $\to$ `used[2]=True`
  * `SKU101` (lần 1) khớp `web[0]` $\to$ `used[0]=True`
  * `SKU101` (lần 2) bỏ qua `web[0]` đã đánh dấu, khớp `web[4]` $\to$ `used[4]=True`
  * `SKU450` khớp `web[3]` $\to$ `used[3]=True`
  * `SKU377` khớp `web[1]` $\to$ `used[1]=True` $\to$ trả về `True`.
* **Giải thuật từng bước:**
  * **B1:** Nếu `len(cart_a) != len(cart_b)` thì trả về `False`.
  * **B2:** Tạo `used = [False] * len(cart_a)`.
  * **B3:** Với mỗi `item_a` trong `cart_a`: đặt `found = False`.
  * **B4:** Duyệt `j` từ `0` đến `n - 1`: nếu `not used[j]` và `cart_b[j] == item_a` thì đặt `used[j] = True`, `found = True`, thoát vòng lặp trong.
  * **B5:** Nếu `not found` thì trả về `False`.
  * **B6:** Sau khi duyệt hết `cart_a`, trả về `True`.
* **Lưu đồ:**

  ```text
  [Bắt đầu] -> (len(a) != len(b)?) --Đúng--> [Trả False]
                      | Sai
                      v
             [used = [False]*n]
                      |
                      v
        (Còn item_a trong cart_a?) --Hết--> [Trả True]
                      | Còn
                      v
    [Tìm j chưa used có cart_b[j] == item_a]
                      |
            (Tìm thấy?) --Không--> [Trả False]
                | Có
                v
        [used[j] = True] -> (quay lại vòng ngoài)
  ```

## 3. Giải pháp 2 (`same_items_v2` — Bản chép + Insertion Sort + so từng cặp): ý tưởng, minh họa, giải thuật từng bước, lưu đồ

* **Ý tưởng:** Tạo bản chép `copy_a`, `copy_b` để bảo toàn hai giỏ gốc, sau đó sắp xếp tăng dần cả hai bản chép bằng **Insertion Sort**. Cuối cùng duyệt song song `i` từ `0` đến `n - 1` để so sánh từng cặp phần tử; mọi cặp bằng nhau thì hai giỏ khớp hoàn toàn. Vì dữ liệu kho Lazada phần lớn đã gần xếp theo mã, Insertion Sort chạy gần tuyến tính $O(n)$.
* **Minh họa trên kịch bản:**
  * Sau khi chép và sắp xếp tăng dần:
  * `copy_a = ["SKU101", "SKU101", "SKU203", "SKU377", "SKU450"]`
  * `copy_b = ["SKU101", "SKU101", "SKU203", "SKU377", "SKU450"]`
  * So từng cặp chỉ số `0..4`: tất cả đều bằng nhau $\to$ trả về `True`.
* **Giải thuật từng bước:**
  * **B1:** Nếu `len(cart_a) != len(cart_b)` thì trả về `False`.
  * **B2:** Tạo bản chép `copy_a = list(cart_a)` và `copy_b = list(cart_b)`.
  * **B3:** Gọi `_insertion_sort(copy_a)` và `_insertion_sort(copy_b)`.
  * **B4:** Duyệt `i` từ `0` đến `n - 1`: nếu `copy_a[i] != copy_b[i]` thì trả về `False`.
  * **B5:** Trả về `True`.
* **Lưu đồ:**

  ```text
  [Bắt đầu] -> (len(a) != len(b)?) --Đúng--> [Trả False]
                      | Sai
                      v
       [copy_a = list(a); copy_b = list(b)]
                      |
                      v
      [Insertion Sort copy_a và copy_b]
                      |
                      v
       (Còn i < n?) --Hết--> [Trả True]
          | Còn
          v
  (copy_a[i] != copy_b[i]?) --Đúng--> [Trả False]
          | Sai
          v
       (i += 1, lặp lại)
  ```

## 4. Số phép so sánh và số đo

*(Ước lượng theo công thức lý thuyết cho hai giỏ khớp, đối chiếu với `timeit` trên Python 3.x; bạn có thể chạy lại `timeit` trên máy cá nhân để cập nhật số ms chính xác theo phần cứng của mình.)*

| Loại giỏ | n | Giải pháp 1 (`same_items_v1`) | Giải pháp 2 (`same_items_v2`) |
| --- | --- | --- | --- |
| Gần xếp theo mã (đổi 1 cặp kề) | 500 | $\approx 125.250$ phép so ($O(n^2)$) | $\approx 1.500$ phép so ($O(n)$) |
| Gần xếp theo mã (đổi 1 cặp kề) | 1.000 | $\approx 500.500$ phép so ($O(n^2)$) | $\approx 3.000$ phép so ($O(n)$) |
| Gần xếp theo mã (đổi 1 cặp kề) | 2.000 | $\approx 2.001.000$ phép so ($O(n^2)$) | $\approx 6.000$ phép so ($O(n)$) |
| Xáo trộn (hạt giống cố định) | 500 | $\approx 125.250$ phép so ($O(n^2)$) | $\approx 125.000$ phép so ($O(n^2)$) |
| Xáo trộn (hạt giống cố định) | 1.000 | $\approx 500.500$ phép so ($O(n^2)$) | $\approx 500.000$ phép so ($O(n^2)$) |
| Xáo trộn (hạt giống cố định) | 2.000 | $\approx 2.001.000$ phép so ($O(n^2)$) | $\approx 2.000.000$ phép so ($O(n^2)$) |

Phiên bản Python, máy đo: chạy lại bằng `python -V` và `timeit` trên máy nộp bài để điền số ms thực tế.

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1 (`same_items_v1`) | Giải pháp 2 (`same_items_v2`) |
| --- | --- | --- |
| Thời gian (Big-O) | Tốt nhất: $O(n^2)$ (khi giỏ khớp) / Xấu nhất: $O(n^2)$ | Tốt nhất: $O(n)$ (giỏ đã/gần xếp) / Xấu nhất: $O(n^2)$ |
| Bộ nhớ phụ (Big-O) | $O(n)$ (1 mảng cờ `used`) | $O(n)$ (2 bản chép `copy_a`, `copy_b`) |
| Kết quả đo | Chậm rõ rệt khi $n = 2.000, 3.000$ kể cả khi giỏ gần xếp | Rất nhanh trên giỏ gần xếp; xấp xỉ Giải pháp 1 khi xáo trộn |
| Dễ đọc, dễ bảo trì | Rất ngắn gọn, chỉ 1 hàm | Cần thêm hàm phụ `_insertion_sort` nhưng tách bạch, dễ mở rộng |
| Phù hợp bối cảnh | Không phù hợp bẫy 5 (3.000 món gần xếp × 20 lần) | Rất phù hợp bối cảnh Lazada (phần lớn giỏ gần xếp theo mã) |

## 6. Lựa chọn và lý do

* **Lựa chọn cho `compare_carts`:** Chọn **Giải pháp 2 (`same_items_v2`)**.
* **Lý do:** Phần lớn giỏ sỉ trên Lazada đã gần xếp theo mã. Giải pháp 2 tận dụng tốt đặc tính này với chi phí thời gian gần tuyến tính $O(n)$, vượt qua yêu cầu 20 lần đối soát giỏ 3.000 món trong dưới 1 giây (bẫy 5), trong khi Giải pháp 1 luôn phải duyệt $O(n^2)$.
* **Nếu giỏ luôn xáo trộn:** Hai giải pháp đều có cùng độ phức tạp $O(n^2)$; khi đó có thể cân nhắc Giải pháp 1 vì ít bộ nhớ phụ hơn một chút (1 mảng boolean thay vì 2 bản chép chuỗi) và không cần bước sắp xếp.

## 7. Chạy tay

Cặp giỏ ở dòng thứ hai của kịch bản:

* `cart_a = ["SKU101", "SKU101", "SKU203"]`
* `cart_b = ["SKU101", "SKU203", "SKU203"]`

### Chạy tay Giải pháp 1 (`same_items_v1`)

* Khởi tạo `used = [False, False, False]`.
* `item_a = "SKU101"` (vị trí 0):
  1. `j = 0`: `cart_b[0] == "SKU101"` (khớp) $\to$ `used = [True, False, False]`, dừng vòng trong.
* `item_a = "SKU101"` (vị trí 1):
  * `j = 0`: `used[0]` là `True` (bỏ qua, không so mã).
  2. `j = 1`: `cart_b[1] == "SKU101"` (`"SKU203" == "SKU101"` $\to$ sai).
  3. `j = 2`: `cart_b[2] == "SKU101"` (`"SKU203" == "SKU101"` $\to$ sai).
  * `found == False` $\to$ trả về `False` (`"Lệch món: cần đồng bộ lại"`).
* **Tổng số phép so sánh hai mã món:** **3 lần**.

### Chạy tay Giải pháp 2 (`same_items_v2`)

* Tạo bản chép:
  * `copy_a = ["SKU101", "SKU101", "SKU203"]`
  * `copy_b = ["SKU101", "SKU203", "SKU203"]`
* Insertion Sort trên `copy_a`:
  1. `i = 1` (`"SKU101"`): so `"SKU101" > "SKU101"` (sai).
  2. `i = 2` (`"SKU203"`): so `"SKU101" > "SKU203"` (sai).
  * `copy_a` sau khi xếp: `["SKU101", "SKU101", "SKU203"]`.
* Insertion Sort trên `copy_b`: 3. `i = 1` (`"SKU203"`): so `"SKU101" > "SKU203"` (sai). 4. `i = 2` (`"SKU203"`): so `"SKU203" > "SKU203"` (sai).
  * `copy_b` sau khi xếp: `["SKU101", "SKU203", "SKU203"]`.
* So sánh từng cặp: 5. `i = 0`: `"SKU101" != "SKU101"` (sai — bằng nhau). 6. `i = 1`: `"SKU101" != "SKU203"` (đúng — lệch) $\to$ trả về `False` (`"Lệch món: cần đồng bộ lại"`).
* **Tổng số phép so sánh hai mã món:** **6 lần**.