# danh sach ban dau
orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# 1. them don moi vao cuoi
orders.append("GE104")

# 2. chen hoa toc vao dau
orders.insert(0, "GE100-FAST")

# 3. sua don sai (luc nay no dang o index 2)
orders[2] = "GE102-UPDATED"

# 4. xoa don huy
orders.remove("GE103-CANCEL")

# 5. lay don dau tien ra de giao
current_order = orders.pop(0)

print("Danh sách đơn hàng còn lại:", orders)
print("Đơn hàng đang giao:", current_order)