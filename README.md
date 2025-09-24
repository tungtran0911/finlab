# FinLab - EDA, Backtest & RAG Chatbot

FinLab là một ứng dụng phân tích tài chính được xây dựng với Streamlit, cung cấp các tính năng EDA, backtesting và chatbot RAG để hỏi đáp về tài chính.

## 🚀 Tính năng

- **📊 Overview**: Xem dữ liệu giá cổ phiếu
- **📈 EDA**: Phân tích dữ liệu với thống kê mô tả
- **🔄 Backtest**: Test 2 chiến lược (SMA Crossover & Mean Reversion)
- **📡 Signals**: Xem tín hiệu giao dịch
- **🤖 Chatbot**: Hỏi đáp RAG dựa trên tài liệu tài chính

## 🏗️ Kiến trúc

```
finlab/
├── app/                    # Streamlit app
│   ├── app.py             # Entry point
│   ├── pages/             # Các trang
│   ├── components/        # UI components
│   └── rag/              # RAG system
├── src/                   # Core logic
│   ├── ingest.py         # Data ingestion
│   ├── backtest.py       # Backtesting strategies
│   ├── metrics.py        # Performance metrics
│   └── utils.py          # Utilities
├── data/                  # Data storage
└── notebooks/            # Jupyter notebooks
```

## 🛠️ Tech Stack

- **Python 3.10+**
- **Streamlit** - UI framework
- **yfinance** - Data ingestion
- **pandas, numpy** - Data processing
- **plotly** - Visualization
- **sentence-transformers** - Embeddings
- **FAISS** - Vector search
- **scipy** - Statistical analysis

## ⚡ Chạy nhanh

### 1. Setup
```bash
make setup
```

### 2. Tải dữ liệu
```bash
make ingest
```

### 3. Build RAG index
```bash
make build-index
```

### 4. Chạy app
```bash
make run
```

App sẽ mở tại `http://localhost:8501`

## 📊 Dữ liệu

- **Nguồn**: yfinance (cổ phiếu Australia: CBA, BHP, WES, WOW, CSL)
- **Fallback**: Sample data nếu không tải được
- **Format**: Parquet files trong `data/processed/`

## 🔄 Chiến lược Backtest

### SMA Crossover
- Mua khi SMA ngắn hạn > SMA dài hạn
- Tham số mặc định: SMA 50 & 200 ngày

### Mean Reversion
- Mua khi giá < mean - z*std
- Tham số mặc định: Lookback 20 ngày, z-score 1.0

## 📈 Metrics

- **CAGR**: Compound Annual Growth Rate
- **Sharpe Ratio**: Risk-adjusted return
- **Max Drawdown**: Maximum loss from peak

## 🤖 RAG Chatbot

- **Knowledge Base**: Methodology & Glossary
- **Embeddings**: sentence-transformers/all-MiniLM-L6-v2
- **Search**: FAISS vector search
- **Optional**: OpenAI API integration

## 🚀 Deploy

### Streamlit Community Cloud
1. Connect GitHub repo
2. Set entry point: `app/app.py`
3. Deploy

### Hugging Face Spaces
1. Create new Space (Streamlit)
2. Upload repo
3. Deploy

### Docker
```bash
docker build -t finlab .
docker run -p 8501:8501 finlab
```

## 🔧 Cấu hình

### Environment Variables
```bash
# Copy env.example to .env
cp env.example .env

# Optional: OpenAI API key
OPENAI_API_KEY=your_key_here
```

### Makefile Commands
```bash
make setup      # Setup virtual environment
make ingest     # Download data
make build-index # Build RAG index
make run        # Run Streamlit app
```

## 📝 Giới hạn

- Không tính phí giao dịch
- Không tính slippage
- Dữ liệu lịch sử có thể không phản ánh tương lai
- Không xem xét tác động giao dịch lên thị trường

## 🔮 Hướng phát triển

- [ ] Transaction costs
- [ ] Out-of-sample testing
- [ ] Walk-forward analysis
- [ ] Thêm chỉ báo kỹ thuật (ATR, Bollinger Bands)
- [ ] Reranking với cross-encoder
- [ ] Tự động tạo báo cáo PDF

## 📄 License

MIT License

## 🤝 Contributing

1. Fork repo
2. Create feature branch
3. Commit changes
4. Push to branch
5. Create Pull Request

## 📞 Support

Nếu gặp vấn đề, hãy tạo issue trên GitHub.
