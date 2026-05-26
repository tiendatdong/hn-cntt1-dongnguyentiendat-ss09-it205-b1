"""
Các lỗi sai trong code cũ
Sửa sai vị trí đơn hàng: Sau khi chèn "GE000" vào đầu, "GE002" không còn ở index 1 mà ở index 2.
Lệnh delivery_orders[1] = "GE002-UPDATED" sửa nhầm "GE001".
Dùng remove() sai cách: remove() xóa theo giá trị, không phải theo chỉ số.
Viết delivery_orders.remove(3) gây lỗi vì danh sách không có phần tử bằng số 3.
Quên lưu kết quả của pop(): pop() trả về phần tử bị xóa, nhưng code cũ không gán vào biến.
Vì vậy biến transferred_order chưa được tạo, dẫn đến lỗi khi in
"""
delivery_orders = ["GE001", "GE002", "GE003"]
delivery_orders.append("GE004")
delivery_orders.insert(0, "GE000")
delivery_orders[2] = "GE002-UPDATED"
delivery_orders.remove("GE003")
removed_prd = delivery_orders.pop(3)
print(f"Đơn hàng được bàn giao là: {removed_prd}")