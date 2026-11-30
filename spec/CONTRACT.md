# Hợp đồng POC. Bàn đọc động cơ

Trạng thái. ĐÃ DUYỆT bởi Nguyễn Cảnh Lâm ngày 30/11/2026 lúc 13:49 giờ Việt Nam (06:49 UTC). Dự báo đã đóng băng trước đó lúc 06:39:37 UTC theo đúng bản này.

## 1. Mục tiêu

Kiểm chứng rằng phương pháp đọc theo động cơ, chạy trên một nguồn sự thật có tổ chức, cho phán đoán tốt hơn cách đọc nghĩa đen. Đo bằng điểm số, không bằng cảm nhận.

Ca thử nghiệm là đợt tin đồn AI phá mật mã từ 15 đến 30/11/2026. Phép thử tự nhiên là tuyên bố số 1 của CIRG cùng các công bố trong cửa sổ phân xử ghi ở `spec/worlds.yaml`.

## 2. Tiêu chuẩn

Gồm bốn bộ quy tắc, đều nằm trong `spec/`.

Schema và tầng nguồn ở `STANDARDS.md`. Bộ năm thế giới đóng băng với tiêu chí phân xử đo được ở `worlds.yaml`. Rubric gán nhãn có mốc neo ở `RUBRIC.md`. Các cổng fail-loud ở `STANDARDS.md` mục 4, thi hành bằng `tools/gates.py`.

Tham số engine được khai báo trước, không chỉnh sau khi đóng băng. Hệ số độc lập λ lấy mẫu Beta với trung bình 0,35 và độ tập trung 10. Độ thẳng thắn của mỗi tác nhân lấy mẫu Beta quanh giá trị người gán nhãn đặt, độ tập trung 10. Số lần lấy mẫu là 4.000, seed 20261130. Hệ số pha loãng q theo tầng là P 1,0; S 0,75; H 0,5; X 0,25; sự kiện chưa chụp được nguồn nhân thêm 0,8.

## 3. Nghiệm thu

POC đạt khi có đủ bốn thứ.

Thứ nhất, dự báo đóng băng có hash SHA-256 và mốc thời gian trước tuyên bố số 1 của CIRG. Thứ hai, điểm Brier đa lớp của cách đọc theo động cơ, so với cách đọc nghĩa đen và với prior thuần, sau khi phân xử. Thứ ba, toàn bộ dữ liệu, nhãn và lý do tái lập được bằng `tools/run_all.sh`. Thứ tư, một tài liệu phương pháp đủ để áp cho ca thứ hai.

## 4. Vai trò

Con người xuất hiện ở ba điểm. Anh Lâm duyệt mục tiêu, duyệt tiêu chuẩn và nghiệm thu kết quả. Anh có thể nộp thêm một bộ nhãn tại `labels/L.json` làm đối chứng người thật. Claude thực hiện thu thập, lập sổ, hai lượt gán nhãn mù, engine, đóng băng và chấm điểm.

## 5. Giới hạn đã biết

Mọi nhãn là phán đoán. Hai lượt gán nhãn của Claude dùng chung một mô hình nền, nên độ lệch giữa chúng thấp hơn độ lệch giữa hai người độc lập thật. Mốc thời gian đóng băng hiện dựa vào git cục bộ và thời điểm công bố artifact; muốn có bằng chứng bên ngoài cần đẩy commit lên một repo công khai.
