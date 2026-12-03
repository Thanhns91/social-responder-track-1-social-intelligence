# Bảng 1 · Social Intelligence

LumaPlay nhận bình luận từ Facebook, YouTube và TikTok. Hãy xây dựng công cụ giúp người trực kênh biết khán giả đang nói về điều gì, cảm xúc ra sao và bình luận nào cần xử lý trước.

[Đọc đề và yêu cầu M1–M4](DE_THI.md) · [Đề gốc trên Drive](https://docs.google.com/document/d/1UEYWnXE8TeIz7J5lCQg9EyZQGlMAQc3i/edit?usp=drivesdk&ouid=117228288404188032702&rtpof=true&sd=true)

## Chạy thử

Dùng Python 3.8 trở lên. Từ thư mục repo, chạy:

```sh
python starter.py --limit 3
python -m unittest -v
```

Lệnh đầu đọc ba đầu vào thật dưới dạng JSON. Khi đã cài đặt hàm `process`, chạy `python starter.py --run --limit 3` để xem đầu ra của đội.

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

Hoàn thành bốn mô-đun trong đề, bổ sung kiểm thử nghiệp vụ và hướng dẫn chạy API hoặc dashboard. Chuẩn bị demo trực tiếp với ba ca BTC chọn.

[Hướng dẫn kết nối HKT của BTC](https://docs.google.com/document/d/1xjhNESDRJasYP-oxp3lHQFMjfT-BTvKX/edit).

Workbook tham chiếu: [Users](https://drive.google.com/file/d/1vGzE816RqGjSEVYN5D4Rw-p69gDonWCz/view?usp=drivesdk) · [Activity](https://docs.google.com/spreadsheets/d/1LnE3dHFiOa8kiAUtEg812qaZGXVby0pH/edit?usp=drivesdk&ouid=117228288404188032702&rtpof=true&sd=true)
