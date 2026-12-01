# Báo cáo kiểm engine v2

Spec ở `spec/ENGINE_v2.md`. Trình tự: chốt spec (commit 50fbce4), chạy v2.0 trên seed 777 và TRƯỢT, chẩn đoán trên tập dò seed 1001, chốt v2.1 (commit 7795e87), chạy v2.1 trên seed mới 4242, rồi mới hồi cứu vụ mật mã.

## Tập kiểm v2.1 (seed 4242, 300 ca mỗi chế độ, Brier trung bình, thấp là tốt)

| Chế độ | v1 | v2.1 | Nghĩa đen | Prior | v2.1 − v1, khoảng 90% |
|---|---|---|---|---|---|
| R1 Thật thà, người gán nhãn đánh giá thấp độ thẳng thắn | 0.405 | **0.270** | 0.260 | 0.702 | -0.135 [-0.151, -0.119] |
| R2 Dối trá, người gán nhãn đánh giá gần đúng | 0.395 | **0.295** | 0.537 | 0.659 | -0.099 [-0.116, -0.082] |
| R3 Hỗn hợp, ước lượng có nhiễu | 0.474 | **0.399** | 0.600 | 0.686 | -0.075 [-0.093, -0.056] |
| R4 Đếm trùng trên nền hỗn hợp | 0.444 | **0.407** | 0.763 | 0.658 | -0.037 [-0.055, -0.019] |
| R5 Dối có hướng (ngoài mô hình) | 0.452 | **0.373** | 0.625 | 0.690 | -0.079 [-0.099, -0.058] |
| R6 Prior lệch, thế giới thật rút đều | 0.696 | **0.572** | 0.719 | 0.913 | -0.124 [-0.147, -0.101] |

Nghiệm thu theo tiêu chí mục 4: ĐẠT.

## v2.0 (seed 777), trượt, giữ lại để đối chiếu

| Chế độ | v1 | v2.0 |
|---|---|---|
| R1 | 0.403 | 0.458 |
| R2 | 0.440 | 0.487 |
| R3 | 0.450 | 0.503 |
| R4 | 0.440 | 0.496 |
| R5 | 0.456 | 0.498 |
| R6 | 0.666 | 0.671 |

## Hồi cứu vụ mật mã (ĐÃ BIẾT ĐÁP ÁN, không tính là bằng chứng nghiệm thu)

| Vòng | v1 | v2.1 | Nghĩa đen | G6 tỷ lệ đảo (A / B) |
|---|---|---|---|---|
| Vòng 1 | 0.799 | **0.512** | 0.185 | 50% / 36% |
| Vòng 2 | 0.794 | **0.513** | 0.157 | 49% / 34% |
| Vòng 3 | 0.737 | **0.471** | 0.072 | 48% / 32% |
| Vòng 4 | 0.288 | **0.209** | 0.000 | 34% / 48% |

## Đọc kết quả

1. v2.1 tốt hơn v1 rõ rệt ở mọi chế độ giả lập, và tốt hơn đọc nghĩa đen ở mọi chế độ có nguồn dối hoặc đếm trùng. Ở chế độ thật thà (R1), nghĩa đen vẫn nhỉnh hơn một chút. Điều này là tự nhiên, vì khi ai cũng nói thật thì tin theo chữ là gần tối ưu.
2. Trong vụ mật mã, v2.1 giảm Brier khoảng một phần ba ở ba vòng đầu, nhưng vẫn thua nghĩa đen. Nguyên nhân gốc là prior W2 10% của hai người gán nhãn. Engine không thể tự sửa một prior sai.
3. Cổng G6 bật cờ "mong manh" ở cả bốn vòng: 32–50% số prior lân cận làm đổi thế giới đứng đầu. Nếu có G6 từ vòng 1, bàn phán đoán đã được cảnh báo rằng thứ tự W1, W2 không đáng tin. Đây là giá trị chính của v2 trong vụ này: nó không đoán đúng hơn bao nhiêu, nhưng biết mình đang không chắc.
4. Học độ thẳng thắn (F1) gần như không dịch chuyển trong vụ này, vì mỗi tác nhân chỉ có vài dòng. Phần cải thiện chủ yếu đến từ việc bỏ λ thấp toàn cục và prior chống quá tự tin. Học độ thẳng thắn cần nhiều ca, hoặc nhiều dòng cho mỗi tác nhân.

