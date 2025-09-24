# FinLab Quick Start Guide

## 🚀 Chạy nhanh trong 3 bước

### 1. Cài đặt dependencies
```bash
pip install -r requirements.txt
```

### 2. Tạo sample data (nếu chưa có)
```bash
python demo.py
```

### 3. Chạy ứng dụng
```bash
streamlit run app/app.py
```

## 📊 Các tính năng chính

### Overview Tab
- Xem dữ liệu giá cổ phiếu
- Chọn ticker và xem biểu đồ

### EDA Tab  
- Phân tích thống kê mô tả
- Xem daily returns và phân phối

### Backtest Tab
- Test 2 chiến lược: SMA Crossover & Mean Reversion
- Xem equity curve và metrics (CAGR, Sharpe, MaxDD)

### Signals Tab
- Xem tín hiệu giao dịch SMA crossover
- Theo dõi lịch sử tín hiệu

### Chatbot Tab
- Hỏi đáp về phương pháp và thuật ngữ tài chính
- Sử dụng RAG với FAISS vector search

## 🔧 Cấu hình nâng cao

### Tải dữ liệu thật
```bash
python -m src.ingest
```

### Build RAG index
```bash
python app/rag/build_index.py
```

### Với OpenAI API
1. Copy `env.example` thành `.env`
2. Thêm `OPENAI_API_KEY=your_key`
3. Restart app

## 🐳 Docker
```bash
docker build -t finlab .
docker run -p 8501:8501 finlab
```

## 📝 Ghi chú
- App sẽ tự động tạo sample data nếu không tải được dữ liệu thật
- RAG chatbot hoạt động với extractive mode nếu không có OpenAI key
- Tất cả tính năng đều hoạt động offline
