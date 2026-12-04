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

## Cập nhật 2 · 2026-12-04 23:50 +07

### Sự kiện mới

| Id | Tác nhân | Loại | Nội dung | Cụm, ghi chú |
|---|---|---|---|---|
| F14 | FT (2 nguồn biết chuyện) | say | Phát hiện không làm tổn hại RSA-2048. Nghiên cứu lưới của Anthropic là chuyện riêng, bị lẫn với tiết lộ nghiêm trọng hơn | Nguồn ẩn danh có tiếp cận. Chống K0 dạng "giảm tài nguyên Shor" |
| F15 | NCSC (Whitehouse, đương chức) | say | Phát hiện là thật, liên quan "thuật toán khác đang dùng", không đe dọa tức thời | Độc lập với NSA (khác quốc gia). Ủng hộ K1, K2 |
| F16 | NSA (theo NYT) | act | Đề nghị OpenAI và Anthropic tạm dừng nghiên cứu có thể làm yếu mật mã | Hành động tốn kém. Hướng nghiên cứu còn đào sâu được. Kéo Q1 xuống |
| F17 | Rob Joyce (cựu NSA) | say | Không có phá RSA, ECC "vẫn vững", AI kéo Q-day lại gần, "không phải khẩn cấp chiến thuật" | Cựu quan chức, có thể không được brief. Động cơ trấn an. Nghiêng K0 |
| F18 | Prince | act | Xóa câu "có những thứ tệ hơn thế"; nói đây là sự kiện mới, tách khỏi công bố của Anthropic | Rút lại tín hiệu mạnh, giảm c của F5 |
| F19 | Google | act | Đẩy mốc PQC về 2029 | Nhẹ hơn F9 |
| F20 | CSA Singapore | say | Khuyến cáo đẩy nhanh di trú, nhắc bài lưới | Cùng cụm khuyến cáo chính phủ |

### Phân bố mới

Q1 = 25% (trước 30%). F16 cho thấy phía chính phủ muốn ghìm thông tin.

| K0 | K1 | K2 | K3 |
|---|---|---|---|
| 24% | 36% | 31% | 9% |

Lý do: F14 và F15 cùng tách RSA ra khỏi "thuật toán khác đang dùng". Nếu phát hiện là giảm tài nguyên lượng tử cho Shor thì RSA-2048 dính tương tự, nên K0 giảm. F15, F3 và F17 cùng nói không khẩn cấp, giữ K3 dưới 10%. F16 hợp với kịch bản kết quả hiện chưa thực dụng nhưng hướng đi còn đào tiếp được (K1, K2).