## Giới hạn

Bộ giả lập sinh dữ liệu từ chính dạng likelihood của engine (trừ R5). Kết quả giả lập là điều kiện cần. Bằng chứng đủ chỉ đến từ nhiều ca thật được đăng ký trước, có prior do người đặt.

## v2.2, prior động (spec mục 6)

Trình tự: chốt spec và sổ đột phá (commit d7e2de8); phát hiện và sửa lỗi rò tương lai ở G7 trước khi có kết quả nào (so theo ngày đã để lọt B07); chốt bộ giả lập; chạy seed 5151; rồi mới hồi cứu.

### Giả lập (seed 5151, 300 ca mỗi chế độ)

| Chế độ | v2.1 | v2.2 | Nghĩa đen | v2.2 − v2.1, khoảng 90% |
|---|---|---|---|---|
| R1 | 0.267 | **0.283** | 0.235 | +0.016 [+0.006, +0.026] |
| R2 | 0.312 | **0.322** | 0.511 | +0.010 [+0.001, +0.019] |
| R3 | 0.361 | **0.379** | 0.572 | +0.018 [+0.009, +0.028] |
| R4 | 0.344 | **0.353** | 0.744 | +0.009 [+0.000, +0.019] |
| R5 | 0.330 | **0.343** | 0.531 | +0.013 [+0.004, +0.023] |
| R6 | 0.574 | **0.549** | 0.646 | -0.025 [-0.038, -0.012] |
| R7 Thế giới tăng tốc | 0.534 | **0.448** | 0.719 | -0.086 [-0.107, -0.065] |
| R7s Đối chứng tĩnh | 0.385 | **0.393** | 0.566 | +0.008 [-0.005, +0.021] |

Nghiệm thu: ĐẠT. Cái giá: ở các chế độ đứng yên, v2.2 tệ hơn v2.1 từ 0,009 đến 0,018, vì nhiễu Poisson trong sổ đột phá đôi khi bị đọc thành tăng tốc. Lợi ích: −0,086 ở thế giới tăng tốc, −0,025 khi prior lệch.

### Hồi cứu vụ mật mã (ĐÃ BIẾT ĐÁP ÁN; thiết kế v2.2 được gợi ý từ chính vụ này, nên đây không phải bằng chứng nghiệm thu)

| Vòng | v1 | v2.1 | v2.2 | Nghĩa đen | Đứng đầu theo v2.2 | G6 (A / B) |
|---|---|---|---|---|---|---|
| Vòng 1 | 0.799 | 0.512 | **0.340** | 0.185 | W2 (54%) | 42% / 53% |
| Vòng 2 | 0.794 | 0.513 | **0.341** | 0.157 | W2 (54%) | 43% / 57% |
| Vòng 3 | 0.737 | 0.471 | **0.306** | 0.072 | W2 (57%) | 40% / 53% |
| Vòng 4 | 0.288 | 0.209 | **0.122** | 0.000 | W2 (73%) | 28% / 38% |

Prior động tại vòng 1 dùng B01–B06 (B07 bị G7 loại): tốc độ tăng 0.19/tháng, thời gian bán hủy của tần suất nền 3.7 tháng, ε_dyn = 0.6, Λ = 0.87.

Đọc kết quả. Với prior động, W2 đứng đầu ngay từ vòng 1 (khoảng 55%), so với 27% ở v1. Brier vòng 1 giảm từ 0,80 xuống 0,34. Đọc nghĩa đen vẫn tốt hơn, và G6 vẫn báo mong manh ở cả bốn vòng. Điều đó đúng: với chừng ấy bằng chứng, W1 và W2 thật sự sát nhau, và một engine trung thực phải nói thế.
