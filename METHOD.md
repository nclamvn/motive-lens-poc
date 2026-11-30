# Phương pháp Bàn đọc động cơ

Phiên bản 0.1, rút từ ca thử nghiệm đầu tiên. Dùng cho mọi ca mà phát ngôn của người có trách nhiệm che lấp thực tế, vì an toàn, vì rủi ro hay vì lợi ích.

## Ý tưởng

Một phát ngôn không mô tả thực tại. Nó cho biết người có trách nhiệm muốn thực tại được hiểu theo nghĩa nào. Phương pháp đọc mỗi phát ngôn như hành vi của một người có động cơ, và hỏi thế giới nào phải đúng thì họ mới nói và làm đúng như đã quan sát.

## Bảy bước, theo đúng thứ tự

1. Hợp đồng. Con người chốt mục tiêu, tiêu chuẩn và cách nghiệm thu. Bộ thế giới phải loại trừ nhau, có tiêu chí phân xử đo được, có thứ tự nghiêm trọng, có cửa sổ phân xử và danh sách nguồn phân xử.

2. Chạy thử tiêu chí. Trước khi gán nhãn, soạn các kết quả giả định, gồm cả ca mập mờ cố ý, rồi cho một trọng tài mù phân xử. Ca nào trọng tài lệch với ý người soạn là lỗ hổng tiêu chí, phải vá ngay. Trong ca đầu tiên, bước này được làm muộn và đã tìm ra một lỗ hổng có xác suất xảy ra thật.

3. Bản chụp. Lưu nguyên trạng nguồn gốc với SHA-256, append-only. Ưu tiên bản ghi không sửa được như lịch sử git. Nguồn không chụp được thì ghi rõ và pha loãng.

4. Sổ sự kiện. Chỉ ghi điều kiểm được. Tách giá trị (ai đã nói hay làm gì) khỏi tuyên bố (điều họ khẳng định). Phân loại lời nói và hành động có chi phí. Xếp tầng nguồn P, S, H, X theo luật cứng. Không phân loại chủ quan nào được nằm trong lớp này.

5. Nhãn diễn giải. Nhiều người gán nhãn độc lập, mù với nhau, cùng một rubric có mốc neo. Mỗi người chấm prior, độ thẳng thắn của từng tác nhân và khả năng T của từng sự kiện dưới từng thế giới, mỗi con số kèm một câu lý do. Chỗ các người gán nhãn lệch nhau là bất định thật.

6. Engine và đóng băng. Lời nói được trộn giữa khả năng trung thực và khả năng phẳng theo độ thẳng thắn; hành động tính đủ; nguồn càng xa càng loãng; nhiều dòng kể cùng một sự kiện được giảm trọng số bằng hệ số độc lập. Độ thẳng thắn và hệ số độc lập được lấy mẫu, cho ra cả xác suất lẫn khoảng bất định. Đóng băng bằng hash và một commit lên repo công khai trước khi kết quả lộ ra.

7. Phân xử và chấm điểm. Trọng tài áp tiêu chí đã đăng ký trước. Điểm Brier đa lớp được so giữa đọc theo động cơ, đọc nghĩa đen và prior thuần. Ghi lại nhãn nào sai và vì sao, rồi sửa rubric cho ca sau.

## Điều ca đầu tiên dạy

Mỗi cách đọc thắng ở một vùng khác nhau. Trong ma trận điểm của ca này, prior thuần thắng nếu thế giới thật là "không có gì", đọc nghĩa đen thắng nếu đúng là thuật toán lượng tử lên lưới, đọc theo động cơ thắng ở ba thế giới còn lại. Vì vậy một ca không chứng minh được gì; cần nhiều ca đã phân xử để đo hiệu chỉnh.

Hai người gán nhãn cùng mô hình nền lệch nhau ít. Cần người thật, nhất là người có chuyên môn trong lĩnh vực của ca, để có độ lệch thật.

Diễn giải rất dễ lọt vào lớp sự kiện. Cả hai người gán nhãn mù đều phát hiện một dòng như vậy. Cần một cổng kiểm riêng cho việc này.

## Khi áp cho ca mới

Thay `spec/worlds.yaml`, `data/actors.yaml`, `data/events.yaml`, bản chụp và nhãn. Engine, cổng kiểm, công cụ đóng băng và chấm điểm giữ nguyên.
