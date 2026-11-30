# Phán quyết số 1 (TẠM THỜI)

Ngày lập. 2026-12-01, khoảng 00:00 UTC (07:00 giờ Việt Nam).
Tiêu chí áp dụng. spec/worlds.yaml (đóng băng) và spec/CLARIFICATIONS_v1.1.md (duyệt 12:10 UTC ngày 30/11).
Trạng thái. TẠM THỜI. Theo luật đóng sớm, cửa sổ phân xử đóng 14 ngày sau tuyên bố số 1 của CIRG, tức 2026-12-14. Phán quyết chỉ đổi nếu trước ngày đó có thêm kết quả thỏa W3 hoặc W4.

## Nguồn phân xử

- C25. Tuyên bố số 1 của CIRG, "Initial Assessment of Anthropic's Findings on Lattice Cryptography", đề ngày 30/11/2026. Chụp 23:57 UTC.
- C26. Repo anthropics/formal-math, HEAD 487d559, chứa bốn bài báo và bản Lean 4. Theo báo chí, merge lúc 22:47 UTC ngày 30/11.

## Kiểm từng thế giới, từ nghiêm trọng nhất (v1.1 điểm 1)

W4. Không thỏa. Không có thừa số RSA-2048 hay chữ ký ECC giả mạo nào.

W3. Không thỏa. W3 chỉ gồm tấn công cổ điển. CIRG ghi Anthropic không cải thiện tấn công cổ điển lên bất kỳ hệ lưới chủ đạo nào. CIRG nói tấn công hiện nay cần tính toán lớn hơn rất nhiều so với tấn công tốt nhất đã biết. NIST chưa khuyến nghị đổi tham số. Chú thích của CIRG nhắc các tấn công cổ điển nhanh hơn mũ một chút dựa trên việc OpenAI bác bỏ ETH. Đó là kết quả riêng, công bố từ tháng 10, không làm tham số chuẩn rơi dưới mức tuyên bố. Không thỏa W3.

W2. THỎA.
- Thuật toán lượng tử mới: thời gian tựa đa thức n^O(log n) với hạng cố định, cho bài toán module-lattice gồm một số dạng Ring-LWE và Module-LWE trên vành cyclotomic lũy thừa hai. Đây đúng là bài toán lưới có cấu trúc theo định nghĩa.
- Nhanh hơn đáng kể (v1.1 điểm 7): cải tiến về bậc độ phức tạp, có tính tiệm cận. CIRG mô tả ý nghĩa là tiệm cận. Điểm 7 chấp nhận cải tiến về bậc.
- Chưa chạy được trên máy lượng tử hiện có: thỏa, quy mô "galactic", trên 2^1000 phép toán lượng tử cho ML-KEM-512.
- Được công bố (v1.1 điểm 3): có cả hai, bản thảo trên trang chính thức của tác giả (GitHub Anthropic) và tuyên bố CIRG mô tả loại kết quả.
- Chưa công bố trước 30/11 (v1.1 điểm 5): ngày tuyên bố và bản thảo đầu tiên đều là 30/11.

KẾT LUẬN TẠM THỜI. Thế giới thật là W2.

## Ghi chú cho người đọc

Điều kiện "nhanh hơn đáng kể" có một sắc thái. Với tham số thật của ML-KEM, ML-DSA, tấn công mới lại CHẬM hơn tấn công cũ. Nó chỉ nhanh hơn về bậc khi bậc vành n tăng. Định nghĩa W2 không phân biệt hai nghĩa này. Điểm 7 của v1.1 nghiêng về chấp nhận cải tiến về bậc, nên phán quyết là W2. Đây là ca biên đáng ghi lại cho v2: tách "nhanh hơn tiệm cận" với "nhanh hơn ở tham số đang dùng".

## Điểm Brier (thấp là tốt, 0 là hoàn hảo, 2 là tệ nhất)

| Vòng đóng băng | Theo động cơ | Nghĩa đen | Prior |
|---|---|---|---|
| Vòng 1, 06:39 UTC | 0.7995 | 0.1847 | 1.1916 |
| Vòng 2, 07:10 UTC | 0.7942 | 0.1572 | 1.1916 |
| Vòng 3, 12:14 UTC | 0.7372 | 0.0715 | 1.1916 |
| Vòng 4, 15:44 UTC | 0.2875 | 0.0000 | 1.1916 |

Cả bốn vòng đóng băng đều trước khi Anthropic đẩy bài (22:47 UTC) và trước khi CIRG đăng tuyên bố (sau 15:39 UTC, lần kiểm cuối thấy còn trống).

## Hồi cứu

1. Đọc nghĩa đen thắng ở cả bốn vòng. Đọc theo động cơ vẫn tốt hơn prior rất nhiều, nhưng thua nghĩa đen.
2. Nguyên nhân chính là prior. Hai người gán nhãn (cùng là Claude) đặt W2 ở 10%, W1 ở 25–30% theo tần suất nền. Thử độ nhạy lúc 12:23 UTC cho thấy chỉ cần prior W2 khoảng 16–17% là thứ tự đảo. Bằng chứng đặc thù chỉ về W2 có từ vòng 1 (E02 Leverrier, E10 Boneh).
3. Nguyên nhân phụ là hệ số độc lập λ áp đồng đều. Nó dìm cả bằng chứng kiểm chứng được bằng tính toán (E30, hash khớp), nên vòng 4 vẫn để W1 30%.
4. Trong vụ này, các phát ngôn nói thẳng điều mình biết, kể cả của bình luận viên. Giả định trung tâm của cách đọc theo động cơ (phát ngôn lệch khỏi thực tế vì lợi ích) không đúng ở đây. Một ca không chứng minh gì, nhưng là dữ liệu.
5. Cổng và cờ hoạt động. Lỗi đếm trùng (E23, E27), diễn giải lẫn vào sự kiện (E26), lời lẫn vào hành động (E28, E29) đều được bắt trước khi đóng băng.

## Việc cho v2

- Prior phải do người thật đặt, hoặc tối thiểu do nhiều mô hình khác nhau đặt, kèm thử độ nhạy bắt buộc trước khi đóng băng.
- λ theo loại bằng chứng: phép tính tái lập được và hành động có cam kết được trọng số đầy đủ.
- Định nghĩa thế giới tách "nhanh hơn tiệm cận" với "nhanh hơn ở tham số đang dùng".
- Cần nhiều ca ngắn hạn để đo, một ca chỉ là một điểm.
