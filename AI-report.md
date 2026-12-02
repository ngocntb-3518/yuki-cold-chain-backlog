# AI-report — Cách dùng AI khi làm LAB-5 (break task, GitHub Project, báo cáo tiến độ)

Mã học viên: B123518 · Đề: Product B (chuỗi kho lạnh thực phẩm) · Công cụ chính: Claude Code (Claude Sonnet 5.5)

Báo cáo gồm ba phần theo đề: (1) skill và prompt cho từng việc, (2) cách review và vấn đề phát hiện, (3) điểm đặc biệt và tự đánh giá.

## 1. Skill đã dùng và prompt cho từng việc

### 1.1 Skill chấm SWP

Đề dùng "skill chấm SWP" nhưng người làm không có skill chuẩn của khóa học: tôi tìm trong bộ skill của kit và trên Drive đều không thấy. Người làm chọn phương án để AI **tự viết skill** (có nói rõ rủi ro là không giống skill chuẩn). Kết quả là `skills/swp-scoring`:

- Thang Scope (độ rộng, 1–5) và Complexity (độ khó, 1–5), tích S×C quy ra SWP Fibonacci; **1 SWP = 6 giờ**; trần 8 SWP cho issue và 5 SWP cho sub-issue; issue có sub-issue lấy tổng các sub.
- Script `swp_score.py` tính điểm, kiểm trần, kiểm thiếu lý do chấm, kiểm `depends_on` trỏ sai mã và **kiểm vòng phụ thuộc** và **kiểm tổng SWP của issue cha** (cả hai thêm sau review, xem 2.3), rồi xuất báo cáo HTML (`swp-report/swp-report.html`). Có 12 unit test, đều đạt.
- Skill không đọc spec. AI chấm S và C kèm một câu lý do dẫn tới điều cụ thể trong spec, script mới tính ra SWP và giờ.

### 1.2 Prompt cho từng việc

