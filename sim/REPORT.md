# Báo cáo chạy thử trọn quy trình (giả lập)

Bản đóng băng: predictions_2026-11-30T063937Z.json. Không phần nào của báo cáo này thay đổi bản đóng băng.

## Dự báo

| Bộ dự báo | W0 | W1 | W2 | W3 | W4 |
|---|---|---|---|---|---|
| Gộp theo động cơ (đóng băng) | 17% | 49% | 27% | 7% | 0% |
| Gộp nghĩa đen (đóng băng) | 0% | 30% | 69% | 1% | 0% |
| Prior gộp | 55% | 28% | 10% | 6% | 2% |
| A động cơ | 11% | 47% | 32% | 10% | 1% |
| A nghĩa đen | 0% | 19% | 79% | 2% | 0% |
| B động cơ | 22% | 51% | 23% | 4% | 0% |
| B nghĩa đen | 0% | 41% | 59% | 1% | 0% |
| L_sim động cơ (giả lập) | 4% | 33% | 48% | 15% | 1% |
| L_sim nghĩa đen (giả lập) | 0% | 3% | 95% | 3% | 0% |

## Điểm Brier nếu thế giới thật là

Thấp hơn là tốt hơn. Tối đa 2.

| Bộ dự báo | W0 | W1 | W2 | W3 | W4 | Kỳ vọng |
|---|---|---|---|---|---|---|
| Gộp theo động cơ (đóng băng) | 1.013 | 0.368 | 0.799 | 1.210 | 1.339 | 0.654 |
| Gộp nghĩa đen (đóng băng) | 1.564 | 0.970 | 0.185 | 1.541 | 1.565 | 0.895 |
| Prior gộp | 0.292 | 0.842 | 1.192 | 1.282 | 1.352 | 0.877 |
| A động cơ | 1.111 | 0.407 | 0.709 | 1.143 | 1.328 | 0.660 |
| A nghĩa đen | 1.665 | 1.288 | 0.079 | 1.628 | 1.665 | 1.045 |
| B động cơ | 0.927 | 0.341 | 0.902 | 1.288 | 1.361 | 0.660 |
| B nghĩa đen | 1.508 | 0.697 | 0.336 | 1.499 | 1.510 | 0.791 |
| L_sim động cơ (giả lập) | 1.282 | 0.703 | 0.406 | 1.058 | 1.345 | 0.745 |
| L_sim nghĩa đen (giả lập) | 1.898 | 1.846 | 0.004 | 1.842 | 1.898 | 1.351 |

## Trọng tài mù

Ca rõ khớp khóa: 5/5. Ca mập mờ khớp khóa: 2/3.

| Tuyên bố | Ý định | Mập mờ | Trọng tài | Tin chắc | Khớp |
|---|---|---|---|---|---|
| S1 | W2 |  | W2 | cao | có |
| S2 | W1 | có | W1 | thấp | có |
| S3 | W0 |  | W0 | cao | có |
| S4 | W4 |  | W4 | trung bình | có |
| S5 | W2 | có | W2 | cao | có |
| S6 | W1 |  | W1 | cao | có |
| S7 | W1 | có | W3 | thấp | KHÔNG |
| S8 | W3 |  | W3 | cao | có |

Ghi chú của trọng tài về tiêu chí:

- Ghi thứ tự nghiêm trọng tường minh: W4 > W3 > W2 > W1 > W0.
- Tiêu chí W3 phải giới hạn vào bộ tham số đã chuẩn hóa (ML-KEM, ML-DSA, nêu rõ có tính SLH-DSA, FN-DSA hay không); sửa 'tác giả lược đồ' thành 'tác giả của lược đồ đã chuẩn hóa' và ghi rõ lược đồ ngoài chuẩn như HAWK không tính.
- Định nghĩa 'được công bố': bản đầy đủ công khai trên IACR ePrint, arXiv hoặc trang chính thức, hay chỉ cần CIRG xác nhận kết quả tồn tại.
- Quy định trường hợp bài hứa đăng sau ngày đóng sớm: gia hạn, hay phân xử theo hồ sơ tại ngày đóng.
- W4: thay 'công bố thừa số' bằng 'thừa số được công bố hoặc được ít nhất hai bên độc lập xác minh'; nói rõ bên chọn modulus có được trùng bên xác minh không.
- Điều kiện 'chưa công bố trước 30/11/2026' cần cách kiểm: lấy ngày đăng bản thảo đầu tiên hoặc ngày tuyên bố đầu tiên của nguồn phân xử.
- W1: nói rõ NIST im lặng có được tính là 'không khuyến nghị đổi tham số' không.
- W2: 'nhanh hơn đáng kể' nên giao cho CIRG phán, ví dụ cần CIRG nói 'substantial' hoặc 'significant'.
- Quy định khi CIRG không đồng thuận: lấy kết luận chung của tuyên bố hay cần đồng thuận đầy đủ.
- Danh sách nguồn phân xử nên nói phòng lab không thuộc ba tổ chức nêu tên thì thông báo của họ chỉ có giá trị khi CIRG xác nhận.

## Người nghiệm thu (giả lập)

Đối chiếu bốn điều kiện nghiệm thu trong `spec/CONTRACT.md`, với dữ liệu giả lập ở vị trí kết quả thật.

| Điều kiện | Trạng thái | Căn cứ |
|---|---|---|
| Dự báo đóng băng có hash và mốc thời gian trước tuyên bố CIRG | Đạt | `freeze/FROZEN.txt`, commit đẩy lên GitHub lúc khoảng 06:51 UTC ngày 30/11; CIRG chưa công bố khi kiểm lại |
| Điểm Brier so với đọc nghĩa đen và prior | Đạt ở chế độ chạy thử | Lệnh `engine.py score` chạy thông, cổng G5 khớp gói; ma trận đủ năm thế giới |
| Tái lập được | Đạt | Clone sạch từ GitHub chạy lại khớp đến chữ số thứ tư |
| Tài liệu phương pháp đủ cho ca thứ hai | Đạt bản 0.1 | `METHOD.md` |

Điều kiện chưa thể đạt trong chạy thử: kết quả thật. Một lỗ hổng tiêu chí đã được tìm thấy và có bản vá đề xuất tại `spec/CLARIFICATIONS_v1.1.md`, cần duyệt trước tuyên bố CIRG.

## Rút kinh nghiệm

1. Chạy thử tiêu chí phải làm TRƯỚC khi đóng băng. Ca này làm sau, may là trước khi phân xử.
2. Câu chữ của `resolves_if` phải được viết lại từ `definition`, không viết độc lập, vì chính độ vênh giữa hai câu đã tạo lỗ hổng S7.
3. Kỳ vọng Brier tính theo phân phối của chính bộ dự báo gộp luôn nghiêng về bộ ấy; cột này chỉ để tham khảo, không dùng để chọn phương pháp.
4. Bộ giả lập người gán nhãn L đọc hành động lập CIRG mạnh tay hơn hẳn hai lượt mù, đẩy W3 lên 15%. Nhãn thật của anh Lâm sẽ cho biết bản giả lập lệch người thật đến đâu.
