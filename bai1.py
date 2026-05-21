revenues = [
  [120, 150,180],
  [90,110,130],
  [200, 210, 220]
]
# branch1 [month1 , month2 , month3]

for branch in range(len(revenues)):
  for month in range( len(revenues[branch] ) ) :
    revenue = revenues [branch ] [month ]
    print(f"Chi nhánh {branch + 1}, tháng {month + 1}: {revenue} triệu đồng")
    
# Hệ thống đang hiển thị sai vì list 2 chiều nó sẽ đọc theo cú pháp [hàng][cột] . nếu như code ban đầu thì nó sẽ nhảy đến hàng thứ 2
