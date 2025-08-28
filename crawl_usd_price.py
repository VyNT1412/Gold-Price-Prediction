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

start = datetime(2017, 1, 1)
end = datetime.now()
for ngay in generate_date_range(start, end):
    url = f'https://www.24h.com.vn/ty-gia-ngoai-te-ttcb-c426.html?ngaythang={ngay}'
    response = requests.get(url)
    try:
        if response.status_code != 200:
            print(f"Lỗi khi tải trang {ngay}, msã lỗi: {response.status_code}")
            break

        soup = BeautifulSoup(response.content, 'html.parser')

        table = soup.find('table', class_='gia-vang-search-data-table')
        if not table:
            print(f"Không tìm thấy bảng giá vàng cho ngày {ngay}. Dừng lại.")
            break
        row = table.find('tr')
        col = row.find_all('td')
        buy_price = col[1].find('span', class_='fixW').text.strip()
        sell_price = col[2].find('span', class_='fixW').text.strip()
        data.append({
            'date': ngay,
            'buy_price': buy_price,
            'sell_price': sell_price
        }) 
        time.sleep(1) 
    except Exception as e:
        print(f"Lỗi khi xử lý dữ liệu cho ngày {ngay}: {e}")
        continue
# Ghi ra file CSV
df = pd.DataFrame(data)
df.to_csv("data/USD_price_2025.csv", index=False, encoding='utf-8')
print("Đã lưu dữ liệu vào file USD")
