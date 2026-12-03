# Ca 2: NSA nhắc "phát hiện của các công ty AI" — đăng ký trước

Thời điểm chốt: xem commit. Lập trước khi có bất kỳ công bố kỹ thuật nào về nội dung được tiết lộ riêng cho chính phủ Mỹ.
Trạng thái nhãn: NHÃN CỦA CLAUDE, KHÔNG MÙ (đã đọc toàn bộ tin). Chưa qua người gán nhãn mù, chưa chạy engine. Đây là phán đoán có cấu trúc, không phải đầu ra engine.

## Câu hỏi

Ngày 02/12/2026, NSA nói các công ty AI tiên phong đã tiết lộ riêng những phát hiện ảnh hưởng đến "một số hệ mật mã đang dùng". Điều được tiết lộ thật sự là gì?

## Hai câu hỏi tách riêng

Q1. Đến 2027-01-31, nội dung kỹ thuật có được công bố công khai không (bài báo, tuyên bố CIRG, NIST hoặc NSA nêu rõ thuật toán bị ảnh hưởng)?
Q2. Trạng thái ẩn (chấm khi được công bố, thứ tự nghiêm trọng K3 > K2 > K1 > K0):
- K0: Không phải điểm yếu riêng của ECC 256 bit (ví dụ chính là kết quả lưới, hoặc thứ khác).
- K1: Điểm yếu lý thuyết của ECC 256 bit (P-256, Curve25519, secp256k1...), mức an toàn còn ít nhất 100 bit.
- K2: Mức an toàn còn 64 đến 100 bit, khả thi với quốc gia, chưa có trình diễn công khai.
- K3: Phá thực tế: dưới 64 bit, hoặc khôi phục khóa / chữ ký giả mạo công khai được xác minh độc lập.

## Bước 0: hồ sơ vùng

Vùng an ninh quốc gia và thể chế. Người biết bị ràng buộc bảo mật nên im lặng. Phát ngôn đã qua lọc pháp lý. Phần bị lược và phần lệch khỏi tiền lệ mang thông tin, nhưng phải so với chính sách cũ trước khi đọc.

## Sổ sự kiện (tóm tắt)

| Id | Tác nhân | Loại | Nội dung | Ghi chú |
|---|---|---|---|---|
| F1 | NSA | act | Khuyến cáo 02/12: chuyển PQC "ngay lập tức", viện dẫn phát hiện của các công ty AI (số nhiều) | Lệch tiền lệ: mức khẩn và viện dẫn AI là MỚI |
| F2 | NSA | act | Danh mục kiểm kê: đường cong khác P-384/P-521, EdDSA; RSA-3072/P-384 làm neo tạm | KHÔNG mới: CNSA 1.0 đã chỉ chấp nhận P-384, RSA-3072 |
| F3 | NSA/CISA/ONCD | say | Không phải mối đe dọa "tức thời và diện rộng" | Chống K3 diện rộng |
| F4 | 8 công ty | act | Tuyên bố chung ủng hộ, gồm các đối thủ trực tiếp | Phối hợp hiếm, nội dung chung chung |
| F5 | Cloudflare CEO | say | Được brief "một việc lớn"; khi hỏi RSA-2048: "có những thứ tệ hơn"; còn thời gian trước khi kỹ thuật được công bố | Có lợi ích thương mại; mơ hồ |
| F6 | Valsorda (và Curran, hàng loạt báo) | diễn giải | Đọc F2 thành gợi ý ECC 256 bit bị phá cổ điển | CÙNG CỤM với F2, không phải bằng chứng độc lập; dựa trên phần không mới |
| F7 | Hạ viện | act | Xin họp mật với Anthropic, OpenAI | Thư 30/11, trước F1, phản ứng với tin đồn |
| F8 | Anthropic, CIRG, Trail of Bits, NCSC | say | Kết quả lưới không ảnh hưởng hệ đang triển khai | Thuộc ca 1 |

## Dự báo đóng băng

Q1: P(công bố nội dung trước 2027-01-31) = 35%.

Q2:
| K0 | K1 | K2 | K3 |
|---|---|---|---|
| 35% | 30% | 25% | 10% |

Lý do chính:
1. Bằng chứng mạnh nhất cho giả thuyết ECC (F2) là phần trùng chính sách cũ, nên nặng ít hơn mức X đang đọc. Phần mới thật (F1) chỉ nói khẩn và có AI, không nói thuật toán nào.
2. F1 + F5 + F4 khó giải thích bằng riêng kết quả lưới "thiên hà" của ca 1: không ai gọi khẩn cấp vì một tấn công chậm hơn tấn công cũ ở tham số thật. Vì vậy K0 không quá 35%.
3. F3 kéo K3 xuống. F5 nói còn thời gian trước khi công bố, nên Q1 thấp.
4. Prior động: tốc độ đột phá AI trong mật mã và độ phức tạp đang tăng (B01–B07), nên không dùng tần suất nền 40 năm ECC đứng vững để đè K1, K2. Bài học G6 từ ca 1: thứ hạng K0, K1, K2 mong manh.

## Ảnh hưởng lên ca 1

Ca 1 đóng 14/12/2026. W4 chỉ thỏa khi có chữ ký giả mạo trên khóa ECC 256 bit thật được xác minh độc lập và công khai trước ngày đó. Tiết lộ riêng cho chính phủ không tính. Dự báo cập nhật: W2 giữ nguyên khoảng 97%, W4 khoảng 2%, còn lại khoảng 1%.