| Việc | Ai làm | Cách giao việc (prompt) |
|---|---|---|
| Break task thành epic → issue → sub-issue | 3 agent chạy song song, mỗi agent một nhóm epic ([E01 (#1)][i1]–[E03 (#49)][i49], [E04 (#73)][i73]+[E05 (#88)][i88]+[E06 (#104)][i104]+[E09 (#193)][i193], [E07 (#132)][i132]+[E08 (#160)][i160]+[E10 (#207)][i207]) | Một file brief chung: đọc `SKILL.md` trước, quy tắc độ hạt (issue ≤ 8 SWP, sub ≤ 5, tách theo lớp), mỗi issue có tóm tắt, 2–5 tiêu chí chấp nhận kiểm được, spec dẫn tới, vai trò giả định; test là một phần của issue; **không bịa ngoài spec**; ba nhãn ràng buộc đặc thù; riêng [E08 (#160)][i160] phải tách từng nhóm giới hạn giờ lái thành issue riêng; chỗ hở của spec ghi vào `spec_gaps` với cách xử lý; kiểm cú pháp JSON bằng lệnh. Mỗi agent chỉ ghi file của epic mình |
| Chấm SWP | Agent break task + script | S chấm trước, C chấm sau, không bù qua lại; mỗi điểm một câu lý do |
| Quy ra giờ | Quy ước chung | Không ước trực tiếp giờ cho từng issue; giờ = SWP × 6, một quy tắc cho cả backlog |
| Lập kế hoạch sprint | Script `plan_sprints.py` | Đội và công suất giả định (9 người, 60 giờ/người/sprint), xếp theo thứ tự phụ thuộc; trạng thái Sprint 1 là kịch bản **giả lập** có ghi rõ |
| Viết `PREMISE.md`, `task-breakdown.md` | 1 agent | Bảng quyết định đánh số cho từng chỗ hở: mục nào vào phần "Sửa", "Giả định" hay "Hướng đã chốt"; số liệu lấy từ JSON, không gõ tay; nhãn `S-`, `A-`, `H-` phải khớp giữa hai file |
| Viết `estimate.md`, `progress-report.md` | 1 agent | Bảng quyết định rà soát cho các issue skill chọn; số tính bằng script từ `scored.json`; nói rõ phần giả lập ở ngay đầu báo cáo |
| Review | 1 agent `reviewer`, độc lập | Chấm như người chấm bài: đối chiếu số liệu, cấu trúc đề, lấy mẫu issue, kiểm an toàn khi công khai, đọc công cụ đồng bộ; **không được sửa file** |

### 1.3 Cách dùng "Agent ghi SWP lên Project"

Phần này do công cụ `tools/github-sync` (dùng `gh` và GraphQL của GitHub) thực hiện sau khi người làm đồng ý tạo công khai:

1. Chạy thử không ghi gì (`--dry-run` là mặc định) để xem số mục và nội dung issue.
2. Tạo repo public, nhãn, rồi **248 issue** theo thứ tự cố định (sau đợt rà soát lần 2 thêm 1 issue, thành 249: 10 epic, 126 issue, 113 sub-issue). Repo mới nên issue thứ n có số n, nhờ vậy số issue được tính trước và thân issue được viết đúng `#số` ngay lần tạo đầu, không cần sửa lại. Mỗi sub-issue được gắn vào issue cha bằng API sub-issue.
3. Tạo Project public với các trường: Status (5 trạng thái), Loại (Epic/Issue/Sub-issue), Epic, **SWP (đã rà soát mẫu)**, **Giờ ước lượng**, Người phụ trách (giả định), Ràng buộc đặc thù và Iteration (12 Sprint).
4. Đưa issue vào Project và ghi giá trị cho từng trường theo lô 20 thao tác một lần.
5. **Kiểm chứng:** so từng mục trên Project với `scored.json` và `sprint-plan.json` (loại, SWP, giờ, Iteration, trạng thái). Kết quả sau lần tạo đầu: 248/248 mục, 0 lệch; sau đợt rà soát lần 2 và đồng bộ lại: 249/249 mục, 0 lệch.
6. **Đồng bộ thay đổi sau này:** `tools/github-sync/sync_changes.py` so dữ liệu hiện tại với bản đã commit, chỉ tạo mục mới, sửa nội dung, đổi issue cha và ghi lại giá trị Project cho mục đổi (chạy thử không ghi gì trước khi áp dụng).

## 2. Review output của AI

### 2.1 Các lớp review

| Lớp | Ai làm | Cách làm |
|---|---|---|
| Tự kiểm khi viết | Từng agent | Kiểm cú pháp JSON; chạy script chấm và đọc cảnh báo; ghi riêng chỗ không chắc vào báo cáo cuối |
| Điều phối kiểm tra | AI điều phối | Chạy script chấm và lập kế hoạch sau mỗi thay đổi dữ liệu; chạy thử công cụ đồng bộ ở chế độ không ghi; kiểm tra các con số bất thường |
| Review độc lập | Agent `reviewer` | 18 phát hiện (2 nặng, 7 vừa, 9 nhẹ), 38 khẳng định được kiểm lại, tính lại số liệu bằng script |
| Rà soát điểm SWP lần 2 | AI điều phối (cùng AI đã chấm) | Người làm giao "bạn cứ làm đi": AI đọc lại 8 issue đại diện, chấm lại theo ý kiến của mình rồi đồng bộ lên GitHub. Đây **không phải** review độc lập |
| Kiểm chứng sau khi tạo | Script | So từng mục trên GitHub Project với dữ liệu gốc |

### 2.2 Con người tham gia ở bước nào

- **Có:** người làm quyết định cách xử lý skill SWP (để AI tự viết), cung cấp mã học viên, và **đồng ý tạo repo, Project công khai trước khi tôi tạo** (tôi trình bày tên repo, phạm vi, ~248 issue, thời gian chờ).
- **Chưa có:** người làm chưa đọc lại từng issue và chưa duyệt từng điểm SWP. Dòng "Bạn chốt" trong `estimate.md` là kết quả rà soát của **chính AI đã chấm**, đã ghi rõ ở đó. Người nghiệp vụ và Khách hàng chưa tham gia, nên 36 giả định và 10 chỗ để mở trong `PREMISE.md` chưa có ai xác nhận.

### 2.3 Vấn đề phát hiện trong output của AI và cách xử lý

| # | Vấn đề | Phát hiện bằng cách nào | Xử lý |
|---|---|---|---|
| 1 | Skill chuẩn không có sẵn | Tìm trong kit và Drive | Người làm chọn để AI tự viết skill; ghi rõ "tự viết" ở mọi nơi nhắc tới |
| 2 | **Các issue E2E của [E10 (#207)][i207] không nối với issue giao diện mà chúng kiểm thử**, nên bộ lập kế hoạch xếp chúng vào Sprint 1 | Chính agent break task tự khai trong báo cáo cuối | Điều phối thêm 145 liên kết phụ thuộc theo epic được kiểm thử |
| 3 | Kế hoạch ban đầu ra 20 sprint, với Sprint 2–3 gần như trống: quy tắc "phụ thuộc phải sang sprint sau" quá chặt, và phụ thuộc trỏ ngược ([E01 (#1)][i1] phụ thuộc [E03 (#49)][i49]) bị bỏ qua vì xử lý theo thứ tự epic | Số sprint và độ trống bất thường khi chạy thử | Xếp theo thứ tự phụ thuộc, cho phép dev bắt đầu cùng sprint, QA sang sprint sau |
| 4 | **Phụ thuộc bị thiếu làm lịch không khả thi:** [E05-02 (#90)][i90], [E05-06 (#100)][i100], [E04-03 (#80)][i80] (Sprint 1, "Done" giả lập) dùng bảng do [E02-07a (#32)][i32] tạo ở Sprint 2; [E05-03 (#93)][i93] thiếu duyệt [E03 (#49)][i49]; [E09-04 (#201)][i201] thiếu [E09-02a (#196)][i196]; [E06-04 (#110)][i110] khai nhầm [E02-03 (#23)][i23]; [E08-12 (#179)][i179] (công bố tuyến) chưa phụ thuộc vào các hàm kiểm giờ lái | Review độc lập (lỗi nặng); sau đó reviewer còn nêu [E08-12 (#179)][i179] | Sửa 8 chỗ phụ thuộc; **thêm kiểm vòng phụ thuộc vào skill** kèm test; sinh lại kế hoạch (12 sprint) và cập nhật báo cáo tiến độ |
| 5 | Các file `.pyc` nhúng đường dẫn máy cá nhân và repo chưa có `.gitignore` | Review độc lập (lỗi nặng) | Xóa cache, thêm `.gitignore`, chạy Python với cờ không sinh cache |
| 6 | **Công cụ đồng bộ tạo trùng issue khi chạy lại sau lỗi** và có thể vượt giới hạn tốc độ của GitHub (khoảng 500 yêu cầu tạo nội dung mỗi giờ) | Review độc lập đọc mã | Thiết kế lại: tính trước số issue, đọc lại issue đã có trước khi tạo, theo dõi liên kết từng mục, giãn cách yêu cầu, không tự lặp lại yêu cầu ghi khi gặp lỗi máy chủ |
| 7 | "Bạn chốt" ở `estimate.md` không phải rà soát độc lập: 13/14 dòng giữ nguyên, do cùng AI chấm; phân bố điểm dồn về giữa (nhiều mục lá cùng S2×C3, rất ít C=5) | Review độc lập | Thực sự hạ một điểm ([E01-04a (#11)][i11]); thêm mục "Giới hạn của lần rà soát" nói thẳng điều này và cần hiệu chỉnh bằng số liệu thật sau vài sprint |
| 8 | So sánh với estimate LAB-1 chỉ nêu chênh âm vì "chưa phủ" | Review độc lập tính lại trên cùng phạm vi feature | Thêm bảng so cùng phạm vi, nêu rõ chỗ LAB-5 cao hơn (ví dụ tồn kho: LAB-1 khoảng 6 người-ngày cho màn đổi trạng thái lô, LAB-5 204 giờ) và lý do |
| 9 | Báo cáo tiến độ mâu thuẫn: [E02-13 (#48)][i48] "Done" nhưng rủi ro vẫn coi ngưỡng 9 phút chưa xác nhận; lịch không nêu giả định ngày nghỉ lễ | Review độc lập | Ghi rõ với issue BA làm rõ thì "Done" nghĩa là câu hỏi đã gửi và giả định tạm đã ghi; thêm rủi ro về ngày nghỉ (cuối năm, Tết, Golden Week) |
| 10 | Chú thích đếm sai trong `task-breakdown.md` (54/20 thay vì 36/18 xử lý); hai sub-issue có ràng buộc riêng bị thiếu ở mục 3; hai issue tách sub dù chưa đạt ngưỡng | Review độc lập | Đếm lại từ chính bảng, bổ sung hai hàng, ghi ngoại lệ có lý do |
| 11 | **Sáu mục Project "tồn tại" nhưng không hiển thị** (#20, #34, #35, #36, #85, #86): GitHub báo đã thêm nhưng danh sách Project vẫn thiếu | Bước kiểm chứng so từng mục sau khi đồng bộ (242/248) | Xóa rồi thêm lại sáu mục, ghi lại giá trị trường; kiểm chứng lại: 248/248, 0 lệch |
| 12 | Hai agent viết tài liệu bị dừng giữa chừng vì chạm giới hạn dùng 5 giờ, chưa ghi file nào | Thông báo lỗi của hệ thống | Cho chạy lại từ đầu khi hạn mức reset; kiểm tra lại file đầu ra |
| 13 | **Rà soát lần 2 làm hai issue cha vượt trần 8 SWP** (E03-05 lên 11, E04-04 lên 10) mà skill không báo, vì chỉ kiểm trần của từng sub-issue | Điều phối chạy lại tổng theo issue cha | Thêm kiểm "tổng sub-issue vượt trần issue" vào skill kèm 2 test; tách phần test ma trận RLS (E03-05c) thành issue độc lập E03-10 |
| 14 | **Nhận xét sai của chính AI:** định nâng E04-04a lên 5 SWP nhưng tính trùng phần ô ảnh đã nằm ở E04-04c | Đọc lại sub-issue anh em khi tách E03-05c | Rút lại, E04-04a giữ 3 SWP, đồng bộ lại GitHub |
| 15 | **Nhận xét sai khác:** cho rằng E02-12a gộp hai việc, nhưng thực tế đã tách thành a và b | Đọc lại dữ liệu | Rút lại, giữ nguyên E02-12a; chỉ hạ E08-03b (5 xuống 2 SWP) |
| 16 | Lần đầu sau rà soát, GitHub không khớp dữ liệu cục bộ (issue #249 còn tên E03-05c là sub-issue, E04-04a ở 5 SWP) | So dữ liệu với bản đã commit | Mở rộng `sync_changes.py` cho đổi tên, đổi loại, đổi issue cha; áp dụng và kiểm chứng lại 249/249, 0 lệch |

## 3. Điểm đặc biệt và tự đánh giá

**Điểm đặc biệt trong cách dùng AI ở bài này**

- Tách người viết và người review: reviewer không viết gì, nên bắt được các lỗi mà bên viết không thấy (đặc biệt phụ thuộc thiếu và lỗi công cụ đồng bộ).
- Mọi con số trong tài liệu lấy từ dữ liệu bằng script, không gõ tay; reviewer tính lại và các số khớp.
- Công cụ tạo trên GitHub chạy thử không ghi gì trước, có bước xin phép người làm trước khi tạo công khai, và có bước kiểm chứng từng mục sau khi tạo.
- Chỗ giả lập (đội, tốc độ, trạng thái Sprint 1, Iteration, người phụ trách) được ghi rõ ở README, mô tả Project, báo cáo tiến độ.

**Chỗ tin là hiệu quả**

- Backlog bám spec LAB-4: reviewer mở lại hơn 390 trích dẫn mục spec và đều có thật. [E08 (#160)][i160] có đủ từng giới hạn giờ lái xe tải (13h/15h có điều kiện, lái liên tục 4h kèm luật gián đoạn và 4h30, nghỉ 11h/9h, trung bình 2 ngày, tháng/năm với ngoại lệ 310h/3.400h, làm thêm 960h, trung bình 2 tuần 44h, khóa công bố, version quy tắc) thành issue riêng với giá trị đúng bộ thiết kế.
- 84 chỗ hở của spec được ghi nhận khi break, có cách xử lý rõ (sửa, giả định, hướng đã chốt, issue làm rõ hoặc để mở) thay vì AI tự đoán rồi viết thẳng vào issue.
- Phát hiện lỗi ở nhiều lớp (đồng bộ, kế hoạch, dữ liệu) trước khi công khai.

**Chỗ chưa tốt và vì sao**

- **Thang điểm SWP chưa hiệu chỉnh.** Thang và hệ số 6 giờ/SWP do AI đặt, chưa đối chiếu với tốc độ thật của đội. Điểm dồn về giữa và việc rà soát do cùng AI làm khiến độ tin cậy của ước lượng thấp hơn vẻ ngoài của các con số.
- **Skill tự viết, không phải skill chuẩn của khóa học.** Nếu người chấm dùng thang khác, điểm sẽ không so trực tiếp được.
- **Backlog chỉ phủ 8/55 màn.** Các nhóm chức năng giao hàng (POD), báo cáo, tích hợp ngoài và chuyển dữ liệu chưa break, nên tổng nỗ lực thực tế lớn hơn nhiều con số 3.090 giờ. Nguyên nhân: bộ thiết kế LAB-4 chỉ chi tiết cho 8 màn.
- **Tiến độ Sprint 1 là kịch bản giả lập.** Các issue "Done" trên Project không phải việc đã làm thật; đã ghi rõ nhưng người xem lướt qua có thể hiểu nhầm.
- **36 giả định và 10 chỗ để mở chưa có người nghiệp vụ xác nhận.** Chúng có thể làm thay đổi issue và ước lượng khi Khách hàng trả lời.
- **Lỗi vẫn lọt qua nhiều lớp:** mỗi vòng review còn ra thêm lỗi (đặc biệt phụ thuộc thiếu mãi tới review mới bắt được), nên không thể coi backlog là hết lỗi sau một lần review.
- **Công cụ GitHub gặp sự cố thực tế** (sáu mục Project bị "mồ côi", lỗi thêm trùng, tốc độ). Đã xử lý và kiểm chứng, nhưng nếu làm lại tôi sẽ kiểm chứng sau từng lô thay vì cuối cùng.
- **Chi phí:** khoảng 2,2 triệu token cho các agent và gần một ngày làm việc (một phần do giới hạn tốc độ của GitHub và giới hạn dùng của công cụ AI).

<!-- issue-links -->

[i1]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/1
[i11]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/11
[i23]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/23
[i32]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/32
[i48]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/48
[i49]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/49
[i73]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/73
[i80]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/80
[i88]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/88
[i90]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/90
[i93]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/93
[i100]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/100
[i104]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/104
[i110]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/110
[i132]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/132
[i160]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/160
[i179]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/179
[i193]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/193
[i196]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/196
[i201]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/201
[i207]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/207
