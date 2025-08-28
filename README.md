# Gold Price Prediction

## 📌 Giới thiệu  
Dự án này tập trung vào việc **dự đoán giá vàng tại Việt Nam** dựa trên dữ liệu lịch sử giá vàng và tỷ giá USD.  
Mục tiêu là xây dựng một mô hình học máy (Machine Learning / Deep Learning) giúp dự báo xu hướng giá vàng trong tương lai để hỗ trợ việc đầu tư và phân tích tài chính.  

## 📂 Cấu trúc thư mục
├── data_crawl_gold.py # Script crawl dữ liệu giá vàng từ trang 24h
├── data_crawl_usd.py # Script crawl dữ liệu USD từ trang 24h
├── gold_price_predict.ipynb # Notebook xây dựng mô hình dự đoán giá vàng
├── data/ # Thư mục chứa dữ liệu sau khi crawl
│ ├── gold_price.csv
│ ├── usd_price.csv
└── README.md # Tài liệu mô tả dự án

markdown
Copy code

## 📊 Dữ liệu
- **Nguồn**: Trang web [24h.com.vn](https://www.24h.com.vn/)  
- **Khoảng thời gian**: Từ năm 2017 đến tháng 08/2025  
- **Thuộc tính chính**:  
  - `date`: Ngày giao dịch  
  - `sell_price`: Giá bán vàng  
  - `buy_price`: Giá mua vàng  
  - `usd`: Tỷ giá USD  

## ⚙️ Các bước thực hiện
1. **Thu thập dữ liệu**:  
   - Sử dụng `data_crawl_gold.py` để lấy dữ liệu giá vàng.  
   - Sử dụng `data_crawl_usd.py` để lấy dữ liệu tỷ giá USD.  

2. **Xử lý dữ liệu**:  
   - Ghép 2 nguồn dữ liệu (giá vàng + USD).  
   - Làm sạch dữ liệu, xử lý missing values và chuẩn hóa (scaling).  

3. **Xây dựng mô hình**:  
   - Sử dụng mô hình **LSTM (Long Short-Term Memory)** để dự đoán giá vàng.  
   - Huấn luyện trên dữ liệu 2017–2024, test trên dữ liệu năm 2025.  

4. **Đánh giá kết quả**:  
   - Sử dụng các metrics như **MAE (Mean Absolute Error)** và **RMSE (Root Mean Square Error)**.  
   - Trực quan hóa kết quả dự đoán so với giá thực tế.  

## 🚀 Cách chạy project
1. Clone repo:
   ```bash
   git clone https://github.com/<your-username>/Gold-Price-Prediction.git
   cd Gold-Price-Prediction
