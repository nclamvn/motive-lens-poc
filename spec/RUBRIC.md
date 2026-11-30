# Rubric gán nhãn

Phiên bản 1. Người gán nhãn đọc `spec/worlds.yaml`, `data/actors.yaml` và `data/events.yaml`. Không đọc nhãn của người khác trước khi nộp.

## 1. Prior cho năm thế giới

Xác suất mỗi thế giới là thật, xét trên hiểu biết nền về lĩnh vực trước khi đọc sổ sự kiện. Tổng bằng 1. Kèm một câu lý do.

## 2. Độ thẳng thắn của mỗi tác nhân

Một số từ 0,02 đến 0,98. Đây là xác suất một phát ngôn của tác nhân phản ánh đúng điều họ biết, thay vì được nói ra vì lý do chiến lược bất kể thế giới thật ra sao. Kèm một câu nêu động cơ chính khiến bạn chọn con số ấy.

Hành động có chi phí, loại `act` trong sổ, luôn được engine tính với độ thẳng thắn bằng 1. Bạn không chấm độ thẳng thắn cho hành động.

## 3. Khả năng trung thực T cho từng sự kiện và từng thế giới

Với mỗi sự kiện và mỗi thế giới, chấm một số T từ 0,01 đến 0,99. T là xác suất sự kiện ấy xảy ra đúng như được ghi, NẾU thế giới đó là thật VÀ tác nhân hành xử theo những gì họ thật sự biết.

Mốc neo:

| T | Nghĩa |
|---|---|
| 0,05 | Rất lạ nếu điều này xảy ra trong thế giới này |
| 0,25 | Không hợp lắm, nhưng có thể |
| 0,50 | Không cho biết gì về thế giới này |
| 0,75 | Khá tự nhiên trong thế giới này |
| 0,95 | Gần như chắc chắn xảy ra trong thế giới này |

Chỉ có tỷ lệ giữa năm con số của một sự kiện là quan trọng. Một sự kiện có năm số bằng nhau không mang thông tin. Đó là câu trả lời hợp lệ và thường đúng với những câu nói xã giao.

Mỗi sự kiện bắt buộc có một câu lý do, tối thiểu 15 ký tự, nói điều sự kiện thật sự cho biết sau khi đã trừ động cơ.

## 4. Những điều không được làm

Không dùng thông tin xảy ra sau thời điểm chốt dữ liệu ghi trong `data/events.yaml`. Không tra cứu thêm nguồn ngoài sổ để chấm T. Nếu cho rằng một sự kiện bị ghi sai, nêu ở trường `flags`, vẫn chấm như được ghi.

## 5. Định dạng nộp

Một file JSON theo mẫu `labels/TEMPLATE.json`.
