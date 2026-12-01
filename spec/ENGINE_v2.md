# Engine v2, lõi phán đoán

Trạng thái. ĐỀ XUẤT, chờ anh Lâm nghiệm thu. Bản hiện hành là v2.2 (mục 6), đạt nghiệm thu giả lập; kết quả ở sim_v2/REPORT.md. Dự báo đóng băng v1 giữ nguyên, không bị thay thế. Engine v2 chỉ được dùng để đóng băng chính thức sau khi được duyệt.

Ngày chốt. 2026-12-01. File này được commit TRƯỚC khi chạy bộ kiểm giả lập và trước khi chạy v2 trên vụ mật mã. Tham số ở mục 3 không được chỉnh sau khi thấy kết quả.

## 1. Bốn lỗi của v1

D1. Lấy trung bình posterior, không biên hóa. v1 rút 4000 mẫu độ thẳng thắn c và hệ số độc lập λ, tính posterior cho từng mẫu rồi lấy trung bình với trọng số bằng nhau. Mẫu "nguồn nói thật" và mẫu "nguồn nói dối" được tính ngang nhau, bất kể mẫu nào giải thích dữ liệu tốt hơn. Hệ quả là engine không bao giờ học được độ thẳng thắn từ bằng chứng. Khi nhiều nguồn độc lập cùng chỉ một hướng, v1 vẫn giữ nguyên mức nghi ngờ ban đầu.

D2. λ toàn cục. Một hệ số λ trung bình 0,35 áp cho mọi dòng. Nó trừng phạt như nhau dòng lặp lại cùng nguồn và dòng độc lập, kể cả phép tính tái lập được.

D3. Prior điểm quá tự tin. Prior do hai lượt cùng một mô hình đặt theo tần suất nền, không có cơ chế chống quá tự tin.

D4. Không kiểm độ nhạy. Thứ hạng đảo khi prior W2 chỉ đổi từ 10% lên khoảng 16%, nhưng v1 không báo.

## 2. Cách sửa

F1. Biên hóa đúng. Mỗi mẫu s gồm độ thẳng thắn c_a cho từng tác nhân và λ_g. Posterior là
p(w | E) ∝ Σ_s π(w) · Π_e L_e(w; q_e, c_a(e))^(λ_g · d_e).
Mẫu nào giải thích dữ liệu tốt hơn được trọng số lớn hơn. Engine báo posterior của c_a cho từng tác nhân, tức độ thẳng thắn mà nó học được.

F2. Cụm nguồn thay λ toàn cục. Mỗi sự kiện thuộc một cụm: trường `cluster` nếu có, nếu không thì theo tác nhân, riêng tác nhân `world` mỗi sự kiện là một cụm. Trong cụm có n sự kiện, mỗi sự kiện có trọng số d_e = 1 / (1 + ρ (n − 1)). Giữa các cụm, chỉ còn một λ_g nhẹ để phòng phụ thuộc chưa biết.

F3. Prior chống quá tự tin, dạng ε-contamination: π' = (1 − ε) π_L + ε / 5.

F4. Cổng G6 độ nhạy, không chặn mà báo cờ. Với 200 prior rút từ Dirichlet quanh π' (độ tập trung 5), đếm tỷ lệ lần thế giới đứng đầu đổi so với bản chính. Nếu trên 30% thì gắn cờ "mong manh".

F5. Cổng G5 đếm trùng, báo cờ. Cảnh báo khi một cụm có từ 3 sự kiện trở lên trong cùng một vòng.

Phần không đổi gồm hàm likelihood L_e(w) = (1 − q) + q [c T(w) + (1 − c) mean(T)], tầng q, act dùng c = 1, gộp tuyến tính các bộ nhãn mù, và cách đọc nghĩa đen để đối chứng.

## 3. Tham số chốt trước

| Tham số | Giá trị | Lý do |
|---|---|---|
| ε (chống quá tự tin của prior) | 0,25 | Một phần tư khối lượng chia đều, đủ để bằng chứng mạnh lật được prior cỡ 10% |
| k (độ tập trung Beta của c) | 6 | Rộng hơn v1 (10) để dữ liệu có chỗ dạy lại |
| λ_g | Beta trung bình 0,7, k = 10 | Chỉ còn để phòng phụ thuộc chưa khai báo |
| ρ (tương quan trong cụm) | 0,5 | Hai dòng cùng nguồn đáng khoảng 1,33 dòng độc lập |
| Số mẫu | 4000, seed 20261201 | |

## 4. Cách kiểm

