# Tiêu chuẩn dữ liệu

## 1. Ba lớp tách biệt

Lớp bản chụp ở `capture/` lưu nguyên trạng nguồn, không sửa, có SHA-256 trong `capture/manifest.yaml`. Lớp sự kiện ở `data/events.yaml` chỉ ghi điều đã xảy ra. Lớp diễn giải ở `labels/` chứa mọi phán đoán, mỗi bộ nhãn có tác giả, thời điểm và lý do.

Không phán đoán nào được nằm trong lớp sự kiện. Trường `value` ghi điều kiểm được, trường `claim` ghi điều tác nhân khẳng định.

## 2. Tầng nguồn

P là bản ghi gốc của chính tác nhân, đã chụp nguyên trạng. Ví dụ bài blog của chính người viết, trang chính thức, lịch sử git.

S là nguồn thứ cấp có trích lời hoặc thuật lại tác nhân, khi bản gốc không chụp được. Quan sát vắng mặt cũng tối đa là S, trừ khi vắng mặt kiểm được trên một bảng gốc.

H là tác nhân có danh tính nhưng nội dung chính họ nói là nghe kể.

X là nguồn ẩn danh, chuyển lời qua từ hai lớp người trở lên, hoặc chuyển lời không nêu nguồn.

## 3. Loại sự kiện

`say` là lời nói, được engine trộn giữa khả năng trung thực và khả năng phẳng theo độ thẳng thắn. `act` là hành động có chi phí, được tính với độ thẳng thắn bằng 1.

## 4. Cổng fail-loud

G1. Mỗi sự kiện có id duy nhất, tác nhân có trong `actors.yaml`, loại là say hoặc act, tầng là P, S, H hoặc X, có url và lý do xếp tầng.

G2. Sự kiện tầng P phải có ít nhất một bản chụp dạng raw.

G3. Mọi bản chụp được tham chiếu phải tồn tại và khớp SHA-256 trong manifest. Lệch là drift, dừng.

G4. Mỗi bộ nhãn có prior tổng bằng 1 sai số 0,01, độ thẳng thắn cho mọi tác nhân trong khoảng 0,02 đến 0,98, T cho mọi sự kiện gồm đúng năm số trong khoảng 0,01 đến 0,99, lý do mỗi sự kiện tối thiểu 15 ký tự.

G5. File dự báo đóng băng phải ghi hash của gói dữ liệu đầu vào, và hash ấy phải khớp gói hiện tại khi chấm điểm.

Mỗi cổng có một bài kiểm "răng" trong `tools/test_gates.py`, cố ý làm hỏng một bản sao dữ liệu và yêu cầu cổng phải cắn.
