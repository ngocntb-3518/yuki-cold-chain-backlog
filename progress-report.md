# Báo cáo tiến độ Sprint 1 - LAB-5 (Product B)

> **Đây là báo cáo mẫu với dữ liệu giả lập.** Đội 9 người, tốc độ và trạng thái từng issue là kịch bản do người làm đặt ra để minh họa cách báo cáo; chưa có sprint nào chạy thật. Số liệu về phạm vi (mục lá, SWP, giờ) lấy từ `backlog/scored.json` và `backlog/sprint-plan.json`.

## Mục lục

1. [Thông tin chung](#1-thông-tin-chung)
2. [Trạng thái](#2-trạng-thái)
3. [Burndown](#3-burndown)
4. [Rủi ro trễ](#4-rủi-ro-trễ)

## 1. Thông tin chung

| Mục | Nội dung |
|---|---|
| Iteration trên Project | `Sprint 1` |
| Khoảng thời gian (giả lập) | 2026-12-07 (thứ Hai) đến 2026-12-18 (thứ Sáu), 10 ngày làm việc |
| Thời điểm báo cáo (giả lập) | Cuối ngày làm việc thứ 8 = 2026-12-16 (thứ Tư) |
| Phạm vi cam kết | 33 mục lá, 69 SWP, 414 giờ (77% công suất giả định 540 giờ = 9 người × 60 giờ) |
| Đội giả định | BE: Dev BE-1, Dev BE-2, Dev BE-3; FE: Dev FE-1; DB: Dev DB-1, Dev DB-2; QA: QA-1; DevOps: DevOps-1; BA: BA-1 |

## 2. Trạng thái

Tính trên 33 mục lá của Sprint 1 (nguồn: `sprint1.status`); SWP là SWP của mục lá.

| Trạng thái | Số issue | Tổng SWP | Ghi chú |
|---|---|---|---|
| Done | 19 | 44 | Hoàn tất theo kịch bản: [E01-01a (#3)][i3], [E01-01b (#4)][i4], [E01-02a (#6)][i6], [E01-04a (#11)][i11], [E01-04b (#12)][i12], [E01-06 (#16)][i16], [E02-01 (#21)][i21], [E03-01a (#51)][i51], [E03-01b (#52)][i52], [E04-01a (#75)][i75], [E04-01b (#76)][i76], [E05-01 (#89)][i89], [E06-02 (#108)][i108], [E06-03 (#109)][i109], [E06-05 (#113)][i113]. Trong đó 4 issue BA làm rõ ([E02-13 (#48)][i48], [E04-07 (#87)][i87], [E05-07 (#103)][i103], [E06-13 (#131)][i131]): với loại issue này `Done` nghĩa là câu hỏi đã gửi và giả định tạm đã ghi vào PREMISE.md, **câu trả lời của Khách hàng vẫn chờ**. |
| In Progress | 2 | 5 | [E07-02 (#134)][i134], [E07-03 (#135)][i135] (đang làm). |
| Blocked | 1 | 1 | [E07-20 (#159)][i159]: **chờ Khách hàng trả lời** (issue BA làm rõ giá trị mặc định của giám sát nhiệt); các issue dùng giá trị tạm trong lúc chờ (xem phần 4). |
| Todo | 11 | 19 | Chưa bắt đầu: 4 issue BA làm rõ ([E08-19 (#191)][i191], [E08-20 (#192)][i192], [E09-06 (#206)][i206], [E10-23 (#248)][i248]) và 7 mục khác ([E07-09 (#143)][i143], [E07-10 (#144)][i144], [E07-13 (#147)][i147], [E10-03 (#212)][i212], [E01-07a (#18)][i18], [E01-07b (#19)][i19], [E02-02 (#22)][i22]). |
| **Tổng** | **33** | **69** | 64% SWP hoàn tất = 264 giờ (64% cam kết) |

**Về "Done" của issue BA làm rõ.** [E02-13 (#48)][i48], [E04-07 (#87)][i87], [E05-07 (#103)][i103], [E06-13 (#131)][i131] ở trạng thái Done chỉ có nghĩa câu hỏi đã gửi và giả định tạm (ví dụ ngưỡng gián đoạn 9 phút ở [E02-05a (#28)][i28]) đã được ghi; Khách hàng chưa xác nhận. Vì vậy rủi ro (e) bên dưới vẫn còn dù [E02-13 (#48)][i48] đã Done.

## 3. Burndown

Giờ còn lại của phạm vi cam kết (414 giờ). Lý tưởng giảm đều 41,4 giờ mỗi ngày; thực tế lấy từ kịch bản (`sprint1.burndown`).

| Ngày | Ngày dương lịch | Lý tưởng (giờ còn lại) | Thực tế (giờ còn lại) | Lệch (thực tế − lý tưởng) |
|---|---|---|---|---|
| 0 | trước ngày 1 | 414,0 | 414 | 0,0 |
| 1 | 2026-12-07 | 372,6 | 396 | 23,4 |
| 2 | 2026-12-08 | 331,2 | 366 | 34,8 |
| 3 | 2026-12-09 | 289,8 | 330 | 40,2 |
| 4 | 2026-12-10 | 248,4 | 288 | 39,6 |
| 5 | 2026-12-11 | 207,0 | 252 | 45,0 |
| 6 | 2026-12-14 | 165,6 | 216 | 50,4 |
| 7 | 2026-12-15 | 124,2 | 174 | 49,8 |
| 8 | 2026-12-16 | 82,8 | 150 | 67,2 |

![Burndown Sprint 1 (giả lập)](progress/burndown-sprint-1.svg)

Hình do `tools/render_burndown.py` vẽ từ `backlog/sprint-plan.json`: đường đứt là lý tưởng (kéo tới hết ngày 10), đường liền là thực tế (tới ngày báo cáo 8), có chế độ tối theo `prefers-color-scheme`. Chạy lại: `python tools/render_burndown.py`.

**Vì sao thực tế chậm hơn lý tưởng (giả định của kịch bản, không phải đo thật).** Kịch bản đặt tốc độ mỗi ngày bằng một tỉ lệ so với tốc độ lý tưởng: ngày 1 đạt 50%, ngày 2 đạt 90%, ngày 3 đạt 100%, ngày 4 đạt 90%, ngày 5 đạt 80%, ngày 6 đạt 70%, ngày 7 đạt 100%, ngày 8 đạt 85%. Ngày 1 chỉ đạt 50% (giả định khởi động chậm) và ngày 6 đạt 70% (giả định một ngày bị mất một phần thời gian); cộng lại 6,65 ngày-lý-tưởng sau 8 ngày, nên cuối ngày 8 còn lệch 67,2 giờ so với lý tưởng (cam kết chưa kịp bù). Giờ còn lại giảm theo bậc vì chỉ ghi nhận khi một mục lá đóng, nên từng ngày không khớp chính xác tỉ lệ trên.

[E07-20 (#159)][i159] (chờ Khách hàng) đang `Blocked`; 11 mục lá còn `Todo` gồm 4 issue BA làm rõ chưa được trả lời. Đây cũng là giả định của kịch bản: Khách hàng chưa phản hồi tới ngày 2026-12-16.

## 4. Rủi ro trễ

Mọi rủi ro dưới đây lấy từ dữ liệu giả lập hiện có; ngày là ngày trong kế hoạch (`backlog/sprint-plan.json`), vai trò là vai trò giả định trong đội.

| Rủi ro | Issue | Ảnh hưởng tới mốc nào | Hành động | Ai làm, khi nào |
|---|---|---|---|---|
| **(a) Chờ Khách hàng trả lời các chỗ để mở.** 9 issue BA làm rõ (9 SWP, 54 giờ); trong kịch bản 4 đã Done ([E02-13 (#48)][i48], [E04-07 (#87)][i87], [E05-07 (#103)][i103], [E06-13 (#131)][i131]; nghĩa là câu hỏi đã gửi, giả định tạm đã ghi, Khách hàng chưa trả lời), 0 đang làm, 1 bị chặn ([E07-20 (#159)][i159]), 4 chưa bắt đầu. | [E02-13 (#48)][i48], [E04-07 (#87)][i87], [E05-07 (#103)][i103], [E06-13 (#131)][i131], [E07-20 (#159)][i159], [E08-19 (#191)][i191], [E08-20 (#192)][i192], [E09-06 (#206)][i206], [E10-23 (#248)][i248]; issue dùng giá trị tạm: [E02-05a (#28)][i28], [E07-09 (#143)][i143], [E07-10 (#144)][i144], [E07-07b (#141)][i141], [E07-18 (#155)][i155], [E08-03b (#165)][i165], [E08-10 (#177)][i177], [E08-07 (#170)][i170], [E08-16 (#185)][i185], [E08-08b (#175)][i175], [E08-09 (#176)][i176], [E10-13 (#234)][i234], [E10-17 (#240)][i240] (40 SWP); thêm 10 chỗ hở ở [E04 (#73)][i73], [E05 (#88)][i88], [E06 (#104)][i104], [E09 (#193)][i193] dùng giả định tạm ngay trong issue của epic (không nêu tên issue riêng) | Các issue dùng giá trị tạm nằm từ Sprint 1 (sớm nhất [E07-09 (#143)][i143], từ 2026-12-07) tới Sprint 12 (đến 2027-05-21); Khách hàng đổi giá trị sau khi issue đã làm thì phải làm lại và dịch mốc hệ thống test 2027-04-02 | Gửi danh sách câu hỏi một lần, kèm giá trị tạm đang dùng và hạn trả lời; phần lớn giá trị tạm là tham số hoặc bảng master ([E02-05a (#28)][i28], [E07-07b (#141)][i141], [E07-18 (#155)][i155], [E08-03b (#165)][i165]) nên đổi không phải sửa mã; riêng cách tính 14 ngày ở [E08-10 (#177)][i177] phải sửa mã. Nếu quá hạn, giữ giá trị tạm và ghi vào PREMISE.md | BA-1 gửi và theo dõi; Khách hàng trả lời trước 2026-12-18 (hết Sprint 1); nếu [E07-20 (#159)][i159] còn chặn, quyết định giữ hay đổi giá trị tạm ở buổi họp đầu Sprint 2 (2026-12-21) |
| **(b) Dữ liệu chấm công của Khách hàng chưa có cho E08.** Các issue tháng, năm, làm thêm, trung bình 2 tuần và đường nhập giờ thực tế: 18 SWP, 108 giờ. Kiểm bằng dữ liệu thử cho tới khi có phản hồi. | [E08-07 (#170)][i170], [E08-08 (#173)][i173], [E08-09 (#176)][i176], [E08-10 (#177)][i177], [E08-16 (#185)][i185], làm rõ ở [E08-20 (#192)][i192] | Sprint 8-9 (2027-03-15 đến 2027-04-09); [E10-22 (#247)][i247] đưa TC-DH-08 vào danh sách ngoại lệ cho tới khi chốt nguồn dữ liệu | Xin mẫu dữ liệu chấm công (ẩn danh) và định nghĩa giờ làm thêm/cờ thỏa thuận; nếu chưa có, giữ bảng `actual` và dữ liệu thử, không dựng nguồn nhập | BA-1 xin dữ liệu trong Sprint 1-2; Dev BE-2 chuẩn bị cách nhập ([E08-16 (#185)][i185]) trước 2027-03-29 (đầu Sprint 9) |
| **(c) Tiến độ toàn kế hoạch so với mốc LAB-1.** Kế hoạch có 12 sprint (2026-12-07 đến 2027-05-21). Chức năng (mọi epic trừ [E10 (#207)][i207]) xong ở Sprint 10, kết thúc 2027-04-23: **trễ 21 ngày so với mốc hệ thống test xong 2027-04-02**. E2E màn lõi xong Sprint 11 (2027-05-07); NFR và runbook xong Sprint 12 (2027-05-21). [E10 (#207)][i207] kết thúc Sprint 12 (2027-05-21): **sớm 11 ngày so với mốc vận hành 2027-06-01**. | Mốc LAB-1: hệ thống test xong 2027-04-02, UAT 2027-04-05 đến 2027-05-14, vận hành 2027-06-01. Việc chức năng nằm sau mốc 2027-04-02: 7 mục lá (114 giờ) ở Sprint 9, 10, gồm [E07-16b (#152)][i152], [E08-15 (#184)][i184], [E08-16 (#185)][i185], [E08-17a (#187)][i187], [E08-17b (#188)][i188], [E08-17c (#189)][i189], [E08-18 (#190)][i190] | Chức năng xong trễ 21 ngày mốc hệ thống test; UAT bắt đầu 2027-04-05 khi còn 15 ngày làm việc phát triển chức năng (tới 2027-04-23). E2E xong sớm 7 ngày so với hết UAT 2027-05-14; NFR xong trễ 7 ngày so với hết UAT. [E10 (#207)][i207] xong sớm hơn mốc vận hành 11 ngày nên phần việc chất lượng **không** trễ so với 2027-06-01, nhưng chạy chồng toàn bộ thời gian UAT | Chọn một: (1) thêm công suất BE từ Sprint 4 để kéo phần chức năng cuối về trước 2027-04-02; (2) dời mốc hệ thống test sang 2027-04-23 và báo Khách hàng sớm; (3) cho UAT chỉ gồm chức năng đã xong, phần còn lại (xem cột Issue) vào đợt UAT sau | BA-1 trình ba lựa chọn cho Khách hàng, quyết trước hết Sprint 3 (2027-01-15); Dev BE-1..3 thực hiện từ Sprint 4 (2027-01-18) |
| **(d) Công suất giả định của đội.** BE 3 người (180 giờ/sprint): kín từ 95% công suất ở 7/9 sprint có việc, đầu tiên Sprint 1; FE 1 người (60 giờ/sprint): kín từ 95% công suất ở 4/10 sprint có việc, đầu tiên Sprint 5; DB 2 người (120 giờ/sprint): kín từ 95% công suất ở 3/6 sprint có việc, đầu tiên Sprint 1; QA 1 người (60 giờ/sprint): kín từ 95% công suất ở 1/9 sprint có việc, đầu tiên Sprint 8; DevOps 1 người (60 giờ/sprint): không sprint nào đạt 95% công suất; BA 1 người (60 giờ/sprint): không sprint nào đạt 95% công suất. Vai trò kín sớm nhất: BE, DB ngay Sprint 1. QA chỉ có 1 người nhưng tổng 372 giờ rải tới Sprint 12, tối đa 60 giờ/sprint (100% công suất). Kế hoạch còn cho phép một cá nhân tới 66 giờ trong một sprint (vượt 60 giờ chuẩn). | Mọi issue của BE, DB ở các sprint kín (Sprint 1 đến 8); toàn bộ việc QA ([E10 (#207)][i207]) | Một người nghỉ hoặc ốm thì trễ ngay cả sprint (không còn dư công suất); QA-1 là người duy nhất cho E2E và NFR, việc QA nhiều từ Sprint 6 đến 12 | Giữ đệm: không nhận thêm việc ngoài kế hoạch ở các sprint kín; chuẩn bị người thay cho QA-1 và cho nhóm BE; theo dõi tốc độ thực tế để hiệu chỉnh hệ số 6 giờ/SWP | BA-1 rà công suất đầu mỗi sprint (sprint kế tiếp: Sprint 2, 2026-12-21); mọi người báo lịch nghỉ trước 1 sprint |
| **(e) Giả định chưa xác nhận: ngưỡng gián đoạn 9 phút và cách tính cửa sổ 14 ngày.** Ngưỡng `break_near_min` = 9 là mặc định suy luận (chốt ở [E02-13 (#48)][i48], gộp BREAK liền kề chốt ở [E08-19 (#191)][i191]); cách tính 14 ngày là suy luận. Ba issue [E08-03b (#165)][i165], [E08-10 (#177)][i177], [E02-05a (#28)][i28] tổng 10 SWP (60 giờ) là phạm vi làm lại tối đa. | [E08-03b (#165)][i165], [E08-10 (#177)][i177], [E02-05a (#28)][i28] (làm rõ ở [E02-13 (#48)][i48], [E08-19 (#191)][i191]) | Sprint 2-8 (2026-12-21 đến 2027-03-26); đổi ngưỡng chỉ là đổi bản ghi master ([E02-05a (#28)][i28]), đổi cách tính cửa sổ phải sửa mã ở [E08-10 (#177)][i177] | Viết test theo giá trị tham số, không gắn cứng 9 phút; hỏi Khách hàng bằng ví dụ số (theo spec LAB-4: 5 phút không hợp lệ, 9 phút hợp lệ) trước khi dựng [E08-03b (#165)][i165] | BA-1 chốt với Khách hàng trước 2027-01-18; Dev BE-3 làm [E08-03b (#165)][i165] ở Sprint 4 |
| **(f) Phụ thuộc IdP/MFA của Khách hàng.** Cần IdP OIDC của Khách hàng (môi trường thử, client, bảo đảm xác thực MFA) cho [E03-02 (#53)][i53] (8 SWP) và [E03-03 (#56)][i56] (8 SWP); 7 issue khác phụ thuộc trực tiếp, tổng 58 SWP kể cả hai issue này. | [E03-02 (#53)][i53], [E03-03 (#56)][i56]; phụ thuộc trực tiếp: [E01-05 (#13)][i13], [E03-04 (#59)][i59], [E03-08 (#71)][i71], [E05-03 (#93)][i93], [E06-10 (#122)][i122], [E10-04 (#213)][i213], [E10-11 (#228)][i228] | Bắt đầu Sprint 2 (2026-12-21); không có IdP thì mọi epic cần đăng nhập theo vai trò chỉ thử được bằng tài khoản giả, và [E10-04 (#213)][i213], [E10-11 (#228)][i228] (E2E theo vai trò, kiểm phân quyền) bị chặn | Xin thông tin IdP thử và tài khoản mẫu từng vai trò từ Sprint 1; nếu chưa có, thử bằng một IdP dựng riêng trong môi trường thử (phát sinh, tách issue riêng, chưa nằm trong estimate này) | BA-1 xin trước 2026-12-18; Dev BE-1 làm [E03-02a (#54)][i54] đầu Sprint 2 (2026-12-21) |
| **(g) Rủi ro quy mô.** Backlog chỉ phủ 8/55 màn; các nhóm FN-05, FN-06, FN-10, FN-12 (và FN-13 ở WBS 8) chưa break nên tổng nỗ lực thực tế lớn hơn 3.090 giờ hiện có. Theo LAB-1, riêng 4 nhóm FN chưa break là 174 người-ngày cơ sở (≈ 1.392 giờ), chưa tính màn của các nhóm đã break nhưng chưa phủ. | Chưa có issue; liên quan mọi epic | Mọi mốc: kế hoạch 12 sprint (2026-12-07 đến 2027-05-21) chỉ gồm phạm vi đã break | Break tiếp các nhóm còn lại trước khi cam kết mốc với Khách hàng; ghi rõ phạm vi 8 màn lõi trong mọi báo cáo; không nhận số liệu này như ước lượng toàn dự án | BA-1 họp phạm vi với Khách hàng cuối Sprint 1 (2026-12-18); phần break bổ sung do BA-1 làm ở Sprint 2-3 |
| **(h) Kế hoạch chưa trừ ngày nghỉ.** Mỗi sprint được tính đủ 10 ngày làm việc và 60 giờ/người; chưa trừ nghỉ cuối năm, Tết Nguyên đán, Tết dương lịch và Golden Week. Các khoảng ngày nghỉ dưới đây là giả định của kịch bản, chưa phải lịch chính thức. Sprint 2 (2026-12-21 đến 2027-01-01) trùm nghỉ cuối năm / Tết dương lịch của đội: 5 ngày làm việc; nếu cả đội nghỉ, công suất còn 270/540 giờ so với 366 giờ kế hoạch (thiếu 96 giờ); Sprint 5 (2027-02-01 đến 2027-02-12) trùm Tết Nguyên đán của đội Việt Nam (mùng 1 Tết rơi vào 2027-02-06 theo lịch âm, cần kiểm lại): 7 ngày làm việc; nếu cả đội nghỉ, công suất còn 162/540 giờ so với 348 giờ kế hoạch (thiếu 186 giờ); Sprint 2 (2026-12-21 đến 2027-01-01) trùm nghỉ Tết dương lịch phía Nhật (Khách hàng): 4 ngày làm việc, Khách hàng khó trả lời; Sprint 11 (2027-04-26 đến 2027-05-07) trùm Golden Week phía Nhật (Khách hàng): 5 ngày làm việc, Khách hàng khó trả lời; nằm trong UAT 2027-04-05 đến 2027-05-14. | Mọi issue ở Sprint 2, 5, 11 (41 mục lá, 768 giờ) | Sprint có nghỉ dài sẽ không đạt cam kết nếu không giảm việc; mỗi sprint trượt kéo lùi mốc hệ thống test 2027-04-02 và các sprint sau | Chốt lịch nghỉ chính thức của đội và của Khách hàng trước khi cam kết các sprint này; sau đó giảm cam kết hoặc dời việc sang sprint không nghỉ, ghi lại trong kế hoạch | BA-1 xin lịch nghỉ của Khách hàng và tổng hợp lịch của đội trước 2026-12-18 (hết Sprint 1), trước khi cam kết Sprint 2 (2026-12-21) |

Hàng PREMISE.md ghi giả định tương ứng: (a) A-03, A-30, A-31, A-32, A-33, A-35, A-36, A-38, A-39, A-40, A-43, A-49; (b) A-03, A-35, A-36, A-38, A-40, A-43; (e) A-03, A-33, A-35, A-36, A-38; (f) không có hàng PREMISE.md nào chạm phần này.

Số liệu rủi ro được tính lại từ `backlog/scored.json` và `backlog/sprint-plan.json`; "issue dùng giá trị tạm" là các issue được nêu tên trong ghi chú của các chỗ hở có xử lý `tạo issue làm rõ` (20 chỗ hở).

<!-- issue-links -->

[i3]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/3
[i4]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/4
[i6]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/6
[i11]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/11
[i12]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/12
[i13]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/13
[i16]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/16
[i18]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/18
[i19]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/19
[i21]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/21
[i22]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/22
[i28]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/28
[i48]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/48
[i51]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/51
[i52]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/52
[i53]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/53
[i54]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/54
[i56]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/56
[i59]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/59
[i71]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/71
[i73]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/73
[i75]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/75
[i76]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/76
[i87]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/87
[i88]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/88
[i89]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/89
[i93]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/93
[i103]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/103
[i104]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/104
[i108]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/108
[i109]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/109
[i113]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/113
[i122]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/122
[i131]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/131
[i134]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/134
[i135]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/135
[i141]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/141
[i143]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/143
[i144]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/144
[i147]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/147
[i152]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/152
[i155]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/155
[i159]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/159
[i165]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/165
[i170]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/170
[i173]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/173
[i175]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/175
[i176]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/176
[i177]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/177
[i184]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/184
[i185]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/185
[i187]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/187
[i188]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/188
[i189]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/189
[i190]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/190
[i191]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/191
[i192]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/192
[i193]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/193
[i206]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/206
[i207]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/207
[i212]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/212
[i213]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/213
[i228]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/228
[i234]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/234
[i240]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/240
[i247]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/247
[i248]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/248
