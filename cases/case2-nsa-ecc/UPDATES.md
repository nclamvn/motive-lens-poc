# Ca 2: nhật ký cập nhật sau đăng ký trước

Bản đóng băng gốc nằm ở PREREG.md (commit 054ea6d, 2026-12-03 17:51 +07). File này không sửa bản gốc. Mỗi lần cập nhật ghi sự kiện mới, nhãn cụm và phân bố mới. Khi chấm Brier, chấm cả bản gốc lẫn từng bản cập nhật.

Nhãn vẫn là nhãn không mù của Claude, chưa chạy engine.

## Cập nhật 1 · 2026-12-04 10:30 +07

### Sự kiện mới

| Id | Tác nhân | Loại | Nội dung | Cụm, ghi chú |
|---|---|---|---|---|
| F9 | Cloudflare | act | Kéo hạn hoàn tất PQC, kể cả xác thực (chứng chỉ, chữ ký), từ 2029 về 2027 | Hành động tốn kém của bên đã được brief. Có lợi ích thương mại, chiết khấu c. Nhắm đúng phần xác thực |
| F10 | Cloudflare CEO | say | Trả lời câu hỏi "hệ nào bị ảnh hưởng": coi mọi thứ dùng RSA hoặc ECC là bị ảnh hưởng | CÙNG CỤM F5. Ngữ cảnh đã rõ: nói về đợt tiết lộ, không phải lời khuyên lượng tử chung. Có RSA, nghiêng nhẹ về K0 |
| F11 | Rajat (QuillAudits) | act, vắng mặt | Đo 03/12 10:48 IST: 8/8 công ty dùng X25519MLKEM768, chứng chỉ 4 P-256 và 4 RSA-2048. Chưa ai đổi chứng chỉ khẩn | Kiểm lại được. Chống K3 nhẹ. Bị yếu đi bởi khả năng cấm công bố (đổi chứng chỉ lộ trên log CT) |
| F12 | Thị trường | act | BTC, ETH giảm về đáy hai năm ngày 03/12 | Hạng X. Phản xạ theo tin, không mang thông tin kỹ thuật |
| F13 | Kobeissi, Musk | say | Kobeissi: cảnh báo nghiêm túc nhưng chưa chứng minh hệ hiện tại bị phá. Musk: BTC tạm thời an toàn | Trung tính |

### Đính chính của Claude (03/12 18:17)

Ước lượng "mức B của ML-KEM 25–40%" trong trả lời hôm qua là sai. Bốn bài lưới công bố 30/11 là thuật toán lượng tử "thiên hà", chậm hơn tấn công cũ ở mọi tham số chuẩn. Sửa thành khoảng 3%. Hệ quả: trong trao đổi khóa lai X25519MLKEM768, ML-KEM vẫn đứng vững. Bảo mật kênh truyền giữ được kể cả khi X25519 yếu. Phần hở là xác thực.

### Phân bố mới

Q1: P(công bố nội dung trước 2027-01-31) = 30% (gốc 35%). F9 cho thấy bên trong cuộc nhắm mốc 2027, nên công bố kỹ thuật nhiều khả năng chờ sau di trú.

Q2:
| K0 | K1 | K2 | K3 |
|---|---|---|---|
| 33% | 31% | 27% | 9% |

Lý do:
1. F9 là hành động tốn kém duy nhất mới, nhắm đúng phần xác thực. Nó hợp với điểm yếu có ý nghĩa trong 1–2 năm (K1, K2) hơn là phá ngay (K3) hay chỉ là chuyện lượng tử xa (K0).
2. F10 gộp RSA vào. Thứ chung của RSA và ECC là Shor, nên K0 không giảm sâu.
3. F3 và F11 cùng giữ K3 dưới 10%.
4. Tín hiệu phân biệt then chốt còn mở: nếu tài liệu tiếp theo tách RSA ra khỏi danh sách, K1+K2 tăng mạnh. Nếu RSA-3072 và P-384 cũng bị yêu cầu thay sớm, K0 tăng.
