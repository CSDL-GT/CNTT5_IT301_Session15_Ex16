"""Đối soát giỏ hàng giữa ứng dụng và trang web Lazada."""


def _insertion_sort(items):
    """Sắp xếp tăng dần một list tại chỗ bằng Insertion Sort.

    Ý tưởng: duyệt từng phần tử, chèn vào đúng vị trí trong đoạn đã xếp bên trái.
    Độ phức tạp: tốt nhất O(n) khi gần xếp xong, xấu nhất O(n^2) khi xếp ngược/xáo trộn.
    """
    n = len(items)
    for i in range(1, n):
        key = items[i]
        j = i - 1
        while j >= 0 and items[j] > key:
            items[j + 1] = items[j]
            j -= 1
        items[j + 1] = key


def same_items_v1(cart_a, cart_b):
    """Giải pháp 1 (Đánh dấu khớp từng món): True nếu hai giỏ có đúng các món như nhau (kể cả số lần), không xét thứ tự; không sửa hai giỏ.

    Ý tưởng: tạo mảng cờ `used` cho `cart_b`. Với mỗi món trong `cart_a`, tìm một vị trí chưa dùng
    trong `cart_b` có cùng mã để đánh dấu; không tìm thấy thì trả về False.
    Độ phức tạp: thời gian O(n^2) trong cả trường hợp khớp (kể cả gần xếp xong), bộ nhớ phụ O(n).
    """
    if len(cart_a) != len(cart_b):
        return False
    n = len(cart_a)
    used = [False] * n
    for item_a in cart_a:
        found = False
        for j in range(n):
            if not used[j] and cart_b[j] == item_a:
                used[j] = True
                found = True
                break
        if not found:
            return False
    return True


def same_items_v2(cart_a, cart_b):
    """Giải pháp 2 (Bản chép + Insertion Sort + so từng cặp): True nếu hai giỏ có đúng các món như nhau (kể cả số lần), không xét thứ tự; không sửa hai giỏ.

    Ý tưởng: kiểm tra độ dài trước, tạo bản chép của hai giỏ, sắp xếp tăng dần từng bản chép
    bằng Insertion Sort rồi so sánh từng cặp phần tử cùng chỉ số.
    Độ phức tạp: thời gian tốt nhất O(n) khi giỏ đã/gần xếp theo mã, xấu nhất O(n^2); bộ nhớ phụ O(n).
    """
    if len(cart_a) != len(cart_b):
        return False
    copy_a = list(cart_a)
    copy_b = list(cart_b)
    _insertion_sort(copy_a)
    _insertion_sort(copy_b)
    for i in range(len(copy_a)):
        if copy_a[i] != copy_b[i]:
            return False
    return True


def compare_carts(cart_a, cart_b):
    """Dòng kết quả đối soát, dùng giải pháp đã chọn (`same_items_v2` với Insertion Sort).

    Ý tưởng: kiểm tra số món trước; nếu bằng nhau thì gọi `same_items_v2` vì phần lớn giỏ sỉ
    gần như đã xếp theo mã nên đạt hiệu năng O(n) và qua được bẫy 5 (3.000 món × 20 lần < 1s).
    Độ phức tạp: tốt nhất O(n), xấu nhất O(n^2); bộ nhớ phụ O(n).
    """
    len_a = len(cart_a)
    len_b = len(cart_b)
    if len_a != len_b:
        return f"Lệch số món: ứng dụng {len_a}, web {len_b}"
    if same_items_v2(cart_a, cart_b):
        return f"Khớp {len_a} món"
    return "Lệch món: cần đồng bộ lại"


if __name__ == "__main__":
    app = ["SKU203", "SKU101", "SKU101", "SKU450", "SKU377"]
    web = ["SKU101", "SKU377", "SKU203", "SKU450", "SKU101"]
    print(compare_carts(app, web), same_items_v1(app, web), same_items_v2(app, web))
    print(compare_carts(["SKU101", "SKU101", "SKU203"], ["SKU101", "SKU203", "SKU203"]))
    print(compare_carts(app, web[:4]))
    print(compare_carts([], []))
    print("Giỏ ứng dụng:", app)