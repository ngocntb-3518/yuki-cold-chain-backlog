# Estimate - LAB-5 (Product B)

- Báo cáo chấm điểm của skill: [`swp-report/swp-report.html`](swp-report/swp-report.html)
- Công cụ chấm là skill tự viết cho bài lab này (`skills/swp-scoring`), không phải skill chuẩn của khóa.
- Dữ liệu nguồn: `backlog/scored.json`. Mọi con số dưới đây được tính lại từ file đó (và `backlog/sprint-plan.json` cho kế hoạch sprint), không nhập tay.
- Phạm vi: 186 mục lá (sub-issue và issue không có sub), 515 SWP, 3.090 giờ, 10 epic ([E01 (#1)][i1] đến [E10 (#207)][i207]).

## Mục lục

1. [Issue mẫu skill chọn để kiểm](#1-issue-mẫu-skill-chọn-để-kiểm)
2. [Cách quy ra giờ](#2-cách-quy-ra-giờ)
3. [Tổng theo epic](#3-tổng-theo-epic)
4. [So với estimate LAB-1](#4-so-với-estimate-lab-1)

## 1. Issue mẫu skill chọn để kiểm

Skill chọn có quy tắc (hàm `review_sample` trong `skills/swp-scoring/scripts/swp_model.py`): các mục có ràng buộc đặc thù của đề, các mục lớn nhất và các mục nằm sát ranh giới giữa hai mức SWP; tổng 14 mục. **Đã rà soát bởi AI; người làm chưa duyệt từng dòng.** Cột "Bạn chốt" là kết quả rà soát đó, dựa trên nội dung từng issue trong `backlog/`.

| Issue | Skill chấm (Scope × Complexity → SWP) | Bạn chốt | Lý do |
|---|---|---|---|
| [E06-09a (#120)][i120] | S2×C4 → 5 SWP | giữ (S2×C4 → 5 SWP) | Hàm CSDL giao dịch kèm khóa quyền gọi (GAP-02). Từng cân nhắc C5 vì rủi ro bảo mật, nhưng cơ chế đã rõ (kiểm lại bất biến trong giao dịch) và sub-issue không được quá 5 SWP; nếu nâng điểm thì phải tách tiếp. |
| [E06-11b (#127)][i127] | S3×C3 → 5 SWP | giữ (S3×C3 → 5 SWP) | Panel, banner theo trạng thái kế hoạch, bảng 7 cột; nhiều nhánh hiển thị chứ không phải logic mới. |
| [E08-12a (#180)][i180] | S2×C4 → 5 SWP | giữ (S2×C4 → 5 SWP) | Công bố có điều kiện chống đồng thời, audit nguyên tử, nhiều mã lỗi; sai là công bố tuyến vi phạm. |
| [E02-04 (#26)][i26] | S2×C3 → 3 SWP | giữ (S2×C3 → 3 SWP) | Một bảng, hơn mười tham số phải khớp từng số với quy định; nguồn rõ nên không cao hơn 3. |
| [E02-08 (#34)][i34] | S2×C3 → 3 SWP | giữ (S2×C3 → 3 SWP) | Từng cân nhắc C4 vì liên quan duyệt maker-checker; giữ 3 vì phần duyệt dùng cơ chế chung ở [E03-06 (#65)][i65], không tính lại ở đây. |
| [E04-01b (#76)][i76] | S2×C3 → 3 SWP | giữ (S2×C3 → 3 SWP) | Nhiều nhánh theo vùng nhiệt và loại SKU với ca biên đầu mút; ngưỡng phải đến từ version, không từ hằng số (BR-TEMP-01). |
| [E02-10a (#40)][i40] | S3×C3 → 5 SWP | giữ (S3×C3 → 5 SWP) | Đổi khóa của hai bảng đang dùng kèm chuyển dữ liệu và ràng buộc cờ kéo dài; dữ liệu hiện có chỉ là dữ liệu demo nên không nâng C. |
| [E02-12a (#46)][i46] | S3×C3 → 5 SWP | giữ (S3×C3 → 5 SWP) | Hash chuỗi theo cặp (entity, entity_id) là suy luận của spec, chịu ghi đồng thời; nâng C sẽ vượt trần sub-issue. |
| [E03-02a (#54)][i54] | S2×C4 → 5 SWP | giữ (S2×C4 → 5 SWP) | OIDC code + PKCE dùng thư viện chuẩn; điểm C4 vì nhiều ca biên bảo mật, không phải thuật toán mới. |
| [E03-03b (#58)][i58] | S2×C4 → 5 SWP | giữ (S2×C4 → 5 SWP) | MFA theo bảo đảm xác thực của IdP kèm ca đổi vai trò giữa phiên. |
| [E03-04b (#61)][i61] | S3×C3 → 5 SWP | giữ (S3×C3 → 5 SWP) | Áp quyền lên khoảng chục route handler hiện có với 10 vai trò, kèm bộ test chạy theo từng cặp (vai trò, endpoint) so với ma trận; nhiều nhánh nhưng nguồn rõ nên C3, không nâng vì đã ở trần sub-issue 5 SWP và test sinh từ ma trận chứ không viết tay từng ca. |
| [E06-04a (#111)][i111] | S1×C4 → 2 SWP | giữ (S1×C4 → 2 SWP) | Hàm thuần nhỏ nhưng nhiều ca biên (bằng nhau, chưa có lịch sử, khách khác). |
| [E08-03b (#165)][i165] | S2×C4 → 5 SWP | **S1×C4 → 2 SWP** | Hạ Scope 2→1: một hàm thuần ba biến trạng thái (7 ca test), khó ở ca biên chứ không rộng. Giữ C4 vì luật ghép từ Q&A chính thức, phải xác nhận ở [E08-19 (#191)][i191]; đây là chỗ prototype làm sai (GAP-05). |
| [E08-09 (#176)][i176] | S1×C4 → 2 SWP | giữ (S1×C4 → 2 SWP) | Hàm nhỏ; rủi ro nằm ở định nghĩa đầu vào ([E08-20 (#192)][i192]), không phải ở độ khó hàm. |

Ngoài 14 mục trên có một điều chỉnh ở đợt rà soát đầu: [E01-04a (#11)][i11] (pool kết nối, helper giao dịch) skill chấm ban đầu S3×C3 → 5 SWP, chốt **S3×C2 → 3 SWP**. Lý do hạ C: thư viện chuẩn lo pooling và giao dịch; phần việc là bọc đúng rollback và hết thời gian chờ, không có ca biên đặc thù; ADR-007 chưa chọn công nghệ chỉ là việc chọn thư viện. Điểm đã hạ này là giá trị hiện có trong `scored.json` (`S3×C2 → 3 SWP`), nên mục này không còn nằm trong danh sách mẫu ở trên. Đợt rà soát lần 2 (cuối phần 2) làm thêm một điều chỉnh ở [E08-03b (#165)][i165] (đã thể hiện trong bảng) và tách [E03-05b (#64)][i64].

## 2. Cách quy ra giờ

**Cách đã chọn.** Không ước trực tiếp ra giờ. Mỗi mục lá được chấm hai trục (Scope 1-5, Complexity 1-5), tích số tra bảng ra SWP (Story Work Point), rồi đổi SWP ra giờ bằng một hệ số cố định.

**Vì sao.** Cùng một thước cho mọi issue nên so sánh được giữa các epic; mỗi điểm số đều có lý do ghi kèm (trường `why_scope`, `why_complexity`) nên kiểm được; hệ số đổi giờ nằm ở một chỗ (`HOURS_PER_SWP` trong `swp_model.py`) nên hiệu chỉnh một lần là cả backlog cập nhật.

**Quy tắc áp dụng nhất quán.**

| Quy tắc | Nội dung |
|---|---|
| Đổi giờ | 1 SWP = 6 giờ làm thực của một dev, đã gồm test đơn vị và tự review; **chưa gồm** họp, review chéo, QA, quản lý. |
| Bảng quy đổi | Scope × Complexity → SWP: 1→1, 2→1, 3→2, 4→2, 5→3, 6→3, 8→5, 9→5, 10→8, 12→8, 15→13, 16→13, 20→21, 25→21 (chi tiết trong báo cáo HTML). |
| Trần | Issue tối đa 8 SWP, sub-issue tối đa 5 SWP; vượt trần thì phải tách. Từ 5 SWP trở lên skill nhắc nên tách sub-issue. |
| Issue cha | SWP và giờ của issue cha = tổng các sub-issue; mọi tổng toàn backlog chỉ cộng **mục lá** để không đếm đôi. |
| AI | Không giảm trừ vì dùng AI; hiệu quả (nếu có) sẽ thấy ở tốc độ thực tế các sprint, không trừ trước vào số ước. |
| Việc phát sinh | Việc ngoài spec tách thành issue riêng (ví dụ các issue làm rõ với Khách hàng), không nhét vào hệ số hay vào điểm của issue khác. |
| Hiệu chỉnh | Hệ số 6 giờ/SWP là giả định ban đầu; cần so với tốc độ thực tế sau vài sprint rồi điều chỉnh. |

### Đợt rà soát lần 2

Người làm giao AI rà lại 8 issue đại diện. Kết quả: **đổi 2, rút lại 1, giữ 5**. Đây vẫn là rà soát của chính AI đã chấm điểm, người làm chưa duyệt từng dòng.

| Issue | Trước → sau | Quyết định | Lý do |
|---|---|---|---|
| [E03-05b (#64)][i64] | gộp policy RLS và test ma trận, chấm S3×C3 → 5 SWP (ước 30 giờ) → [E03-05b (#64)][i64] chỉ còn policy RLS (S3×C3 → 5 SWP) và issue độc lập [E03-10 (#249)][i249] test ma trận vai trò × bảng (S2×C3 → 3 SWP, QA) | đổi (tách) | Gộp hai việc nên chỉ ước 30 giờ cho phần việc khoảng 48 giờ; sau khi tách tổng là 48 giờ (8 SWP) và phần test do QA làm. Lúc đầu tách thành sub-issue `E03-05c`, sau đổi thành issue độc lập [E03-10 (#249)][i249] để issue cha [E03-05 (#62)][i62] (8 SWP) không vượt trần 8 SWP. |
| [E04-04a (#82)][i82] | S2×C3 → 3 SWP (định nâng lên S3×C3 → 5 SWP, không áp dụng)  | rút lại | AI định nâng Scope 2→3 (ba thành phần: form theo lane, ô tải 1–5 ảnh, bố cục thiết bị dùng chung) nhưng sai: ô tải 1–5 ảnh đã nằm ở sub-issue [E04-04c (#84)][i84], nên nâng điểm là tính trùng. Giữ nguyên điểm của skill. |
| [E08-03b (#165)][i165] | S2×C4 → 5 SWP → S1×C4 → 2 SWP | đổi (hạ) | Một hàm thuần, khó ở ca biên chứ không rộng; giữ C4 vì luật ghép phải xác nhận ở [E08-19 (#191)][i191]. |
| [E03-02a (#54)][i54] | S2×C4 → 5 SWP | giữ | OIDC code + PKCE dùng thư viện chuẩn; C4 vì nhiều ca biên bảo mật (nonce, state, lệch đồng hồ, token hết hạn). |
| [E06-09a (#120)][i120] | S2×C4 → 5 SWP | giữ | Vẫn bị trần 5 SWP của sub-issue chặn: nếu chấm C5 thì vượt trần và phải tách tiếp; cơ chế đã rõ nên giữ C4. Điểm này có thể thấp hơn rủi ro thật. |
| [E05-02a (#91)][i91] | S2×C4 → 5 SWP | giữ | Một hàm giao dịch DB kèm ràng buộc là một đơn vị trọn vẹn; khó ở đồng thời và bất biến lịch sử. |
| [E06-11b (#127)][i127] | S3×C3 → 5 SWP | giữ | Nhiều nhánh hiển thị theo trạng thái kế hoạch, loại hạn và loại hợp đồng; không phải logic mới. |
| [E02-12a (#46)][i46] | S3×C3 → 5 SWP | giữ | Ba thành phần (bảng, trigger hash, helper ghi) và hash chuỗi chịu ghi đồng thời. |

**Rút lại một nhận xét ban đầu.** Lần rà soát đầu từng nhận xét rằng [E02-12a (#46)][i46] gộp hai việc. Nhận xét đó sai: [E02-12a (#46)][i46] (audit_events) và [E02-12b (#47)][i47] (idempotency_keys, middleware) đã tách sẵn thành hai sub-issue, nên không đổi gì.

### Giới hạn của lần rà soát

- Rà soát do chính AI đã chấm điểm thực hiện, không phải người thứ hai; chưa có kiểm độc lập. Đợt 1 đổi [E01-04a (#11)][i11] (hạ từ 5 xuống 3 SWP); đợt 2 xem 8 issue, đổi 2, rút lại 1, giữ 5. Hai đợt chỉ xem một phần nhỏ của 186 mục lá.
- Trần 5 SWP của sub-issue kéo điểm xuống: [E06-09a (#120)][i120] từng cân nhắc C5 nhưng giữ C4 vì nâng điểm thì vượt trần và phải tách tiếp; nghĩa là điểm cao nhất có thể bị cắt bớt thay vì phản ánh rủi ro.
- Phân bố điểm lệch về giữa: 94/186 mục lá (51%) ở S2×C3, chỉ 1 mục lá có C=5. Điểm ít phân hóa nên số tổng ít nhạy với từng mục sai.
- Cần hiệu chỉnh bằng số liệu thật (tốc độ, giờ thực tế) sau vài sprint rồi mới dùng số này để cam kết.

## 3. Tổng theo epic

| Epic | Số issue | Tổng SWP | Tổng giờ | Ghi chú |
|---|---|---|---|---|
| [E01 (#1)][i1] Nền tảng và triển khai | 7 (+11 sub) | 38 | 228 | Hạ tầng AWS vùng Tokyo, pipeline, lớp truy cập PostgreSQL thay `supabase-js`; nền cho mọi epic khác, đặt ở đầu kế hoạch. |
| [E02 (#20)][i20] Dữ liệu và master có version | 13 (+15 sub) | 60 | 360 | Mang cả ba ràng buộc của đề trong các bảng version: **giờ lái xe tải 2024** (6 mục lá), ngưỡng 3 dải nhiệt có version (2), `消費期限/賞味期限` và `日付逆転` (3). Phụ thuộc Khách hàng chốt ngưỡng ở [E02-13 (#48)][i48]. |
| [E03 (#49)][i49] Đăng nhập, phân quyền, luồng duyệt | 10 (+14 sub) | 62 | 372 | Phụ thuộc IdP và MFA của Khách hàng ([E03-02 (#53)][i53], [E03-03 (#56)][i56]); nhiều epic khác phụ thuộc epic này. Gồm [E03-10 (#249)][i249] (test ma trận RLS, QA), tách từ [E03-05b (#64)][i64]. |
| [E04 (#73)][i73] Nhập hàng và kiểm hàng | 7 (+7 sub) | 30 | 180 | Mang ràng buộc ngưỡng 3 dải nhiệt có version (6 mục lá). Một số giá trị chờ Khách hàng ở [E04-07 (#87)][i87]. |
| [E05 (#88)][i88] Tồn kho và trạng thái lô | 7 (+8 sub) | 34 | 204 | Chỉ phủ màn SCR-03-06 (đổi trạng thái lô); 2 mục lá chịu ràng buộc `消費期限/賞味期限` và `日付逆転` (đổi trạng thái lô ảnh hưởng phân bổ). Điểm mở ở [E05-07 (#103)][i103]. |
| [E06 (#104)][i104] Phân bổ và quy tắc hạn dùng | 13 (+14 sub) | 57 | 342 | Mang ràng buộc `消費期限/賞味期限` và `日付逆転` (11 mục lá) và ngưỡng 3 dải nhiệt có version (1 mục lá); epic có nhiều hàm quy tắc nhất. Chờ Khách hàng chốt ở [E06-13 (#131)][i131]. |
| [E07 (#132)][i132] Giám sát nhiệt và cảnh báo HACCP | 20 (+7 sub) | 60 | 360 | Mang ràng buộc ngưỡng 3 dải nhiệt có version (3 mục lá). Giá trị mặc định chờ Khách hàng ở [E07-20 (#159)][i159]. |
| [E08 (#160)][i160] Lập tuyến và giới hạn giờ lái xe tải 2024 | 20 (+12 sub) | 69 | 414 | Epic mang **giờ lái xe tải 2024** lớn nhất (27 mục lá, từng nhóm giới hạn tách riêng). Phụ thuộc dữ liệu chấm công của Khách hàng ([E08-20 (#192)][i192]) và xác nhận luật ([E08-19 (#191)][i191]). |
| [E09 (#193)][i193] Truy xuất nguồn gốc | 6 (+7 sub) | 24 | 144 | Chỉ phủ màn SCR-09-01 (tra cứu truy xuất). Vai trò xem nhà cung cấp chờ Khách hàng ở [E09-06 (#206)][i206]. |
| [E10 (#207)][i207] Kiểm thử, chất lượng và vận hành | 23 (+18 sub) | 81 | 486 | Epic lớn nhất; chủ yếu việc của QA (E2E cho 8 màn lõi, đồng thời, NFR). 8 mục lá gắn ràng buộc của đề (4 ngưỡng nhiệt, 2 hạn dùng, 2 giờ lái). Số đo NFR chờ Khách hàng ở [E10-23 (#248)][i248]. |
| **Tổng** | **126 (+113 sub)** | **515** | **3.090** | 186 mục lá = 73 issue không có sub + 113 sub-issue |

Giờ theo vai trò (giả định vai trò mỗi mục lá trong backlog): BE 1.434 giờ, DB 618 giờ, FE 420 giờ, QA 390 giờ, DevOps 162 giờ, BA 66 giờ.

## 4. So với estimate LAB-1

Số LAB-1 là **người-ngày thực hiện, cơ sở, chưa trừ giảm do AI** (gói LAB-1, WBS 3 = 623 người-ngày cho FN-01 đến FN-12); đổi ra giờ bằng ×8 để so. Số LAB-5 là giờ của epic (hoặc nhóm issue) trong bảng trên. Không ép số cho khớp: chênh lớn được giải thích bên dưới.

| Phần | LAB-1 (cơ sở) | LAB-5 | Chênh (LAB-5 − LAB-1) | Vì sao |
|---|---|---|---|---|
| FN-01 Master/chính sách có version ↔ [E02 (#20)][i20] | 54 người-ngày = 432 giờ | 360 giờ | −72 (−17%) | LAB-5 tách hàm DB/migration và test đơn vị thành mục riêng, nhưng chỉ dựng master và bảng version cần cho 8 màn lõi (nhiệt, giờ lái, maker-checker); bảng xe và lịch sử đổi mã khách (F01-05, một phần F01-02) chưa có thiết kế chi tiết nên chưa vào. Thay đổi và giả định trong PREMISE.md: sửa thiết kế S-01, S-02, S-03, S-04, S-07, S-08 (+4 hàng khác); hướng đã chốt H-03; giả định A-03, A-04, A-05, A-06, A-07, A-08 (+5 hàng khác). |
| FN-02 Nhập/kiểm hàng ↔ [E04 (#73)][i73] | 31 người-ngày = 248 giờ | 180 giờ | −68 (−27%) | Backlog chỉ dựng màn kiểm hàng nhập SCR-02-02 và luồng đi kèm; hẹn nhập, chênh lệch số lượng, ticket dải tạm (F02-01, F02-03, F02-06) chưa vào. Thay đổi và giả định trong PREMISE.md: sửa thiết kế S-07, S-08, S-09, S-10, S-11; giả định A-16, A-17, A-18, A-19. |
| FN-03 Tồn kho 3 dải nhiệt ↔ [E05 (#88)][i88] | 44 người-ngày = 352 giờ | 204 giờ | −148 (−42%) | LAB-5 chỉ phủ màn SCR-03-06 trong 7 màn của FN-03; chênh không tỉ lệ với số màn vì [E05 (#88)][i88] gồm cả lớp DB, API, quy tắc và test của luồng đổi trạng thái lô, và LAB-1 tính thô theo nhóm chức năng. Thay đổi và giả định trong PREMISE.md: sửa thiết kế S-06, S-12; hướng đã chốt H-05; giả định A-06, A-20, A-21, A-22, A-23, A-24. |
| FN-04 Hạn dùng & phân bổ ↔ [E06 (#104)][i104] + [E01-07 (#17)][i17] | 55 người-ngày = 440 giờ | 378 giờ | −62 (−14%) | Gồm [E01-07 (#17)][i17] (viết lại hàm DB phân bổ khỏi `auth.uid()` của Supabase, 36 giờ) vì đó là phần của FN-04. Chênh nhỏ nhất trong nhóm chức năng: phần quy tắc hạn dùng được chi tiết hóa tới từng hàm thuần và test. Thay đổi và giả định trong PREMISE.md: sửa thiết kế S-13, S-14, S-15; hướng đã chốt H-06, H-07; giả định A-25, A-26, A-27, A-28, A-29. |
| FN-05 Đơn hàng & xuất hàng | 33 người-ngày = 264 giờ | 0 giờ | −264 (−100%) | Chưa break: ngoài phạm vi thiết kế chi tiết LAB-4 (backlog chỉ phủ 8 màn lõi trong 55 màn). Không phải tiết kiệm. |
| FN-06 Giao hàng, POD, khiếu nại | 49 người-ngày = 392 giờ | 0 giờ | −392 (−100%) | Chưa break, cùng lý do FN-05 (cần thiết bị tài xế, chưa có spec màn). |
| FN-07 Lập tuyến & giờ ràng buộc ↔ [E08 (#160)][i160] | 70 người-ngày = 560 giờ | 414 giờ | −146 (−26%) | LAB-5 break rất chi tiết từng giới hạn giờ lái 2024 nhưng chỉ dựng kiểm tra và công bố tuyến (SCR-07-02, SCR-07-03); không có F07-01/03/05 (tạo tuyến từ đơn, chèn nghỉ tự động, lịch trình). Thay đổi và giả định trong PREMISE.md: sửa thiết kế S-02, S-03, S-17; giả định A-03, A-07, A-33, A-34, A-35, A-36 (+8 hàng khác). |
| FN-08 Giám sát nhiệt & HACCP ↔ [E07 (#132)][i132] | 68 người-ngày = 544 giờ | 360 giờ | −184 (−34%) | Chỉ phủ nhập logger CSV và hàng đợi alarm (SCR-08-01, SCR-08-02); hồ sơ HACCP đầy đủ, vệ sinh, review ngày/tháng (F08-05…07) chưa vào. Thay đổi và giả định trong PREMISE.md: sửa thiết kế S-13, S-16; hướng đã chốt H-08, H-09; giả định A-02, A-24, A-30, A-31, A-32. |
| FN-09 Truy xuất & thu hồi ↔ [E09 (#193)][i193] | 42 người-ngày = 336 giờ | 144 giờ | −192 (−57%) | Chỉ phủ SCR-09-01 (tra cứu truy xuất); lane gạo/bò dạng có cấu trúc và thông báo thu hồi (F09-01…03, F09-06) chưa vào. Chênh lớn nhất tính theo phần trăm: phạm vi hẹp nhất. Thay đổi và giả định trong PREMISE.md: sửa thiết kế S-09, S-18, S-19; giả định A-45, A-46, A-47, A-48. |
| FN-10 Báo cáo, KPI, audit | 53 người-ngày = 424 giờ | 0 giờ | −424 (−100%) | Chưa break: chỉ đọc, không có màn trong 8 màn lõi. Không phải tiết kiệm. |
| FN-11 Nền tảng chung ↔ [E03 (#49)][i49] + [E01-04 (#10)][i10]…06` | 85 người-ngày = 680 giờ | 462 giờ | −218 (−32%) | [E03 (#49)][i49] (xác thực OIDC, MFA, ma trận quyền, maker-checker) cộng nền ứng dụng của [E01 (#1)][i1] (lớp truy cập dữ liệu, chuyển handler, khung API: 90 giờ). Phiên thiết bị, thông báo, tích hợp ERP/IdP đầy đủ của FN-11 chưa vào. Thay đổi và giả định trong PREMISE.md: sửa thiết kế S-04, S-05, S-06, S-12, S-14; hướng đã chốt H-04; giả định A-10, A-11, A-12, A-13, A-14, A-15. |
| FN-12 Tích hợp hệ thống ngoài | 39 người-ngày = 312 giờ | 0 giờ | −312 (−100%) | Chưa break: ERP, bản đồ, mail, lưu trữ nằm ngoài 8 màn lõi (chỉ IdP có trong [E03 (#49)][i49], tính ở FN-11). |
| WBS 6 Môi trường, CI/CD, giám sát ↔ [E01-01 (#2)][i2]…03` + [E10-01 (#208)][i208], 18-20` | 30 người-ngày = 240 giờ | 174 giờ | −66 (−28%) | Hạ tầng AWS Tokyo bằng IaC, pipeline, quality gate, log có cấu trúc, metrics, runbook. Thay đổi và giả định trong PREMISE.md: hướng đã chốt H-01, H-02; giả định A-01, A-02, A-55. |
| WBS 5 Kiểm thử phi chức năng ↔ [E10-12 (#231)][i231]…17` | 40 người-ngày = 320 giờ | 132 giờ | −188 (−59%) | LAB-5 chỉ kiểm đồng thời, hiệu năng cơ sở (chưa đặt ngưỡng đạt vì số đo NFR chờ Khách hàng ở [E10-23 (#248)][i248]), audit, bảo mật trong CI, JST, trợ năng trên 8 màn lõi; chưa có diễn tập phục hồi (chưa có số đo NFR-AVL/BCP) và chưa có kiểm thâm nhập bởi bên thứ ba (`not_covered` của [E10 (#207)][i207]). |
| WBS 4 Kết hợp & hệ thống test ↔ [E10-02 (#209)][i209]…11`, [E10-22 (#247)][i247] | 186,9 người-ngày = 1.495 giờ | 264 giờ | −1.231 (−82%) | LAB-5 chỉ gồm E2E cho 8 màn lõi, dữ liệu thử, kiểm phân quyền và truy vết test case; LAB-1 kết hợp/hệ thống cho toàn bộ 13 nhóm chức năng và nhiều màn hơn. Chênh lớn vì phạm vi, không phải vì LAB-5 ước thấp từng việc. |
| Chuẩn bị UAT và chốt số đo NFR ([E10-21 (#246)][i246], [E10-23 (#248)][i248]) | không có dòng riêng trong số LAB-1 đã dùng | 18 giờ | - | Việc BA, không thuộc WBS 3-6 ở trên; tính vào tổng LAB-5. |
| **Tổng (FN-01…12 + WBS 4, 5, 6 so với toàn LAB-5)** | 879,9 người-ngày = 7.039 giờ | 3.090 giờ | −3.949 (−56%) | LAB-5 bằng 44% của LAB-1 cơ sở trên cùng phạm vi tính; phần lớn chênh là phạm vi (8 màn lõi/55 màn, 5 nhóm FN chưa break), phần còn lại là đơn vị giờ và việc chưa tính (họp, review chéo, QA, quản lý). |

### So trên cùng phạm vi feature

Bảng trên so cả nhóm chức năng LAB-1 với phần LAB-5 đã break nên gần như mọi dòng âm. Bảng này chỉ lấy **các feature mà LAB-4 có thiết kế chi tiết** (bảng 機能別工数 trong gói LAB-1: người-ngày cơ sở từng feature) và so với giờ LAB-5 của epic tương ứng. **Việc gán feature cho epic là do người làm tự đặt, đang chờ xác nhận.**

| Epic | Feature LAB-1 (người-ngày cơ sở) | LAB-1 (giờ) | LAB-5 epic (giờ) | Chênh (LAB-5 − LAB-1) | Vì sao |
|---|---|---|---|---|---|
| [E04 (#73)][i73] | F02-02, F02-04, F02-05 = 19 người-ngày | 152 | 180 | +28 (+18%) | LAB-5 chia nhỏ thành hàm quy tắc kiểm hàng, API xác nhận một giao dịch có thử lại không trùng, tải ảnh kèm hash, ô quét GS1-128, API đọc master và màn thiết bị dùng chung; LAB-1 tính ba feature theo cỡ màn, quy tắc và cách ly. Chênh dương vừa phải. |
| [E05 (#88)][i88] | F03-06 = 6 người-ngày | 48 | 204 | +156 (+325%) | LAB-1 chỉ tính F03-06 là một màn 6 người-ngày; LAB-5 gồm hàm quy tắc chuyển trạng thái, chuyển trạng thái không cần duyệt, luồng duyệt 廃棄/gỡ cách ly mức cao (maker-checker, audit nguyên tử, hàm DB), API đọc theo trạng thái và màn chi tiết lô, kèm test đơn vị. Thiết kế LAB-4 (SCR-03-06 và ma trận quyền) chi tiết hơn mức LAB-1 giả định cho feature này. Đây là chênh dương lớn nhất; có thể LAB-1 đã đánh giá thấp hoặc LAB-5 đã tách quá chi tiết - chưa phân định được khi chưa có số đo thật. |
| [E06 (#104)][i104] | F04-01…F04-08 = 49 người-ngày | 392 | 342 | −50 (−13%) | Chênh âm nhỏ, cùng bậc độ lớn: hai bên đều tính các hàm quy tắc hạn dùng và phân bổ có đồng thời. LAB-5 không dựng đường đưa đơn 業務レビュー保留 trở lại (chưa có spec SCR-04-02) nên nhẹ hơn. |
| [E07 (#132)][i132] | F08-01, F08-02, F08-03 = 30 người-ngày | 240 | 360 | +120 (+50%) | [E07 (#132)][i132] còn gồm ca sai lệch ([E07-17 (#154)][i154]…[E07-19 (#156)][i156]: 78 giờ), tương ứng F08-04 mà bảng này không lấy; trừ phần đó thì LAB-5 còn 282 giờ so với 240 giờ của LAB-1. Phần còn lại cao hơn vì LAB-5 tách nhập logger (chống nhập trùng, SHA-256, kho đối tượng khóa), đánh giá nhiệt theo version chính sách và hàng đợi alarm 15 phút thành nhiều issue có test. |
| [E08 (#160)][i160] | F07-02, F07-04 = 38 người-ngày | 304 | 414 | +110 (+36%) | LAB-4 chi tiết hơn LAB-1: mỗi giới hạn giờ lái 2024 có hàm riêng và test biên, thêm dịch vụ gom giờ theo ngày/tháng/năm/14 ngày từ lịch sử thực tế, API ghi giờ thực tế, cờ 延長条件 duyệt maker-checker, công bố tuyến chống đồng thời và sửa sau công bố. LAB-1 gộp phần lớn vào F07-02 (32 người-ngày). |
| [E09 (#193)][i193] | F09-04 = 12 người-ngày | 96 | 144 | +48 (+50%) | LAB-5 gồm API tra cứu 5 loại khóa, upstream và điểm đứt liên kết, chỉ mục tìm kiếm và màn; một phần ([E09-02 (#195)][i195], [E09-03 (#198)][i198]) có thể trùm F09-01…03 (lane gạo/bò, liên kết lô nội bộ) mà bảng này không lấy, nên chênh dương bị phóng đại. |
| **Tổng 6 epic** | 154 người-ngày | 1.232 | 1.644 | +412 (+33%) | LAB-5 cao hơn LAB-1 khi chỉ tính feature đã có thiết kế chi tiết (khác với bảng trên, nơi LAB-5 chỉ bằng 44%). Chênh dương nằm ở 5/6 epic; chưa đủ dữ liệu để nói bên nào đúng hơn. |

Không ép số cho khớp. LAB-1 là số cơ sở theo cỡ feature; LAB-5 là cộng từ từng issue có test đơn vị và hàm DB/migration tách riêng, nên trên các feature đã có thiết kế chi tiết LAB-5 có thể cao hơn. Nơi chênh dương lớn cần hiệu chỉnh sau vài sprint thật.

Ghi chú:

- `FN-13` (migration dữ liệu, 46 người-ngày) nằm ở WBS 8 của LAB-1, không thuộc 623 người-ngày của WBS 3, và không có mục tương ứng trong LAB-5 nên không đưa vào bảng.
- LAB-1 ghi thêm giảm trừ AI (WBS 3: 623 → 498,4 người-ngày) và quản lý dự án 15%; bảng này so với số cơ sở, trước giảm trừ. LAB-5 không áp giảm trừ AI (phần 2) và chưa tính họp, review chéo, QA, quản lý.
- Khác đơn vị: LAB-5 tính 1 SWP = 6 giờ làm thực, LAB-1 đổi 1 người-ngày = 8 giờ; nếu đổi LAB-1 theo 6 giờ/người-ngày thì mọi số LAB-1 thấp hơn 25%.
- Các dòng ánh xạ là ánh xạ gợi ý giữa nhóm chức năng LAB-1 và epic LAB-5; một số issue chung (ví dụ [E01-07 (#17)][i17]) được xếp vào nhóm gần nhất và đã ghi rõ trong cột đầu.
- Nhãn `S-xx`, `A-xx`, `H-xx` trỏ tới hàng trong [`PREMISE.md`](PREMISE.md) (spec đã sửa, giả định bổ sung, hướng đã chốt).

<!-- issue-links -->

[i1]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/1
[i2]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/2
[i10]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/10
[i11]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/11
[i17]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/17
[i20]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/20
[i26]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/26
[i34]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/34
[i40]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/40
[i46]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/46
[i47]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/47
[i48]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/48
[i49]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/49
[i53]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/53
[i54]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/54
[i56]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/56
[i58]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/58
[i61]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/61
[i62]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/62
[i64]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/64
[i65]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/65
[i73]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/73
[i76]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/76
[i82]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/82
[i84]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/84
[i87]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/87
[i88]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/88
[i91]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/91
[i103]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/103
[i104]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/104
[i111]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/111
[i120]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/120
[i127]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/127
[i131]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/131
[i132]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/132
[i154]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/154
[i156]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/156
[i159]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/159
[i160]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/160
[i165]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/165
[i176]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/176
[i180]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/180
[i191]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/191
[i192]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/192
[i193]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/193
[i195]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/195
[i198]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/198
[i206]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/206
[i207]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/207
[i208]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/208
[i209]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/209
[i231]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/231
[i246]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/246
[i247]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/247
[i248]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/248
[i249]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/249