Bộ ca giả lập, sinh từ một quá trình có thế giới thật đã biết, gồm sáu chế độ.

- R1 Thật thà. Nguồn nói thật, nhưng người gán nhãn đánh giá thấp độ thẳng thắn của họ. Đây là đúng tình huống của vụ mật mã.
- R2 Dối trá. Nhiều nguồn có động cơ nói lệch, người gán nhãn đánh giá gần đúng.
- R3 Hỗn hợp. Độ thẳng thắn ngẫu nhiên, ước lượng có nhiễu.
- R4 Đếm trùng. Một phần sự kiện bị lặp lại trong cùng cụm.
- R5 Dối có hướng, ngoài mô hình. Nguồn dối không nói bừa mà luôn kéo về một thế giới cố định, vi phạm giả định của likelihood.
- R6 Prior lệch. Thế giới thật rút đều, prior người gán nhãn nghiêng mạnh theo tần suất nền.

Chỉ số là Brier trung bình, so v1 theo động cơ, v2, nghĩa đen và prior. Tiêu chí nghiệm thu đề xuất gồm ba điều. v2 không tệ hơn v1 ở chế độ nào quá 0,02. v2 tốt hơn v1 ở R1 và R6. v2 tốt hơn nghĩa đen ở R2, R4 và R5. Mọi kết quả được báo, kể cả chế độ v2 thua.

Vụ mật mã chạy lại một lần bằng v2 trên bốn gói đóng băng. Kết quả được ghi là hồi cứu đã biết đáp án và không tính là bằng chứng nghiệm thu.

## 5. Kết quả v2.0 và bản sửa v2.1

v2.0 TRƯỢT nghiệm thu. Trên 300 ca mỗi chế độ (seed 777), v2.0 tệ hơn v1 ở cả sáu chế độ, Brier cao hơn 0,005 đến 0,055. Báo cáo gốc giữ ở `sim_v2/report_v2.0_FAILED.json`.

Chẩn đoán trên tập dò riêng (seed 1001, 200 ca mỗi chế độ, không dùng để nghiệm thu).
- F1 (biên hóa đúng) có ích khi λ gần 1. Khi λ thấp, F1 còn tệ hơn v1.
- F2 như đã viết là sai. Gộp cụm theo tác nhân giảm trọng số cả các bằng chứng độc lập của cùng một tác nhân. Cộng với λ_g 0,7, trọng số hiệu dụng còn khoảng 0,25, thấp hơn cả v1.
- ε nhỏ (0,1) giúp R6 mà gần như không hại chế độ khác.

v2.1, chốt TRƯỚC khi chạy tập kiểm mới.
- F1 giữ nguyên.
- F2 sửa lại. Mặc định mỗi sự kiện là một cụm riêng, d = 1. Chỉ những nhóm trùng nguồn được khai báo rõ trong `data/clusters_v2.yaml` mới bị gộp, với ρ = 0,8. Khai báo chỉ dựa trên cờ đếm trùng mà người gán nhãn mù đã ghi trước khi biết đáp án, kèm trích dẫn cờ.
- λ_g có trung bình 0,85, k = 20. Tập dò ưu ái 0,97, nhưng bộ giả lập sinh sự kiện độc lập, nên chọn thấp hơn để phòng phụ thuộc chưa khai báo trong thế giới thật.
- ε = 0,1. k_candor = 6.

Tập kiểm của v2.1 dùng seed 4242, 300 ca mỗi chế độ. Tiêu chí nghiệm thu giữ như mục 4.

Giới hạn cần nói rõ. Bộ giả lập sinh dữ liệu từ chính dạng likelihood mà engine dùng, chỉ trừ R5. Vì vậy kết quả giả lập là điều kiện cần, chưa phải điều kiện đủ. Bằng chứng thật chỉ đến từ nhiều ca thật được đăng ký trước.

## 6. v2.2: prior động

Lỗi cần sửa. Prior của v1, v2.0 và v2.1 là lát cắt tĩnh. Người gán nhãn ước lượng tần suất nền từ hàng chục năm toán học do con người làm, rồi dùng nó cho một cửa sổ phân xử nằm trong thời kỳ AI giải toán với nhịp khác hẳn. Đây là lỗi đo thời gian bằng đồng hồ cũ.

Nguyên lý. Thông tin tần suất nền có tuổi thọ. Khi tốc độ đột phá tăng nhanh, tần suất nền cũ mất giá trị nhanh tương ứng. Prior phải được tính lại tại đúng thời điểm đóng băng, từ hồ sơ đột phá gần đây.

