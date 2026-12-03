# Bảng 1 · Social Intelligence

LumaPlay nhận bình luận từ Facebook, YouTube và TikTok. Hãy xây dựng công cụ giúp người trực kênh biết khán giả đang nói về điều gì, cảm xúc ra sao và bình luận nào cần xử lý trước.

[Đọc đề và yêu cầu M1–M4](DE_THI.md) · [Đề gốc trên Drive](https://docs.google.com/document/d/1UEYWnXE8TeIz7J5lCQg9EyZQGlMAQc3i/edit?usp=drivesdk&ouid=117228288404188032702&rtpof=true&sd=true)

## Bài giải và cách chạy

Bộ phân loại học từ nhãn công khai, chuẩn hóa tiếng Việt và emoji, rồi bỏ phiếu theo độ tương đồng TF-IDF. Đầu ra có topic, sentiment, priority, spam, confidence và needs_review. Điểm confidence là chỉ báo tương đồng, chưa được hiệu chuẩn thành xác suất. Chạy `python evaluate.py` để đo Macro F1 và F1 spam trên nhóm văn bản chuẩn hóa được giữ riêng.

Dùng Python 3.8 trở lên. Chạy từ thư mục repo:

```sh
python -m unittest -v
python solution.py --limit 3
python solution.py --batch --out results.jsonl
python solution.py --serve --port 8000
```

Mở http://127.0.0.1:8000/examples để xem đầu vào mẫu. Trong cửa sổ PowerShell thứ hai, gửi một mẫu tới API:

```powershell
$event = @(Invoke-RestMethod http://127.0.0.1:8000/examples)[0]
$body = [Text.Encoding]::UTF8.GetBytes(($event | ConvertTo-Json -Depth 8))
Invoke-RestMethod http://127.0.0.1:8000/process -Method Post -ContentType "application/json; charset=utf-8" -Body $body
```

## Dữ liệu dùng cho bảng thi

| File CSV | Số dòng |
|---|---:|
| [Social_Profiles](data/Social_Profiles.csv) | 5,900 |
| [Social_Messages](data/Social_Messages.csv) | 9,000 |
| [Social_Posts](data/Social_Posts.csv) | 680 |
| [Social_Labels_Train](data/Social_Labels_Train.csv) | 4,000 |

Dữ liệu trích từ các workbook trong thư mục Học Sinh của BTC. CSV dùng UTF-8, giữ tên cột, ô trống và thời gian GMT+7.

Nối bình luận với bài đăng qua `post_id`, với tài khoản social qua `social_user_id`, với nhãn công khai qua `message_id`. Tách tập đánh giá trước khi tinh chỉnh.

## Bản nộp

Kiểm thử nghiệp vụ nằm trong test_solution.py. API nhận sự kiện mới để giám khảo chọn ca demo.

[Hướng dẫn kết nối HKT của BTC](https://docs.google.com/document/d/1xjhNESDRJasYP-oxp3lHQFMjfT-BTvKX/edit).

Workbook tham chiếu: [Users](https://drive.google.com/file/d/1vGzE816RqGjSEVYN5D4Rw-p69gDonWCz/view?usp=drivesdk) · [Activity](https://docs.google.com/spreadsheets/d/1LnE3dHFiOa8kiAUtEg812qaZGXVby0pH/edit?usp=drivesdk&ouid=117228288404188032702&rtpof=true&sd=true)

## Kết nối HKT

Client tùy chọn cần `python -m pip install websocket-client`. Đặt HKT_URL bằng địa chỉ WebSocket đầy đủ của BTC và HKT_API_KEY bằng khóa đúng môi trường. Chạy `python hkt_client.py`. Client gửi ACK và kết quả qua cùng kết nối. Kiểm tra cấu trúc output với cấu hình chấm của BTC trước phiên Official.
