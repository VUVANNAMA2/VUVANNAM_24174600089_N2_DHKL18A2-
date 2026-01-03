import pandas as pd

# Dữ liệu mô phỏng dựa trên nội dung bài tập
data = {
    'Team': ['Italy', 'Spain', 'Germany', 'Greece', 'Russia', 'England', 'Poland', 'Denmark'],
    'Goals': [6, 12, 10, 5, 5, 5, 2, 4],
    'Yellow Cards': [16, 11, 4, 9, 6, 5, 7, 3],
    'Red Cards': [0, 0, 0, 1, 0, 0, 1, 0],
    'Shooting Accuracy': ['50%', '55%', '60%', '40%', '45%', '48%', '35%', '42%']
}

# Lưu thành file csv
df_init = pd.DataFrame(data)
df_init.to_csv('euro2012.csv', index=False)
print("Đã tạo file euro2012.csv thành công!")