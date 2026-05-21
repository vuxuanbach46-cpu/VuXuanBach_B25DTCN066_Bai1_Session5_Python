# revenues = [
#   [120, 150,180],
#   [90,110,130],
#   [200, 210, 220]
# ]
# branch1 [month1 , month2 , month3]

# for branch in range(len(revenues)):
#   for month in range( len(revenues[branch] ) ) :
#     revenue = revenues [branch ] [month ]
#     print(f"Chi nhánh {branch + 1}, tháng {month + 1}: {revenue} triệu đồng")
    
# Hệ thống đang hiển thị sai vì list 2 chiều nó sẽ đọc theo cú pháp [hàng][cột] . nếu như code ban đầu thì nó sẽ nhảy đến hàng thứ 2


branch_count = int(input("Nhập sô lượng chi nhánh: "))
month_count = 3

# Nhập 
for branch in range(1, branch_count + 1):
  for month in range(1, month_count + 1):
    revenue = int(
    input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: ")
    )

# In
for branch in range(1, branch_count + 1):
  for month in range(1, month_count + 1):
    print(f"Chi nhánh {branch}, tháng {month}: "f"{revenue} triệu đồng")

# gom nhóm dữ liệu không gom nhóm theo từng chi nhánh vì đang lặp vòng lặp bên ngoài đang là tháng
# vòng ngoài nên duyệt theo chi nhánh
