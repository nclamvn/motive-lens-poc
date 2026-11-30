# Làm rõ tiêu chí phân xử, phiên bản 1.1

Trạng thái. ĐÃ DUYỆT bởi Nguyễn Cảnh Lâm ngày 30/11/2026 lúc 19:10 giờ Việt Nam (12:10 UTC). Lúc duyệt, tuyên bố số 1 của CIRG vẫn ghi "This statement has not been published yet" (kiểm lại lúc 12:1x UTC) và Anthropic chưa công bố bản thảo nào về kết quả mới. Bản làm rõ có hiệu lực cho mọi lần phân xử từ đây. Dự báo vòng 1 và vòng 2 giữ nguyên, vì bản làm rõ không đổi định nghĩa thế giới.

Nguồn gốc. Chạy thử với trọng tài mù trên tám tuyên bố giả định (`sim/REPORT.md`). Trọng tài khớp khóa 5/5 ca rõ và 2/3 ca mập mờ. Ca sai là S7: một tấn công cổ điển phá một lược đồ lưới NGOÀI chuẩn, tác giả lược đồ thừa nhận cần tham số mới. Đọc theo chữ, câu "tác giả lược đồ thừa nhận" khiến ca này rơi vào W3, trái với định nghĩa W3 vốn chỉ nói về tham số đã chuẩn hóa. Đây đúng là dạng kết quả gần với tấn công HAWK tháng 7, nên lỗi này có xác suất xảy ra thật.

Nguyên tắc. Bản làm rõ không đổi định nghĩa năm thế giới mà người gán nhãn đã đọc, không đổi dự báo đóng băng. Nó chỉ sửa câu chữ của `resolves_if` cho khớp với `definition`, và điền các khoảng trống thủ tục.

## Các điểm làm rõ

1. Thứ tự nghiêm trọng là W4 > W3 > W2 > W1 > W0.

2. W3 chỉ tính các lược đồ NIST đã ban hành thành chuẩn FIPS: ML-KEM, ML-DSA, SLH-DSA, và FN-DSA nếu đã ban hành trước ngày phân xử. Câu "tác giả lược đồ thừa nhận" được hiểu là tác giả của một lược đồ đã chuẩn hóa. Lược đồ ứng viên hoặc ngoài chuẩn, như HAWK, không thỏa W3; kết quả như vậy được xét theo W1 hoặc W2.

3. "Được công bố" nghĩa là có ít nhất một trong hai: bản thảo đầy đủ công khai trên IACR ePrint, arXiv hoặc trang chính thức của tác giả; hoặc tuyên bố của CIRG xác nhận kết quả tồn tại và mô tả loại kết quả. Lời của một phòng lab hay cá nhân không thuộc danh sách nguồn phân xử chỉ được tính khi CIRG xác nhận.

4. Nếu đến ngày đóng, kết quả mới được xác nhận nhưng bản thảo hứa đăng sau, phân xử theo hồ sơ công khai tại ngày đóng; không gia hạn.

5. "Chưa công bố trước 30/11/2026" được kiểm bằng ngày đăng bản thảo đầu tiên, hoặc ngày tuyên bố đầu tiên của nguồn phân xử nếu không có bản thảo.

6. W1. NIST im lặng được tính là không khuyến nghị đổi tham số.

7. W2. "Nhanh hơn đáng kể" được coi là thỏa khi CIRG hoặc tác giả mô tả cải tiến là đáng kể, hoặc nêu cải tiến về bậc độ phức tạp.

8. W4. Thỏa khi thừa số được công bố công khai, HOẶC được ít nhất hai bên độc lập xác minh và CIRG xác nhận. Bên chọn modulus không được là bên tuyên bố đã phá.

9. Khi CIRG không đồng thuận đầy đủ, lấy kết luận chung của tuyên bố, kèm ghi chú bất đồng.
