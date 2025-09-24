# Phương pháp luận FinLab

## Tổng quan
FinLab sử dụng các phương pháp backtesting và phân tích kỹ thuật để đánh giá hiệu quả của các chiến lược giao dịch.

## Chiến lược SMA Crossover
- **Công thức**: Mua khi SMA ngắn hạn > SMA dài hạn, bán khi ngược lại
- **Tham số mặc định**: SMA 50 ngày và SMA 200 ngày
- **Giả định**: Không có phí giao dịch, thanh khoản đầy đủ

## Chiến lược Mean Reversion
- **Công thức**: Mua khi giá < mean - z*std, bán khi giá > mean + z*std
- **Tham số mặc định**: Lookback 20 ngày, z-score entry 1.0
- **Giả định**: Giá có xu hướng quay về trung bình

## Metrics đánh giá

### CAGR (Compound Annual Growth Rate)
CAGR = (Giá trị cuối / Giá trị đầu)^(252/số ngày) - 1

### Sharpe Ratio
Sharpe = sqrt(252) * (Mean Return / Std Return)

### Maximum Drawdown
MaxDD = Min((Equity / Equity Peak) - 1)

## Giả định và hạn chế
- Không tính phí giao dịch
- Không tính slippage
- Dữ liệu lịch sử có thể không phản ánh tương lai
- Không xem xét tác động của việc giao dịch lên thị trường
