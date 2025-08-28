from bs4 import BeautifulSoup
import requests
import time
import pandas as pd
from datetime import datetime, timedelta


# Khởi tạo danh sách
def generate_date_range(start_date, end_date):
    current = start_date
    while current <= end_date:
        yield current.strftime("%Y-%m-%d")
        current += timedelta(days=1)

data = []

start = datetime(2020, 1, 1)
end = datetime.now()
for ngay in generate_date_range(start, end):
    url = f'https://www.24h.com.vn/gia-vang-hom-nay-c425.html?ngaythang={ngay}'
    response = requests.get(url)
    try:
        if response.status_code != 200:
            print(f"Lỗi khi tải trang {ngay}, mã lỗi: {response.status_code}")
            break
    
        soup = BeautifulSoup(response.content, 'html.parser')
    
        table = soup.find('table', class_='gia-vang-search-data-table')
        if not table:
            print(f"Không tìm thấy bảng giá vàng cho ngày {ngay}. Dừng lại.")
            break
        for row in table.find_all('tr'):
            cols = row.find_all('td')
            trademark = cols[0].text.strip() if len(cols) > 0 else ''
            if trademark == "DOJI SG":
                buy_price = cols[1].find('span', class_='fixW').text.strip()
                sell_price = cols[2].find('span', class_='fixW').text.strip()
    
                data.append({
                    'date': ngay,
                    'trademark': trademark,
                    'buy_price': buy_price,
                    'sell_price': sell_price
                }) 
        time.sleep(1)  # Tạm dừng để tránh bị chặn
    except Exception as e:
        print(f"Lỗi khi xử lý dữ liệu cho ngày {ngay}: {e}")
        continue

# Ghi ra file CSV
df = pd.DataFrame(data)
df.to_csv("data/gia_vang_DOJISG_2020_2025.csv", index=False, encoding='utf-8')
print("Đã lưu dữ liệu vào file 'gia_vang_DOJISG.csv'")
