# PREMISE: chỗ backlog khác bản thiết kế LAB-4

PREMISE này ghi những chỗ backlog LAB-5 khác bản thiết kế LAB-4 nộp ngày 01/12/2026 và vì sao. Mỗi chỗ khác đều lần được về một chỗ hở hoặc mâu thuẫn phát hiện lúc break việc (xem [task-breakdown.md](task-breakdown.md) phần 4, nơi mỗi mục trỏ về đúng nhãn ở đây). Mã issue (ví dụ [E02-13 (#48)][i48]) là liên kết tới issue trên GitHub Project và chỉ tồn tại trong backlog của LAB-5; thiết kế LAB-4 gốc giữ nguyên, các "sửa" ở đây là quyết định áp dụng khi dựng bản thật.

| Phần | Nội dung | Số hàng |
|---|---|---|
| 1 | Spec thêm, bỏ, sửa so với LAB-4 (nhãn `S-`) | 19 |
| 2 | Giả định bổ sung (nhãn `A-`) | 55 |
| 3 | Hướng đã chốt ở chỗ LAB-4 để nhiều phương án (nhãn `H-`) | 9 |

Cả ba phần cùng lấy từ danh sách 84 chỗ hở ghi nhận khi break 10 epic; hai chỗ nói về cùng một vấn đề (`drive_avg2week_*`, gặp ở [E02 (#20)][i20] và [E08 (#160)][i160]) được gộp thành một hàng nên 84 chỗ hở ứng với 19 + 55 + 9 hàng. "Tổng SWP" ở các cột cuối tính trên mục lá (sub-issue, và issue không có sub), không tính issue làm rõ.

## 1. Spec thêm, bỏ, sửa so với LAB-4

| # | Spec (mã/file) | Thêm/Bỏ/Sửa | Trước → sau | Vì sao | Issue bị ảnh hưởng |
|---|---|---|---|---|---|
| S-01 | database/data-model-target.md §3 (dòng Đếm) | Sửa | Ghi "24 bảng thêm mới" nhưng cộng các nhóm trong ngoặc chỉ ra 23 → đếm lại: 2 giữ + 10 sửa + 3 (zones, temp_policy_versions, agreement_versions) + 24 thêm mới = 39; backlog bám danh sách bảng thực, không bám con số tổng | Break epic [E02 (#20)][i20]: khi lập từng bảng cho [E02-01 (#21)][i21]…[E02-12 (#45)][i45], cộng các nhóm ra 23 trong khi tổng 39 chỉ đúng khi có 24 bảng mới | [E02-01 (#21)][i21], [E02-02 (#22)][i22], [E02-03 (#23)][i23], [E02-06 (#30)][i30], [E02-07 (#31)][i31], [E02-09 (#35)][i35], [E02-10 (#39)][i39], [E02-11 (#42)][i42], [E02-12 (#45)][i45] (tổng 48 SWP) |
| S-02 | database/data-model-target.md §4.2 (driver_rule_versions) so với rules/business-rules.md §4.1, §6 | Sửa | business-rules gọi cột trung bình 2 tuần là `drive_avg2week_min` và cần thêm `break_near_min`; data-model-target dùng `drive_avg2week_per_week_min` và chưa có `break_near_min` → dùng `drive_avg2week_per_week_min` (= 2640 phút, [E02-05 (#27)][i27]), thêm `break_near_min` = 9 ở [E02-05a (#28)][i28], ghi chú đổi tên trong migration | Gặp hai lần: break [E02 (#20)][i20] ([E02-05a (#28)][i28] cần tên cột để tạo) và break [E08 (#160)][i160] ([E08-10 (#177)][i177] đọc ngưỡng 44 giờ/tuần). Hai spec LAB-4 đặt hai tên cho cùng một ngưỡng; chọn tên của data-model-target để [E08 (#160)][i160] đọc đúng cột [E02 (#20)][i20] tạo | [E02-05 (#27)][i27], [E08-10 (#177)][i177] (tổng 7 SWP) |
| S-03 | rules/business-rules.md §4.1 (ngoại lệ 4h30) so với database/data-model-target.md §4.7 (route_legs) | Thêm | Cờ "không đỗ được ở SA/PA" gắn ở leg DRIVE nhưng `route_legs` đích không có cột nào → thêm một cột boolean mặc định false trên `route_legs` ở [E02-10a (#40)][i40]; tên cột đặt khi làm và ghi vào tài liệu cho [E08 (#160)][i160] | Break [E02 (#20)][i20] ([E02-10a (#40)][i40]): ngoại lệ lái liên tục 4h30 cần nơi lưu cờ, mô hình đích không có chỗ; [E08-03c (#166)][i166] đọc cờ này | [E02-10a (#40)][i40], [E08-03c (#166)][i166] (tổng 7 SWP) |
| S-04 | adr/ADR-003-versioned-thresholds-as-data.md (vòng đời) so với database/data-model-target.md §4.2 | Sửa | ADR-003 nêu vòng đời bốn trạng thái (created, review, active, retired) → dùng năm trạng thái của data-model-target, thêm REJECTED | Break [E02 (#20)][i20] ([E02-02 (#22)][i22]): data-model-target thêm REJECTED vì màn duyệt SCR-01-08 cần nhánh từ chối, ADR-003 không có trạng thái này | [E02-02 (#22)][i22], [E03-07 (#68)][i68] (tổng 11 SWP) |
| S-05 | database/data-model-target.md §4.1 (app_users.id và idp_subject) | Sửa | Spec ghi `id uuid` là sub của IdP nhưng lại có cột `idp_subject` riêng → `id` là uuid nội bộ do hệ thống sinh, `idp_subject` là text unique lưu sub của IdP; mọi khóa ngoài "ai làm" trỏ vào `id` | Break [E03 (#49)][i49] ([E03-01a (#51)][i51], [E03-02b (#55)][i55]): hai điều trong cùng bảng tự mâu thuẫn, vì sub của IdP thường không phải uuid | [E03-01a (#51)][i51], [E03-02b (#55)][i55] (tổng 6 SWP) |
| S-06 | permissions/permissions-matrix.md §4 (dòng Gỡ cách ly) so với database/data-model-target.md §4.4 (approval_requests) | Sửa | Ma trận để R-MGR duyệt gỡ cách ly lô sai lệch mức cao, data-model-target ghi người duyệt là R-APR → theo ma trận: RELEASE_HIGH do R-MGR duyệt, SCRAP do R-APR duyệt; vai trò duyệt lấy từ `role_permissions` theo từng hành động nên đổi được bằng dữ liệu | Break [E03 (#49)][i49] ([E03-06b (#67)][i67]): hai spec LAB-4 chỉ hai vai trò khác nhau cho cùng một việc; ma trận quyền là nguồn quyết định quyền nên được chọn | [E03-06 (#65)][i65], [E05-03 (#93)][i93] (tổng 16 SWP) |
| S-07 | screens/SCR-02-02-inbound-inspection.md §3 ⑯ và Implementation Mapping; database/data-model-target.md §4.4 | Sửa | Screen spec nói mô hình đích chỉ có cột `photo_key` → dùng bảng `inspection_photos` (1–5 ảnh, sha256, object_key); bỏ cột `inspections.photo_key`; mô tả trong screen spec cần sửa cho khớp | Break [E04 (#73)][i73]: data-model-target §4.4 đã có `inspection_photos`, nên câu "chưa có bảng cho nhiều ảnh" trong screen spec đã lỗi thời | [E02-07a (#32)][i32], [E04-02a (#78)][i78], [E04-03 (#80)][i80], [E04-04c (#84)][i84] (tổng 12 SWP) |
| S-08 | screens/SCR-02-02-inbound-inspection.md §3 ③ so với database/data-model-target.md §5 (lots.supplier_code) | Sửa | Ô ③ là ô nhập tay → ③ là danh sách chọn từ `suppliers`, không bắt buộc; để trống thì lô vẫn được nhận và SCR-09-01 báo đứt liên kết do thiếu nhà cung cấp | Break [E04 (#73)][i73]: mô hình đích đã thay `lots.supplier` (text) bằng `supplier_code` khóa ngoại sang `suppliers`, ô nhập tay không còn khớp cột | [E04-04a (#82)][i82], [E04-06 (#86)][i86], [E02-11a (#43)][i43] (tổng 8 SWP) |
| S-09 | screens/SCR-02-02-inbound-inspection.md §6 (ô ④) so với database/data-model-target.md §5 | Sửa | Screen spec: `lot_code` duy nhất toàn hệ thống → duy nhất theo bộ ba (supplier_code, sku_id, lot_code); trùng cả bộ ba mới trả 409 LOT_ALREADY_EXISTS; cùng mã lô có thể có ở nhiều nhà cung cấp hoặc SKU | Break [E04 (#73)][i73]: screen spec và data-model-target §5 nói khác nhau về phạm vi duy nhất của mã lô; theo mô hình đích thì màn truy xuất phải hiển thị kèm SKU và nhà cung cấp (xem S-19) | [E02-11a (#43)][i43], [E04-02 (#77)][i77], [E09-02a (#196)][i196] (tổng 14 SWP) |
| S-10 | screens/SCR-02-02-inbound-inspection.md §6 (LOT_ALREADY_EXISTS 409) so với database/data-model-target.md §4.8 và F02-04 | Thêm | Screen spec chỉ nói thử lại trả 409, mô hình đích có `idempotency_keys` "trả kết quả cũ" → hỗ trợ cả hai: có Idempotency-Key thì thử lại trả kết quả cũ; không có key thì trùng bộ khóa trả 409 LOT_ALREADY_EXISTS | Break [E04 (#73)][i73] ([E04-02b (#79)][i79]): hai spec mô tả hai cơ chế chống trùng khác nhau và không nói endpoint nhập hàng dùng cơ chế nào | [E04-02b (#79)][i79], [E02-12b (#47)][i47] (tổng 6 SWP) |
| S-11 | database/data-model-target.md §4.4 (lot_status_events) | Thêm | Spec chỉ ghi lịch sử mỗi lần QC RELEASE/SCRAP → thêm một dòng khởi tạo (`from_status` rỗng) trong giao dịch nhập, để lịch sử trạng thái bắt đầu từ lúc nhận; bỏ dòng này nếu BA xác nhận không cần | Break [E04 (#73)][i73] ([E04-02a (#78)][i78]): spec không nói lô mới tạo (nhất là lô vào QUARANTINE ngay) có dòng khởi tạo hay không; thiếu thì lịch sử của lô bắt đầu giữa chừng | [E04-02a (#78)][i78], [E02-07a (#32)][i32] (tổng 7 SWP) |
| S-12 | database/data-model-target.md §4.4 (approval_requests) so với permissions/permissions-matrix.md §4 | Sửa | Ô ⑬ cho chọn nhóm duyệt R-MGR hoặc R-APR → nhóm duyệt do server suy từ hành động (SCRAP → R-APR, RELEASE_HIGH → R-MGR); ⑬ chỉ hiển thị nhóm đó, không cho chọn | Break [E05 (#88)][i88]: `approval_requests` không có cột lưu nhóm duyệt và spec không nói ai quyết định; để người dùng chọn tự do sẽ trái ma trận quyền (xem S-06) | [E03-06b (#67)][i67], [E05-03a (#94)][i94], [E05-05 (#99)][i99] (tổng 11 SWP) |
| S-13 | screens/SCR-04-01-allocation.md §4.1 (③ status = AVAILABLE) so với database/data-model-target.md §3 và §4.5 | Sửa | Thứ tự loại trừ ③ chỉ loại lô có trạng thái khác AVAILABLE → ③ loại cả lô đang HOLD (thuộc ca sai lệch đang mở), cùng mã QUARANTINE, lý do ghi "lô đang HOLD theo ca sai lệch"; xác nhận ở [E06-13 (#131)][i131] | Break [E06 (#104)][i104] ([E06-01a (#106)][i106]): mô hình đích nói lô thuộc ca sai lệch đang mở là HOLD và không được phân bổ, nhưng HOLD không phải giá trị cột nên bước ③ để lọt | [E06-01a (#106)][i106], [E07-17 (#154)][i154] (tổng 5 SWP) |
| S-14 | screens/SCR-04-01-allocation.md §3 ㉒ và Implementation Mapping so với database/data-model-target.md §4.4 | Thêm | Spec nói R-APR duyệt qua API duyệt chung, nhưng `approval_requests` không có entity ORDER và `allocation_reversals` không có trạng thái chờ → giai đoạn chờ dùng `approval_requests` (entity ORDER, action RELEASE_ALLOCATION); khi duyệt mới ghi `allocation_reversals` trong cùng giao dịch; cần bổ sung hai giá trị này vào data-model-target §4.4 | Break [E06 (#104)][i104] ([E06-10 (#122)][i122]): luồng giải phóng phân bổ cần bước chờ duyệt, mà hai bảng trong mô hình đích không đủ để biểu diễn bước đó | [E06-10 (#122)][i122], [E03-06a (#66)][i66] (tổng 11 SWP) |
| S-15 | screens/SCR-04-01-allocation.md §4 (Prototype khác thiết kế điểm 8) | Bỏ | Thiết kế đích "nên hiện lô SCRAPPED kèm lý do" → bỏ yêu cầu này: lô 廃棄 (`qty_available` = 0) không đưa vào bảng đánh giá ⑭, như prototype | Break [E06 (#104)][i104]: không có mã loại trừ nào dành cho trạng thái SCRAPPED, hiển thị lô này sẽ phải đặt thêm mã mà spec không định nghĩa | [E06-01a (#106)][i106], [E06-11b (#127)][i127] (tổng 8 SWP) |
| S-16 | database/data-model-target.md (39 bảng) và rules/business-rules.md §6 | Thêm | Mô hình đích không có bảng cấu hình có version → thêm một bảng tham số có `effective_from` riêng cho SLA review và giờ dịch vụ ([E07-10 (#144)][i144]), ngoài 39 bảng | Break [E07 (#132)][i132] ([E07-10 (#144)][i144]): business-rules §6 yêu cầu SLA review và giờ dịch vụ là tham số có version, GAP-23 chỉ gợi ý một bảng cấu hình chung, không bảng nào trong mô hình đích nhận việc này | [E07-10 (#144)][i144], [E07-09 (#143)][i143] (tổng 4 SWP) |
| S-17 | database/data-model-target.md §4.7 (route_versions) và database/prototype-vs-design-gaps.md GAP-31 | Thêm | GAP-31 yêu cầu lưu kết quả kiểm theo version nhưng `route_versions` không có cột → thêm cột `check_result` (jsonb) ở [E08-12b (#181)][i181], sau khi `route_versions` được tạo ở [E02-10 (#39)][i39] | Break [E08 (#160)][i160] ([E08-12b (#181)][i181]): công bố tuyến phải lưu kết quả kiểm tại thời điểm công bố, mà bảng do [E02-10 (#39)][i39] tạo chưa có chỗ lưu | [E08-12b (#181)][i181], [E02-10a (#40)][i40] (tổng 8 SWP) |
| S-18 | screens/SCR-09-01-trace-search.md §4 (Prototype khác thiết kế điểm 4) và §5 (partial) | Thêm | Thiết kế đích bỏ giới hạn 20 dòng và thêm phân trang nhưng không nói thứ tự, cỡ trang → sắp theo `received_at` giảm dần rồi `lot_code`; trang mặc định 20 dòng, tối đa 100 | Break [E09 (#193)][i193] ([E09-02a (#196)][i196]): thiếu thứ tự và cỡ trang thì phân trang cho kết quả khác nhau giữa các lần gọi, test không viết được | [E09-02a (#196)][i196], [E09-05a (#203)][i203] (tổng 6 SWP) |
| S-19 | database/data-model-target.md §5 (lots: unique theo supplier_code, sku_id, lot_code) so với screens/SCR-09-01-trace-search.md §4.1 | Sửa | Tìm theo mã lô có thể trả nhiều lô cùng mã, spec chưa nói cách phân biệt khi truy xuất thu hồi → thẻ lô luôn hiển thị kèm SKU và nhà cung cấp (⑦-2, ⑦-5), kết quả không gộp các lô cùng mã | Break [E09 (#193)][i193]: hệ quả trực tiếp của việc mã lô chỉ duy nhất theo bộ ba (xem S-09); truy xuất để thu hồi mà gộp nhầm hai lô cùng mã là lỗi nghiêm trọng | [E09-02b (#197)][i197], [E09-05b (#204)][i204] (tổng 5 SWP) |

## 2. Giả định bổ sung

Giả định chỉ lấp chỗ LAB-4 và RFP để ngỏ, không ghi đè điều đã nêu rõ. Hàng "chưa giả định, để mở" là chỗ không có cơ sở để giả định; backlog chỉ làm phần không phụ thuộc vào câu trả lời. Hàng có issue làm rõ (nêu ở cột cuối) đã có việc hỏi Khách hàng trong backlog.

| # | Giả định | Chỗ spec/RFP để ngỏ | Ảnh hưởng tới issue/estimate |
|---|---|---|---|
| A-01 | Chưa giả định, để mở: mọi con số RPO/RTO đặt ra bây giờ đều là con số tự nghĩ ra, chưa có yêu cầu nào để dựa. Cách làm hiện tại: [E01-01b (#4)][i4] dùng mặc định của dịch vụ managed và chạy thử khôi phục; thông số chính thức cập nhật khi có NFR-AVL/BCP của RFP | Không nêu RPO/RTO hay thời gian giữ bản sao lưu (architecture.md §6, Sao lưu / DR) ([E01 (#1)][i1]) | [E01-01b (#4)][i4] (tổng 3 SWP) |
| A-02 | Chưa giả định, để mở: thời hạn giữ là quyết định pháp lý/vận hành của Khách hàng, spec không có cơ sở để chọn. Cách làm hiện tại: [E01-02b (#7)][i7] bật versioning và khóa đối tượng nhưng chưa đặt thời hạn cố định; hạn giữ chốt cùng F10-04 và Khách hàng | Không nêu thời hạn giữ và chế độ khóa của object storage (architecture.md §6, khóa chống sửa [Suy luận]) ([E01 (#1)][i1]) | [E01-02b (#7)][i7], [E07-06 (#138)][i138] (tổng 6 SWP) |
| A-03 | Dùng 9 phút làm giá trị tạm ở [E02-05a (#28)][i28], đổi được bằng phiếu master mà không sửa mã; hỏi Khách hàng ở [E02-13 (#48)][i48] | Ngưỡng dưới của gián đoạn ngắn và cách tính cửa sổ 14 ngày chưa chốt (chờ OPS-LAW-01) ([E02 (#20)][i20]) | [E02-05a (#28)][i28], [E08-03b (#165)][i165], [E08-10 (#177)][i177] (tổng 10 SWP); làm rõ: [E02-13 (#48)][i48] |
| A-04 | Seed dùng nhãn `KAIZEN-KIJUN-2024.04` (bỏ hậu tố prototype); [E02-13 (#48)][i48] chốt nhãn cuối | Nhãn version giờ lái của bản thật chưa có; prototype dùng nhãn "KAIZEN-KIJUN-2024.04 (prototype)" ([E02 (#20)][i20]) | [E02-04 (#26)][i26] (tổng 3 SWP); làm rõ: [E02-13 (#48)][i48] |
| A-05 | `change_request_id` cho phép null chỉ với dòng seed khởi tạo trong migration; mọi thay đổi sau đó bắt buộc có phiếu | Spec không nói bộ ngưỡng nhiệt khởi tạo đi qua phiếu đổi master như thế nào (temp_policy_versions.change_request_id) ([E02 (#20)][i20]) | [E02-03a (#24)][i24] (tổng 3 SWP) |
| A-06 | Chưa giả định, để mở: đây là quyết định của luồng gỡ cách ly ở [E05 (#88)][i88], không phải của bảng master; [E05 (#88)][i88] có giả định tạm riêng (xem hàng A-21). Cách làm hiện tại: [E02-01 (#21)][i21] chưa thêm cột; việc chọn vị trí đích khi gỡ cách ly (QC chọn hay cấu hình) để [E05 (#88)][i88] quyết định | Khi gỡ cách ly, prototype dùng ánh xạ cứng C-Q-01 sang C-01-01 và F-Q-01 sang F-01-01; `locations` đích không có cột chỉ vị trí đích ([E02 (#20)][i20]) | [E02-01 (#21)][i21], [E05-02 (#90)][i90] (tổng 11 SWP) |
| A-07 | Chưa giả định, để mở: Khách hàng chưa trả lời Q21, con số giới hạn không có nguồn. Cách làm hiện tại: [E02-10a (#40)][i40] tạo cột `extension_count` nhưng chưa ràng buộc; ràng buộc số lần chốt khi Q21 có đáp án (BR-DH-03) | Giới hạn số lần kéo dài của tài xế chưa rõ [Giả định Q21] (route_versions.extension_count) ([E02 (#20)][i20]) | [E02-10a (#40)][i40], [E08-14 (#183)][i183] (tổng 8 SWP) |
| A-08 | Mỗi giá trị text khác nhau tạo một dòng `suppliers` với mã sinh tự động; "（未入力）" ánh xạ sang nhà cung cấp mã UNKNOWN để không mất dòng nào; Khách hàng rà soát danh sách sau | Spec không nói cách ánh xạ giá trị text tự do của `lots.supplier` (kể cả "（未入力）") sang bảng `suppliers` ([E02 (#20)][i20]) | [E02-01 (#21)][i21], [E02-11a (#43)][i43] (tổng 6 SWP) |
| A-09 | Hạn mặc định 24 giờ kể từ lúc tạo, cấu hình được; chưa có yêu cầu RFP nào ràng buộc con số này | Thời hạn giữ khóa idempotency không được nêu (idempotency_keys.expires_at) ([E02 (#20)][i20]) | [E02-12b (#47)][i47] (tổng 3 SWP) |
| A-10 | [E03-01b (#52)][i52] chốt quy ước đặt tên và seed từ ma trận §3, §4; BA xem lại danh mục trước khi [E03-04b (#61)][i61] dùng | Danh mục mã quyền chưa được định nghĩa trong permissions-matrix (role_permissions.permission_code) ([E03 (#49)][i49]) | [E03-01b (#52)][i52], [E03-04b (#61)][i61] (tổng 8 SWP) |
| A-11 | `privileged` seed true cho R-ADM, R-APR, R-IT và đổi được bằng dữ liệu; MFA do IdP thực hiện, hệ thống chỉ kiểm claim bảo đảm xác thực trong token ([E03-03b (#58)][i58]) | Danh sách vai trò đặc quyền chỉ là đề xuất R-ADM, R-APR, R-IT [Suy luận]; spec không nói MFA do IdP hay hệ thống thực hiện ([E03 (#49)][i49]) | [E03-03b (#58)][i58] (tổng 5 SWP) |
| A-12 | Thời hạn không hoạt động cấu hình được; mặc định đề xuất 30 phút cho R-WH ở thiết bị dùng chung và 8 giờ cho PC, chờ Khách hàng xác nhận | Không nêu thời hạn phiên cho từng loại thiết bị (permissions-matrix §6, §7) ([E03 (#49)][i49]) | [E03-03a (#57)][i57] (tổng 3 SWP) |
| A-13 | Chưa giả định, để mở: câu trả lời là quyết định tổ chức của Khách hàng; đã dựng sao cho cả hai đáp án đều rẻ. Cách làm hiện tại: Dựng với 10 vai trò hiện tại; vai trò và quyền là dữ liệu nên thêm vai trò mới chỉ cần seed và cập nhật ma trận, không đổi mã | Chưa rõ Trưởng kho và Quản lý tồn có là vai trò riêng, tách khỏi R-MGR hay không (permissions-matrix §8) ([E03 (#49)][i49]) | [E03-01a (#51)][i51] (tổng 3 SWP) |
| A-14 | Dựng theo mô tả trong ma trận: SCR-01-08 có danh sách phiếu, chi tiết trước/sau, duyệt/từ chối; SCR-11-01 gán và thu hồi vai trò; SCR-00-02 là menu theo vai trò; bố cục chi tiết chốt cùng Khách hàng khi review | SCR-01-08, SCR-11-01, SCR-00-02 chỉ có mô tả mức LAB-1, không có screen spec hay wireframe chi tiết ([E03 (#49)][i49]) | [E03-07b (#70)][i70], [E03-08 (#71)][i71], [E03-09 (#72)][i72] (tổng 8 SWP) |
| A-15 | Sau khi duyệt, cập nhật trực tiếp bản ghi master và lưu `payload_before`, `payload_after` trong phiếu làm lịch sử ([E03-07a (#69)][i69]) | Bốn loại master SKU, CUSTOMER, LOCATION, SUPPLIER không có bảng version nhưng vẫn đi qua phiếu duyệt (master_change_requests) ([E03 (#49)][i49]) | [E03-07a (#69)][i69] (tổng 5 SWP) |
| A-16 | Tạm dùng 良好/破損/汚損/その他 và 1–5 ảnh JPEG/PNG ≤ 5 MB như spec đề xuất; hỏi Khách hàng ở [E04-07 (#87)][i87] | Bộ giá trị 包装 và giới hạn số ảnh đều đánh dấu [Suy luận] (Q27) nhưng quyết định hình dạng cột và validation ([E04 (#73)][i73]) | [E04-03 (#80)][i80], [E04-04c (#84)][i84] (tổng 5 SWP); làm rõ: [E04-07 (#87)][i87] |
| A-17 | Tạm chặn 製造日 ở tương lai và 期限日 ≤ 製造日; 期限日 đã qua chỉ cảnh báo; hỏi Khách hàng ở [E04-07 (#87)][i87] | GAP-22: chưa rõ lô có 期限日 đã quá hạn bị chặn hay chỉ cảnh báo; ngưỡng cảnh báo "hỏi khách" ([E04 (#73)][i73]) | [E04-01a (#75)][i75] (tổng 3 SWP); làm rõ: [E04-07 (#87)][i87] |
| A-18 | Hỗ trợ mã định danh GS1 (10) cho lô, (17) cho hạn dùng, (15) cho hạn tốt nhất; loại hạn trên màn vẫn lấy từ SKU, người dùng kiểm lại trước khi xác nhận | Spec chỉ nói GS1-128 chứa lô và hạn, không nêu mã định danh nào và hạn là 賞味期限 hay 消費期限 [Giả định Q04] ([E04 (#73)][i73]) | [E04-05 (#85)][i85] (tổng 2 SWP) |
| A-19 | Chưa giả định, để mở: chưa có spec SCR-02-04 nên chưa biết phiếu ngoại lệ tác động thế nào lên kiểm hàng; mở lại khi có spec. Cách làm hiện tại: Phạm vi hiện tại chặn tuyệt đối ZONE_MISMATCH | Ngoại lệ vùng nhiệt đã duyệt (仮温度帯, Q15) làm vị trí lệch vùng SKU nhưng SCR-02-04 chưa có spec ([E04 (#73)][i73]) | [E04-01b (#76)][i76] (tổng 3 SWP) |
| A-20 | Tạm chỉ hiển thị cảnh báo, không tự giải phóng phân bổ; hỏi Khách hàng ở [E05-07 (#103)][i103] | Spec chỉ cảnh báo khi lô đang gắn đơn phân bổ bị chuyển 隔離 hoặc 廃棄, không nói phân bổ và đơn đó xử lý thế nào ([E05 (#88)][i88]) | [E05-04b (#98)][i98] (tổng 5 SWP); làm rõ: [E05-07 (#103)][i103] |
| A-21 | Tạm ánh xạ vị trí cách ly sang vị trí thường cùng vùng dưới dạng cấu hình dữ liệu; lô 常温 giữ nguyên vị trí; hỏi Khách hàng ở [E05-07 (#103)][i103] | Vị trí lô sau gỡ cách ly đang là bảng cứng; thiết kế đích dùng `locations` nhưng F03-02 (đề xuất vị trí) chưa thiết kế ([E05 (#88)][i88]) | [E05-02a (#91)][i91], [E02-01 (#21)][i21] (tổng 8 SWP); làm rõ: [E05-07 (#103)][i103] |
| A-22 | Tạm cảnh báo trong phản hồi và trên giao diện, không chặn; hỏi Khách hàng ở [E05-07 (#103)][i103] | GAP-32: cảnh báo hay chặn khi gỡ cách ly lô quá hạn, "mức chặn hỏi khách" chưa chốt ([E05 (#88)][i88]) | [E05-01 (#89)][i89], [E05-04b (#98)][i98] (tổng 8 SWP); làm rõ: [E05-07 (#103)][i103] |
| A-23 | Mức cao = lô có dòng `deviation_case_lots` chưa có `released_at` thuộc ca severity = 3 chưa đóng; test dùng dữ liệu tạo trực tiếp trong bảng; màn quản lý ca nằm ngoài [E05 (#88)][i88] | "Ca sai lệch mức cao" quyết định ai duyệt gỡ cách ly nhưng SCR-08-03 chưa có spec nên chưa biết cách xác định lô thuộc ca mức cao ([E05 (#88)][i88]) | [E05-01 (#89)][i89], [E05-03a (#94)][i94] (tổng 6 SWP) |
| A-24 | HOLD không phải giá trị của cột trạng thái; lô đang HOLD vẫn coi là 可用 về cột nên được phép 隔離, các nhánh khác theo bảng §4.1; cần BA xác nhận cùng [E07 (#132)][i132] | Mô hình đích nói lô có thể ở HOLD (suy từ ca sai lệch) nhưng bảng chuyển trạng thái chỉ có 可用, 隔離中, 廃棄; không nói HOLD có cho 隔離 hoặc 廃棄 trực tiếp không ([E05 (#88)][i88]) | [E05-01 (#89)][i89], [E07-17 (#154)][i154] (tổng 5 SWP) |
| A-25 | Tạm mỗi đơn có `cutoff_slot`; "đã qua giờ chốt" khi giờ JST hiện tại ≥ giờ slot của ngày làm việc trước 納品日; hỏi Khách hàng ở [E06-13 (#131)][i131] | Chốt đơn 11:00 và 16:00 nhưng không nói ngày áp dụng so với ngày giao, slot gắn theo đơn hay chuyến, đơn lập sau giờ chốt xử lý ra sao [Giả định Q10] ([E06 (#104)][i104]) | [E06-10b (#124)][i124], [E06-12b (#130)][i130] (tổng 6 SWP); làm rõ: [E06-13 (#131)][i131] |
| A-26 | Chưa giả định, để mở: đường thoát khỏi trạng thái này thuộc hai màn chưa được thiết kế, dựng tạm sẽ phải tự bịa luồng nghiệp vụ. Cách làm hiện tại: [E06 (#104)][i104] dừng ở việc đưa đơn sang BUSINESS_REVIEW và ghi audit; mở lại khi có spec SCR-04-02 | Đơn 業務レビュー保留 chỉ quay lại OPEN qua SCR-04-02 và cấu hình ở SCR-01-03, cả hai chưa có spec; không có thì đơn kẹt ([E06 (#104)][i104]) | [E06-06 (#114)][i114] (tổng 3 SWP) |
| A-27 | `ruleVersion` là hằng chuỗi trong mã quy tắc (ví dụ ALLOC-RULES-yyyy.mm), tăng khi đổi thứ tự hoặc điều kiện quy tắc | Spec yêu cầu ghi version thuật toán vào `decision` nhưng không nói định dạng hoặc nơi quản lý ([E06 (#104)][i104]) | [E06-08 (#118)][i118] (tổng 3 SWP) |
| A-28 | Chưa giả định, để mở: bước giao không nằm trong epic nào của đợt này, và GAP-24 còn hỏi Khách hàng có chấp nhận cảnh báo thay vì chặn; cần quyết ở nhóm POD. Cách làm hiện tại: [E06 (#104)][i104] chỉ kiểm lúc phân bổ | GAP-24: F04-02 yêu cầu chặn cả lúc giao, nhưng bước giao (POD, F06) không thuộc epic nào nên 日付逆転 và hạn dùng không được kiểm lại giữa phân bổ và giao ([E06 (#104)][i104]) | [E06-02 (#108)][i108], [E06-04 (#110)][i110] (tổng 7 SWP) |
| A-29 | Cài theo giả định hiện tại và giữ các ca biên thành test riêng (TC-AL-01, 08; TC-WN-01, 02) để đổi nhanh nếu Khách hàng trả lời khác | Ba quy tắc cốt lõi (làm tròn xuống cửa sổ giao, hạn bằng nhau vẫn giao, "đến hạn" là hạn ≤ ngày giao) vẫn là giả định chờ khách (Q12, Q13, Q28) ([E06 (#104)][i104]) | [E06-02 (#108)][i108], [E06-04a (#111)][i111], [E06-05 (#113)][i113] (tổng 6 SWP) |
| A-30 | [E07-09 (#143)][i143] và [E07-10 (#144)][i144] dùng 06:00–22:00 JST làm tham số cấu hình; hỏi Khách hàng ở [E07-20 (#159)][i159] | Giờ dịch vụ 06:00–22:00 JST và câu "時間外" chỉ là mặc định suy luận; Q02 chưa có trả lời ([E07 (#132)][i132]) | [E07-09 (#143)][i143], [E07-10 (#144)][i144], [E07-16b (#152)][i152] (tổng 7 SWP); làm rõ: [E07-20 (#159)][i159] |
| A-31 | [E07-07b (#141)][i141] dùng các giá trị mặc định này làm tham số cấu hình; hỏi Khách hàng ở [E07-20 (#159)][i159] | Giới hạn 5 MB, chỉ UTF-8, mẫu tên file logger-{mã}-{yyyymmdd}.csv, timestamp không offset coi là JST đều là mặc định chờ xác nhận ([E07 (#132)][i132]) | [E07-02 (#134)][i134], [E07-03 (#135)][i135], [E07-07b (#141)][i141] (tổng 8 SWP); làm rõ: [E07-20 (#159)][i159] |
| A-32 | [E07-18 (#155)][i155] viết bảng chuyển trạng thái và định nghĩa mức độ thành dữ liệu cấu hình để đổi không cần sửa mã; hỏi Khách hàng ở [E07-20 (#159)][i159] | Ca sai lệch có 8 trạng thái nhưng không có bảng chuyển hợp lệ và không định nghĩa 3 mức độ (Q14) ([E07 (#132)][i132]) | [E07-18 (#155)][i155], [E07-19b (#158)][i158] (tổng 8 SWP); làm rõ: [E07-20 (#159)][i159] |
| A-33 | [E08-03b (#165)][i165] dùng `break_near_min` từ DriverRuleParams (seed 9) và gộp BREAK liền kề; ngưỡng 9 chốt ở [E02-13 (#48)][i48], việc gộp chốt ở [E08-19 (#191)][i191] | Ngưỡng dưới gián đoạn ngắn (`break_near_min` = 9) chỉ là mặc định suy luận; chưa chốt việc gộp BREAK liền kề thành một đoạn ([E08 (#160)][i160]) | [E08-03a (#164)][i164], [E08-03b (#165)][i165] (tổng 6 SWP); làm rõ: [E02-13 (#48)][i48], [E08-19 (#191)][i191] |
| A-34 | Cờ gắn ở leg DRIVE, không duyệt riêng ([E08-03c (#166)][i166]); xác nhận ở [E08-19 (#191)][i191] | Cờ "không đỗ được ở SA/PA" do R-PLN ghi kèm lý do, không qua bước duyệt, là mặc định suy luận ([E08 (#160)][i160]) | [E08-03c (#166)][i166] (tổng 2 SWP); làm rõ: [E08-19 (#191)][i191] |
| A-35 | [E08-10 (#177)][i177] triển khai theo cách tính suy luận này; xác nhận ở [E08-19 (#191)][i191] | Cách tính cửa sổ 14 ngày (tổng lái 14 ngày liền kề không quá 88 giờ) và mã vi phạm TWO_WEEK_AVG đều là suy luận ([E08 (#160)][i160]) | [E08-10 (#177)][i177] (tổng 2 SWP); làm rõ: [E08-19 (#191)][i191] |
| A-36 | Coi cả bốn nhóm là vi phạm chặn; mã đề xuất RESTRAINT_MONTH, RESTRAINT_YEAR, OVERTIME_YEAR ([E08-08a (#174)][i174], [E08-08b (#175)][i175], [E08-09 (#176)][i176]); xác nhận ở [E08-19 (#191)][i191] | Giới hạn tháng, năm, làm thêm, 2 tuần ghi "Chặn [Suy luận]" và không có mã vi phạm cho nhóm tháng, năm, làm thêm ([E08 (#160)][i160]) | [E08-08a (#174)][i174], [E08-08b (#175)][i175], [E08-09 (#176)][i176], [E08-10 (#177)][i177] (tổng 9 SWP); làm rõ: [E08-19 (#191)][i191] |
| A-37 | Chưa giả định, để mở: Khách hàng chưa trả lời Q21, con số giới hạn không có nguồn. Cách làm hiện tại: không dựng giới hạn số lần; [E08-14 (#183)][i183] chỉ ghi `extension_count` | Giới hạn số lần kéo dài 13h sang 15h trong kỳ chờ Q21; hệ thống mới có cờ boolean (BR-DH-03) ([E08 (#160)][i160]) | [E08-14 (#183)][i183] (tổng 3 SWP) |
| A-38 | [E08-07 (#170)][i170] và [E08-16 (#185)][i185] dựng đường vào bằng bảng actual; các giới hạn dài hạn kiểm bằng dữ liệu thử cho đến khi có phản hồi ở [E08-20 (#192)][i192] | Spec không nêu dữ liệu giờ thực tế đến từ đâu (chỉ có bảng `route_leg_actuals`, nguồn DEVICE hoặc MANUAL) và không có đặc tả nạp dữ liệu chấm công ([E08 (#160)][i160]) | [E08-07 (#170)][i170], [E08-08 (#173)][i173], [E08-09 (#176)][i176], [E08-10 (#177)][i177], [E08-16 (#185)][i185] (tổng 18 SWP); làm rõ: [E08-20 (#192)][i192] |
| A-39 | [E08-08b (#175)][i175] nhận cờ `agreementApplied` làm tham số đầu vào để không phụ thuộc cách lưu; hỏi Khách hàng ở [E08-20 (#192)][i192] | Nhắc cờ thỏa thuận cho mức 310h/3.400h nhưng mô hình đích không có cột hay bảng lưu cờ này ([E08 (#160)][i160]) | [E08-08b (#175)][i175] (tổng 3 SWP); làm rõ: [E08-20 (#192)][i192] |
| A-40 | [E08-09 (#176)][i176] nhận tổng giờ làm thêm đã tính sẵn; hỏi Khách hàng ở [E08-20 (#192)][i192] | Giờ làm thêm (時間外) được nêu tách khỏi giờ ràng buộc nhưng không định nghĩa cách tính từ dữ liệu giờ làm (BR-DH-13) ([E08 (#160)][i160]) | [E08-09 (#176)][i176] (tổng 2 SWP); làm rõ: [E08-20 (#192)][i192] |
| A-41 | Xét cả hai chiều ([E08-06 (#169)][i169]), vì quy định áp cho mọi cặp hai ngày liên tiếp | Prototype ghi "chưa xét cặp ngày với ngày sau"; không nói thiết kế đích có xét hay không (BR-DH-09) ([E08 (#160)][i160]) | [E08-06 (#169)][i169] (tổng 3 SWP) |
| A-42 | Trục thời gian theo giờ bắt đầu và kết thúc của tuyến ([E08-17a (#187)][i187]); tuyến vắt qua nửa đêm tính vào ngày bắt đầu khi gom giờ ([E08-07b (#172)][i172]) | Timeline cố định 04:00–24:00 làm tuyến qua nửa đêm bị cắt; spec không nói thiết kế đích cho trục thời gian ([E08 (#160)][i160]) | [E08-17a (#187)][i187], [E08-07b (#172)][i172] (tổng 6 SWP) |
| A-43 | R-PLN ghi nguồn MANUAL; DEVICE do thiết bị tài xế qua SCR-07-04, ngoài phạm vi ([E08-16 (#185)][i185]); xác nhận ở [E08-20 (#192)][i192] | Không nêu vai trò nào ghi giờ thực tế và ai là nguồn DEVICE (route_leg_actuals) ([E08 (#160)][i160]) | [E08-16 (#185)][i185], [E02-10b (#41)][i41] (tổng 5 SWP); làm rõ: [E08-20 (#192)][i192] |
| A-44 | [E08-14 (#183)][i183] dùng R-PLN đề xuất, R-APR duyệt; xác nhận ở [E08-19 (#191)][i191] | Vai trò duyệt cờ 延長条件 là R-APR chỉ ở mức suy luận vì Q21 chưa trả lời ([E08 (#160)][i160]) | [E08-14 (#183)][i183] (tổng 3 SWP); làm rõ: [E08-19 (#191)][i191] |
| A-45 | Khóa nhà cung cấp khớp bằng đúng `supplier_code` hoặc chứa chuỗi trên `suppliers.name` (không phân biệt hoa thường) | Mô hình đích thay `lots.supplier` bằng `supplier_code` khóa ngoại nên khóa tìm "chứa chuỗi trên lots.supplier" không còn cột để so khớp ([E09 (#193)][i193]) | [E09-01 (#194)][i194], [E09-02a (#196)][i196] (tổng 4 SWP) |
| A-46 | Tạm ẩn trường nhà cung cấp và cây upstream với R-SLS; hỏi Khách hàng ở [E09-06 (#206)][i206] | Việc ẩn nhà cung cấp với R-SLS chỉ là suy luận, "chưa có nguồn", nhưng quyết định hình dạng phản hồi API ([E09 (#193)][i193]) | [E09-02b (#197)][i197], [E09-03b (#200)][i200] (tổng 6 SWP); làm rõ: [E09-06 (#206)][i206] |
| A-47 | Tạm dùng nguyên văn đề xuất trong spec; hỏi Khách hàng ở [E09-06 (#206)][i206] | Nhãn 連携切れ và các câu thông báo tiếng Nhật là đề xuất chờ BA/khách duyệt ([E09 (#193)][i193]) | [E09-05a (#203)][i203], [E09-05c (#205)][i205] (tổng 6 SWP); làm rõ: [E09-06 (#206)][i206] |
| A-48 | `delivery_history` giữ tham chiếu lô như prototype (tra cứu hiện có hiển thị lịch sử nhận theo từng lô); cần xác nhận ở nhóm dữ liệu ([E02 (#20)][i20]) | Spec so "dòng nhận cho lô đó" nhưng không nói `delivery_history` liên kết tới lô bằng cột nào ([E09 (#193)][i193]) | [E09-03a (#199)][i199], [E02-11b (#44)][i44] (tổng 4 SWP) |
| A-49 | [E10-13 (#234)][i234] chỉ đo cơ sở, không đặt ngưỡng đạt; [E10-17 (#240)][i240] dùng bộ luật mặc định của công cụ quét; hỏi Khách hàng ở [E10-23 (#248)][i248] | Bảng NFR không có số đo hiệu năng, khả dụng, thời gian khôi phục; NFR-ACC-01 không nêu chuẩn cụ thể ([E10 (#207)][i207]) | [E10-13 (#234)][i234], [E10-17 (#240)][i240] (tổng 6 SWP); làm rõ: [E10-23 (#248)][i248] |
| A-50 | Tầng API dùng một nguồn thời gian thay được ở môi trường test và không có ở môi trường vận hành ([E10-04a (#214)][i214]) | Kết quả mong đợi tính theo ngày chạy D và mốc 15 phút của alarm nhưng spec không nêu cách thay đồng hồ khi test ([E10 (#207)][i207]) | [E10-04a (#214)][i214] (tổng 3 SWP) |
| A-51 | Chưa giả định, để mở: test case không có đầu vào/kết quả cụ thể và phụ thuộc dữ liệu giờ thực tế chưa có nguồn. Cách làm hiện tại: [E10-22 (#247)][i247] đưa TC-DH-08 vào danh sách ngoại lệ cho đến khi [E08-20 (#192)][i192] chốt nguồn dữ liệu; E2E của các giới hạn dài hạn bổ sung sau | Ca tháng, năm, làm thêm, 2 tuần chỉ nêu "vượt giá trị §4", không có đầu vào và kết quả mong đợi cụ thể, và cần giờ thực tế (TC-DH-08) ([E10 (#207)][i207]) | [E10-22 (#247)][i247] (tổng 2 SWP) |
| A-52 | [E10-02 (#209)][i209] dựng lại seed theo cấu trúc và kết quả mong đợi của bảng test case, dùng bản mẫu làm tham chiếu | Spec chỉ tóm tắt dữ liệu seed qua test case; số liệu đầy đủ nằm trong repo bản mẫu ([E10 (#207)][i207]) | [E10-02a (#210)][i210], [E10-02b (#211)][i211] (tổng 6 SWP) |
| A-53 | Danh sách metric ở [E10-19a (#243)][i243] suy từ các luồng nghiệp vụ của [E04 (#73)][i73]–[E08 (#160)][i160]; ngưỡng và kênh nhận chốt ở [E10-23 (#248)][i248] | NFR-OPS-01 chỉ nêu metrics, log, trace, alert, runbook chung chung; không có danh sách metric, ngưỡng cảnh báo hay kênh nhận ([E10 (#207)][i207]) | [E10-19a (#243)][i243], [E10-19b (#244)][i244] (tổng 5 SWP); làm rõ: [E10-23 (#248)][i248] |
| A-54 | [E10-21 (#246)][i246] lấy kết quả mong đợi của test case §8 làm tiêu chí chấp nhận ban đầu và liệt kê các điểm [Giả định Qnn] chờ xác nhận | Bộ thiết kế không có kế hoạch UAT hay tiêu chí chấp nhận của Khách hàng ([E10 (#207)][i207]) | [E10-21 (#246)][i246] (tổng 2 SWP) |
| A-55 | [E10-19 (#242)][i242] dùng dịch vụ quan sát có sẵn của nền tảng AWS trên hạ tầng [E01 (#1)][i1]; nếu cần dựng riêng thì bổ sung issue ở [E01 (#1)][i1] | Kiến trúc nêu metrics, trace, alert, runbook nhưng [E01 (#1)][i1] không có issue dựng hạ tầng thu thập metrics và cảnh báo ([E10 (#207)][i207]) | [E10-19 (#242)][i242] (tổng 5 SWP) |

## 3. Hướng đã chốt

Các chỗ LAB-4 để nhiều phương án hoặc chưa chọn. Hàng nào ghi "tạm" vẫn chờ Khách hàng xác nhận qua issue làm rõ nêu trong hàng đó.

| # | Vấn đề | Các phương án ở LAB-4 | Phương án chốt | Vì sao | Issue |
|---|---|---|---|---|---|
| H-01 | Lớp truy cập dữ liệu của bản thật ([E01 (#1)][i1]) | ADR-007 ghi "ví dụ ORM/query builder, chưa chọn" | Không ràng buộc ORM: [E01-04a (#11)][i11] chọn một thư viện truy vấn PostgreSQL hợp với TypeScript và SQL thuần, ghi lý do trong một ADR ngắn; hàm thuần ở `src/lib/rules/*` không phụ thuộc lớp này | Quyết định chỉ ảnh hưởng một lớp mỏng nhờ quy tắc đã tách khỏi DB (ADR-002); chọn lúc làm [E01-04a (#11)][i11], khi có thể thử với SQL thật của dự án | [E01-04 (#10)][i10], [E01-05 (#13)][i13] (tổng 12 SWP) |
| H-02 | Nơi chạy ứng dụng trên AWS ([E01 (#1)][i1]) | ADR-007 và architecture.md §6 ghi "container hoặc dịch vụ ứng dụng, chưa chốt" | Dịch vụ chạy container managed ở ap-northeast-1 (ví dụ dịch vụ container serverless của AWS); [E01-02a (#6)][i6] ghi lựa chọn cuối | Kiến trúc là một ứng dụng Next.js duy nhất (ADR-001), nên một dịch vụ container managed là đủ và giảm việc vận hành. Nếu Khách hàng trả lời Q06 khác tiền đề, ADR-007 phải xét lại | [E01-02a (#6)][i6], [E01-03 (#9)][i9] (tổng 5 SWP) |
| H-03 | Phạm vi chuỗi hash của audit_events ([E02 (#20)][i20]) | data-model-target §4.8 chỉ ghi "hash chuỗi [Suy luận]", không nói phạm vi: toàn bảng hoặc theo nhóm | Chuỗi hash tính theo từng cặp (`entity`, `entity_id`) | Chuỗi toàn bảng buộc mọi lần ghi audit xếp hàng tuần tự, kéo giảm thông lượng; cặp (entity, entity_id) đã có trong prototype nên tránh được khóa toàn cục. Đổi phạm vi sau này chỉ cần sửa trigger | [E02-12a (#46)][i46] (tổng 5 SWP) |
| H-04 | Nguồn vai trò của người dùng ([E03 (#49)][i49]) | ADR-006 (Quyết định 5) chưa chốt: ánh xạ từ nhóm của IdP hoặc từ bảng người dùng nội bộ | Bảng nội bộ `user_roles` là nguồn sự thật; IdP chỉ xác thực danh tính, hệ thống không đọc nhóm của IdP | ADR-006 yêu cầu audit được "ai có quyền gì lúc nào"; chỉ dữ liệu nội bộ có lịch sử đầy đủ cho việc đó | [E03-01a (#51)][i51], [E03-02b (#55)][i55], [E03-04a (#60)][i60] (tổng 9 SWP) |
| H-05 | Số lượng khi 廃棄 một lô ([E05 (#88)][i88]) | SCR-03-06 hiểu 廃棄 là số lượng đã duyệt hủy nhưng không nói hủy từng phần hay cả lô; prototype đặt `qty_available` về 0 | Tạm hủy toàn bộ `qty_available` của lô; đề xuất mang số lượng đó, `lot_status_events.qty_delta` ghi số âm tương ứng; làm rõ ở [E05-07 (#103)][i103] | Khớp hành vi prototype và cách ghi `qty_delta` của mô hình đích; hủy từng phần cần thêm quy tắc về số lượng mà spec chưa mô tả | [E05-02a (#91)][i91], [E05-03b (#95)][i95] (tổng 10 SWP) |
| H-06 | Duyệt phân bổ lại sau giờ chốt đơn ([E06 (#104)][i104]) | Phiếu duyệt nói "duyệt phân bổ lại sau chốt", screen spec nói "duyệt rồi giải phóng + phân bổ lại"; đơn quay về OPEN hoặc ALLOCATION_RELEASED | Tạm duyệt ở bước giải phóng, đơn sang ALLOCATION_RELEASED, R-PLN chạy lại 引当実行 từ trạng thái đó; làm rõ ở [E06-13 (#131)][i131] | Tách rõ hai việc (giải phóng cần duyệt, phân bổ lại là thao tác thường) để mỗi bước có một trạng thái đơn xác định | [E06-10 (#122)][i122], [E06-12b (#130)][i130] (tổng 11 SWP) |
| H-07 | Version hợp đồng dùng khi phân bổ ([E06 (#104)][i104]) | `agreement_versions` có nhiều version theo thời gian; spec không nói chọn tại thời điểm đặt đơn, lúc phân bổ hay theo 納品日 | Dùng version ACTIVE có hiệu lực tại thời điểm chạy 引当実行 (và lúc xem trước), ghi `version_no` vào `decision` | Kết quả phân bổ do server tính lại tại lúc thực thi (ADR-004), nên version đúng là version đang hiệu lực lúc đó; ghi vào `decision` để truy vết được sau này | [E06-07a (#116)][i116], [E06-08 (#118)][i118], [E06-09a (#120)][i120] (tổng 11 SWP) |
| H-08 | Alarm đã có khi file logger xuất lại ([E07 (#132)][i132]) | ADR-008 đề xuất ràng buộc duy nhất (`logger`, `first_at`) [Suy luận]; không nói xử lý khi một đợt vượt ngưỡng kéo dài thêm ở file xuất lại: bỏ qua hoặc cập nhật alarm cũ | Đã có alarm cùng (`logger`, `first_at`) thì bỏ qua đợt, không cập nhật alarm cũ; xác nhận ở [E07-20 (#159)][i159] | Alarm đã tồn tại có thể đã được review; không sửa nó là cách ít rủi ro nhất và không cần thêm quy tắc cập nhật. Đây là giả định chờ Khách hàng xác nhận | [E07-01 (#133)][i133], [E07-08 (#142)][i142] (tổng 4 SWP) |
| H-09 | Gom đợt vượt ngưỡng khi đổi hướng hoặc đổi version ([E07 (#132)][i132]) | business-rules §3 (peak) và GAP-20 không nói cách gom khi các lần đo liên tiếp vượt ngưỡng ở hai hướng, hoặc đợt vắt qua ngày hiệu lực của hai version chính sách | Đổi hướng vượt hoặc đổi version thì đóng đợt cũ và mở đợt mới, mỗi đợt một alarm | Mỗi alarm gắn đúng một ngưỡng và một version chính sách nên đánh giá và truy vết được; gộp xuyên hướng hoặc xuyên version làm mất căn cứ đó | [E07-04 (#136)][i136] (tổng 3 SWP) |

<!-- issue-links -->

[i1]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/1
[i4]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/4
[i6]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/6
[i7]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/7
[i9]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/9
[i10]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/10
[i11]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/11
[i13]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/13
[i20]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/20
[i21]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/21
[i22]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/22
[i23]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/23
[i24]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/24
[i26]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/26
[i27]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/27
[i28]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/28
[i30]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/30
[i31]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/31
[i32]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/32
[i35]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/35
[i39]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/39
[i40]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/40
[i41]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/41
[i42]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/42
[i43]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/43
[i44]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/44
[i45]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/45
[i46]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/46
[i47]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/47
[i48]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/48
[i49]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/49
[i51]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/51
[i52]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/52
[i55]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/55
[i57]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/57
[i58]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/58
[i60]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/60
[i61]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/61
[i65]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/65
[i66]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/66
[i67]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/67
[i68]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/68
[i69]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/69
[i70]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/70
[i71]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/71
[i72]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/72
[i73]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/73
[i75]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/75
[i76]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/76
[i77]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/77
[i78]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/78
[i79]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/79
[i80]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/80
[i82]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/82
[i84]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/84
[i85]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/85
[i86]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/86
[i87]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/87
[i88]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/88
[i89]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/89
[i90]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/90
[i91]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/91
[i93]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/93
[i94]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/94
[i95]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/95
[i98]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/98
[i99]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/99
[i103]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/103
[i104]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/104
[i106]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/106
[i108]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/108
[i110]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/110
[i111]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/111
[i113]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/113
[i114]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/114
[i116]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/116
[i118]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/118
[i120]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/120
[i122]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/122
[i124]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/124
[i127]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/127
[i130]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/130
[i131]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/131
[i132]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/132
[i133]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/133
[i134]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/134
[i135]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/135
[i136]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/136
[i138]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/138
[i141]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/141
[i142]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/142
[i143]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/143
[i144]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/144
[i152]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/152
[i154]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/154
[i155]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/155
[i158]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/158
[i159]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/159
[i160]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/160
[i164]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/164
[i165]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/165
[i166]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/166
[i169]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/169
[i170]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/170
[i172]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/172
[i173]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/173
[i174]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/174
[i175]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/175
[i176]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/176
[i177]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/177
[i181]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/181
[i183]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/183
[i185]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/185
[i187]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/187
[i191]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/191
[i192]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/192
[i193]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/193
[i194]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/194
[i196]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/196
[i197]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/197
[i199]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/199
[i200]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/200
[i203]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/203
[i204]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/204
[i205]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/205
[i206]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/206
[i207]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/207
[i209]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/209
[i210]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/210
[i211]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/211
[i214]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/214
[i234]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/234
[i240]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/240
[i242]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/242
[i243]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/243
[i244]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/244
[i246]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/246
[i247]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/247
[i248]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/248
