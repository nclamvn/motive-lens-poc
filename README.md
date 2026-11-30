# Bàn đọc động cơ. POC phương pháp

Phán đoán dưới biến ẩn, dựng trên nguồn sự thật có tổ chức. Ca thử nghiệm là đợt tin đồn AI phá mật mã, 15 đến 30/11/2026.

Thứ tự đúng của phương pháp là hợp đồng, rồi bản chụp, rồi sổ sự kiện, rồi nhãn diễn giải, rồi engine, rồi đóng băng, rồi chấm điểm.

spec/      hợp đồng, tiêu chuẩn, bộ thế giới, rubric
capture/   bản chụp nguyên trạng và manifest SHA-256
data/      tác nhân và sổ sự kiện, không chứa diễn giải
labels/    nhãn diễn giải, mỗi bộ một tác giả
tools/     engine.py (cổng, dự báo, đóng băng, chấm điểm), test_gates.py, run_all.sh
engine/    trang hiển thị, chỉ đọc dữ liệu
freeze/    dự báo đóng băng và nhật ký hash

Tái lập: ./tools/run_all.sh
Chấm điểm khi biết thế giới thật: python3 tools/engine.py score W1