### 6.1 Đầu vào

- `data/breakthroughs.yaml`: sổ đột phá do AI tạo ra, mỗi mục có ngày, lĩnh vực, trọng số (1 hoặc 0,5), trạng thái.
- Tham số của ca, ghi trong file này: lĩnh vực liên quan của vụ mật mã là {crypto, complexity}; hệ số khớp tiêu chí κ = 0,5, tức một nửa số đột phá trong lĩnh vực sẽ thỏa tiêu chí W1 trở lên của ca; cuối cửa sổ phân xử 2027-01-31.

### 6.2 Cổng G7, chống rò tương lai

Chỉ dùng mục có thời điểm công bố nhỏ hơn hoặc bằng thời điểm đóng băng, so đến từng giây; mục chỉ có ngày được coi là công bố lúc 23:59:59 UTC ngày đó. (Sửa ngày 01/12 trước khi chạy giả lập và hồi cứu: câu chữ ban đầu so theo ngày đã để lọt B07, đăng 22:47 UTC, vào bản đóng băng lúc 15:44 UTC cùng ngày. Lỗi bị phát hiện khi chạy thử hàm, chưa có kết quả nào dùng nó.) Mục có `status: retracted` có trọng số 0. Engine báo danh sách mục đã dùng, để kiểm được rằng không mục nào sau thời điểm đóng băng lọt vào.

### 6.3 Tính toán

1. Cửa sổ quan sát là 180 ngày trước thời điểm đóng băng, chia hai nửa 90 ngày. Gọi n1, n2 là tổng trọng số ở nửa cũ và nửa mới, tính trên mọi lĩnh vực.
2. Tốc độ tăng g = ln((n2 + a) / (n1 + a)) / 90 ngày, với a = 0,5. Nếu g âm thì lấy g = 0.
3. Thời gian bán hủy của thông tin tần suất nền là T½ = ln 2 / g. Tần suất nền của người gán nhãn được coi là có tuổi A = 120 tháng. Hệ số mất giá là ε_dyn = 1 − 2^(−A / T½), kẹp trong [0,1; 0,6]. Khi thế giới đứng yên, ε_dyn = 0,1, giống v2.1. Khi thế giới tăng tốc, ε_dyn tối đa 0,6, nên phán đoán của người gán nhãn luôn giữ ít nhất 40%.
4. Tốc độ hiện tại trong lĩnh vực là r = (n2_dom + a) / 90 · e^(g · 22,5), ngoại suy từ giữa nửa mới đến thời điểm đóng băng. Số đột phá kỳ vọng trong cửa sổ phân xử dài τ ngày là Λ = κ · r · ∫₀^τ e^(g′s) ds, với g′ = min(g / 2, ln 2 / 30). Tốc độ tăng trong tương lai được co một nửa và chặn trên, để không kéo đường cong lên trời.
5. Prior động: π_dyn(W0) = e^(−Λ), và π_dyn(Wk) = (1 − e^(−Λ)) / 4 với k = 1..4. Phần sau là phân bố không biết gì trên các thế giới có đột phá.
6. Prior dùng là π = (1 − ε_dyn) · π_L + ε_dyn · π_dyn. Mục này thay hoàn toàn ε cố định của v2.1. Mọi phần khác của v2.1 giữ nguyên.

### 6.4 Kiểm

Bộ giả lập thêm hai chế độ.
- R7, thế giới tăng tốc: tốc độ đột phá tăng theo thời gian, và phân bố hạng đột phá trôi khỏi tần suất nền cũ. Prior của người gán nhãn đứng yên ở tần suất cũ. Engine nhận hồ sơ đột phá gần đây có nhiễu Poisson.
- R7s, đối chứng tĩnh: cùng cấu trúc nhưng không tăng tốc. v2.2 không được tệ hơn v2.1 ở chế độ này.

Tiêu chí nghiệm thu của v2.2: không tệ hơn v2.1 quá 0,02 ở R1–R6 và R7s; tốt hơn v2.1 ở R7. Seed 5151, 300 ca mỗi chế độ. Tham số trên được chốt trước khi chạy, không chỉnh sau.

Rủi ro đã biết. Sổ đột phá còn thiếu, nên tốc độ bị đếm thiếu. Sổ chỉ gồm thành công đã công bố, nên có thiên lệch sống sót. Phân bố không biết gì trên W1–W4 cho W4 một khối lượng prior lớn hơn trực giác; bằng chứng như E20 sẽ phải kéo nó xuống.
