# Backlog Product B — hệ thống quản lý chuỗi kho lạnh thực phẩm (LAB-5)

**Dự án:** backlog và kế hoạch sprint của hệ thống quản lý chuỗi kho lạnh thực phẩm · **Mã học viên:** B123518 · **Đề:** Product B (chuỗi kho lạnh thực phẩm)

## Tổng quan

- **Nguồn:** backlog được break từ bộ thiết kế LAB-4 nộp ngày 01/12/2026.
- **PREMISE.md có thay đổi so với LAB-4:** có, gồm 19 chỗ sửa/thêm spec, 55 giả định bổ sung và 9 hướng đã chốt (xem [PREMISE.md](PREMISE.md)).
- **Quy mô:** 10 epic, 126 issue, 113 sub-issue (186 mục lá), 515 SWP, 3090 giờ ước lượng (1 SWP = 6 giờ).
- **Sprint giả lập đã chạy:** Sprint 1 (2026-12-07 đến 2026-12-18), báo cáo ở cuối ngày thứ 8. Kế hoạch có 12 sprint; đội, tốc độ và trạng thái là giả định, không phải tiến độ thật.
- **Skill chấm SWP:** do người làm tự viết (`skills/swp-scoring`), không phải skill chuẩn của khóa học.

## Link

| Mục | Đường dẫn |
|---|---|
| Repo | https://github.com/ngocntb-3518/yuki-cold-chain-backlog |
| GitHub Project | https://github.com/users/ngocntb-3518/projects/2 |
| Báo cáo HTML của skill chấm SWP (trang web) | https://ngocntb-3518.github.io/yuki-cold-chain-backlog/swp-report/swp-report.html |
| Báo cáo HTML trong repo (mã nguồn) | [swp-report/swp-report.html](swp-report/swp-report.html) |

**Kiểm tra truy cập công khai:** Ngày 02/12/2026, sau khi đồng bộ lại đợt rà soát lần 2, đã mở thử repo, README, một issue (#249), GitHub Project, trang báo cáo HTML (GitHub Pages, đã dựng lại từ commit mới nhất) và ảnh burndown bằng yêu cầu HTTP không kèm thông tin đăng nhập; cả sáu đường dẫn đều trả về 200 (trang README lần đầu báo 503 thoáng qua, thử lại được 200), và API công khai báo repo ở chế độ public với 249 issue. Đây là kiểm tra tương đương cửa sổ ẩn danh, chưa dùng cửa sổ ẩn danh của trình duyệt.

## Cấu trúc repo

| File/thư mục | Nội dung |
|---|---|
| `README.md` | Tài liệu này |
| `PREMISE.md` | Chỗ backlog khác bản LAB-4: spec sửa/thêm, giả định bổ sung, hướng đã chốt |
| `task-breakdown.md` | Nguyên tắc chia task, spec → issue, hạng mục chịu ràng buộc đặc thù, chỗ hở của spec |
| `estimate.md` | Kiểm các issue skill chọn, cách quy ra giờ, tổng theo epic, so với estimate LAB-1 |
| `progress-report.md` | Báo cáo tiến độ mẫu (giả lập) cho Sprint 1: trạng thái, burndown, rủi ro trễ |
| `AI-report.md` | Cách dùng AI: skill, prompt, cách review, vấn đề phát hiện, tự đánh giá |
| `swp-report/` | Báo cáo HTML của skill chấm SWP (`swp-report.html`) |
| `skills/` | Skill `swp-scoring` (tự viết): thang Scope × Complexity, script chấm, test |
| `backlog/` | Dữ liệu backlog: `E01.json`…`E10.json`, kết quả chấm `scored.json`, kế hoạch sprint `sprint-plan.json`, ánh xạ GitHub |
| `progress/` | Hình burndown của Sprint 1 (`burndown-sprint-1.svg`) |
| `tools/` | Lập kế hoạch sprint, vẽ burndown, tạo README, đồng bộ lên GitHub (`github-sync/`) |

## Spec → epic

Bảng này nối từng file spec của LAB-4 với epic trên Project. Chi tiết issue và phần spec chưa thành issue nằm ở [task-breakdown.md](task-breakdown.md) mục 2.

| Spec (file LAB-4) | Epic trên Project | Ghi chú (ràng buộc đặc thù) |
|---|---|---|
| `PREMISE.md` (của LAB-4) | [#1 — Nền tảng và triển khai](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/1); [#20 — Dữ liệu và master có version](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/20); [#49 — Đăng nhập, phân quyền, luồng duyệt](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/49); [#132 — Giám sát nhiệt và cảnh báo HACCP](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/132); [#160 — Lập tuyến và giới hạn giờ lái xe tải 2024](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/160); [#207 — Kiểm thử, chất lượng và vận hành](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/207) |  |
| `adr/ADR-001-stack-nextjs-postgresql.md` | [#1 — Nền tảng và triển khai](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/1) |  |
| `adr/ADR-002-pure-function-rules.md` | [#1 — Nền tảng và triển khai](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/1); [#104 — Phân bổ và quy tắc hạn dùng](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/104); [#160 — Lập tuyến và giới hạn giờ lái xe tải 2024](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/160); [#207 — Kiểm thử, chất lượng và vận hành](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/207) |  |
| `adr/ADR-003-versioned-thresholds-as-data.md` | [#20 — Dữ liệu và master có version](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/20); [#49 — Đăng nhập, phân quyền, luồng duyệt](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/49); [#132 — Giám sát nhiệt và cảnh báo HACCP](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/132); [#160 — Lập tuyến và giới hạn giờ lái xe tải 2024](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/160) | ngưỡng 3 dải nhiệt có version; giờ lái xe tải 2024 |
| `adr/ADR-004-atomic-allocation-server-recompute.md` | [#1 — Nền tảng và triển khai](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/1); [#104 — Phân bổ và quy tắc hạn dùng](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/104); [#207 — Kiểm thử, chất lượng và vận hành](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/207) |  |
| `adr/ADR-005-append-only-history-reversal-entries.md` | [#20 — Dữ liệu và master có version](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/20); [#88 — Tồn kho và trạng thái lô](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/88); [#207 — Kiểm thử, chất lượng và vận hành](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/207) |  |
| `adr/ADR-006-rbac-maker-checker.md` | [#49 — Đăng nhập, phân quyền, luồng duyệt](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/49) |  |
| `adr/ADR-007-hosting-prototype-vs-aws-tokyo.md` | [#1 — Nền tảng và triển khai](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/1); [#49 — Đăng nhập, phân quyền, luồng duyệt](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/49) |  |
| `adr/ADR-008-logger-csv-import-hash-dedup.md` | [#20 — Dữ liệu và master có version](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/20); [#132 — Giám sát nhiệt và cảnh báo HACCP](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/132); [#207 — Kiểm thử, chất lượng và vận hành](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/207) |  |
| `adr/README.md` | — (chưa thành issue; xem task-breakdown.md mục 2.1) |  |
| `architecture/architecture.md` | [#1 — Nền tảng và triển khai](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/1); [#49 — Đăng nhập, phân quyền, luồng duyệt](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/49); [#132 — Giám sát nhiệt và cảnh báo HACCP](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/132); [#160 — Lập tuyến và giới hạn giờ lái xe tải 2024](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/160); [#207 — Kiểm thử, chất lượng và vận hành](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/207) |  |
| `database/data-model-as-built.md` | [#1 — Nền tảng và triển khai](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/1); [#20 — Dữ liệu và master có version](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/20) |  |
| `database/data-model-target.md` | [#1 — Nền tảng và triển khai](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/1); [#20 — Dữ liệu và master có version](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/20); [#49 — Đăng nhập, phân quyền, luồng duyệt](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/49); [#73 — Nhập hàng và kiểm hàng](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/73); [#88 — Tồn kho và trạng thái lô](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/88); [#104 — Phân bổ và quy tắc hạn dùng](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/104); [#132 — Giám sát nhiệt và cảnh báo HACCP](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/132); [#160 — Lập tuyến và giới hạn giờ lái xe tải 2024](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/160); [#193 — Truy xuất nguồn gốc](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/193); [#207 — Kiểm thử, chất lượng và vận hành](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/207) |  |
| `database/prototype-vs-design-gaps.md` | [#1 — Nền tảng và triển khai](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/1); [#20 — Dữ liệu và master có version](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/20); [#49 — Đăng nhập, phân quyền, luồng duyệt](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/49); [#73 — Nhập hàng và kiểm hàng](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/73); [#88 — Tồn kho và trạng thái lô](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/88); [#104 — Phân bổ và quy tắc hạn dùng](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/104); [#132 — Giám sát nhiệt và cảnh báo HACCP](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/132); [#160 — Lập tuyến và giới hạn giờ lái xe tải 2024](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/160); [#193 — Truy xuất nguồn gốc](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/193); [#207 — Kiểm thử, chất lượng và vận hành](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/207) |  |
| `permissions/permissions-matrix.md` | [#20 — Dữ liệu và master có version](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/20); [#49 — Đăng nhập, phân quyền, luồng duyệt](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/49); [#73 — Nhập hàng và kiểm hàng](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/73); [#88 — Tồn kho và trạng thái lô](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/88); [#104 — Phân bổ và quy tắc hạn dùng](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/104); [#132 — Giám sát nhiệt và cảnh báo HACCP](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/132); [#160 — Lập tuyến và giới hạn giờ lái xe tải 2024](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/160); [#193 — Truy xuất nguồn gốc](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/193); [#207 — Kiểm thử, chất lượng và vận hành](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/207) |  |
| `rules/business-rules.md` | [#1 — Nền tảng và triển khai](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/1); [#20 — Dữ liệu và master có version](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/20); [#49 — Đăng nhập, phân quyền, luồng duyệt](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/49); [#73 — Nhập hàng và kiểm hàng](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/73); [#88 — Tồn kho và trạng thái lô](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/88); [#104 — Phân bổ và quy tắc hạn dùng](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/104); [#132 — Giám sát nhiệt và cảnh báo HACCP](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/132); [#160 — Lập tuyến và giới hạn giờ lái xe tải 2024](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/160); [#193 — Truy xuất nguồn gốc](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/193); [#207 — Kiểm thử, chất lượng và vận hành](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/207) | cả ba ràng buộc đặc thù: giờ lái xe tải 2024, 消費期限/賞味期限 và 日付逆転, ngưỡng 3 dải nhiệt |
| `screens/SCR-02-02-inbound-inspection.md` | [#73 — Nhập hàng và kiểm hàng](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/73); [#207 — Kiểm thử, chất lượng và vận hành](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/207) |  |
| `screens/SCR-03-06-inventory-status-change.md` | [#88 — Tồn kho và trạng thái lô](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/88); [#207 — Kiểm thử, chất lượng và vận hành](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/207) |  |
| `screens/SCR-04-01-allocation.md` | [#104 — Phân bổ và quy tắc hạn dùng](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/104); [#207 — Kiểm thử, chất lượng và vận hành](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/207) | 消費期限/賞味期限 và 日付逆転 |
| `screens/SCR-07-02-driver-hours-check.md` | [#160 — Lập tuyến và giới hạn giờ lái xe tải 2024](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/160); [#207 — Kiểm thử, chất lượng và vận hành](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/207) | giờ lái xe tải 2024 |
| `screens/SCR-07-03-route-publish.md` | [#160 — Lập tuyến và giới hạn giờ lái xe tải 2024](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/160); [#207 — Kiểm thử, chất lượng và vận hành](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/207) | giờ lái xe tải 2024 |
| `screens/SCR-08-01-logger-import.md` | [#132 — Giám sát nhiệt và cảnh báo HACCP](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/132); [#207 — Kiểm thử, chất lượng và vận hành](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/207) | ngưỡng 3 dải nhiệt có version |
| `screens/SCR-08-02-alarm-queue.md` | [#132 — Giám sát nhiệt và cảnh báo HACCP](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/132); [#207 — Kiểm thử, chất lượng và vận hành](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/207) | ngưỡng 3 dải nhiệt có version |
| `screens/SCR-09-01-trace-search.md` | [#193 — Truy xuất nguồn gốc](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/193); [#207 — Kiểm thử, chất lượng và vận hành](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/207) |  |
| `screens/screen-flow.md` | [#207 — Kiểm thử, chất lượng và vận hành](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/207) |  |
| `wireframes/SCR-07-02.html` | [#160 — Lập tuyến và giới hạn giờ lái xe tải 2024](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/160) | giờ lái xe tải 2024 |
| `wireframes/SCR-07-03.html` | [#160 — Lập tuyến và giới hạn giờ lái xe tải 2024](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/160) | giờ lái xe tải 2024 |
| `wireframes/SCR-08-01.html` | [#132 — Giám sát nhiệt và cảnh báo HACCP](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/132) | ngưỡng 3 dải nhiệt có version |
| `wireframes/SCR-08-02.html` | [#132 — Giám sát nhiệt và cảnh báo HACCP](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/132) | ngưỡng 3 dải nhiệt có version |
| Mã chức năng LAB-1 (F07-04, F07-07) | [#160 — Lập tuyến và giới hạn giờ lái xe tải 2024](https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/160) |  |

Các dòng thay đổi so với LAB-4 nằm ở [PREMISE.md](PREMISE.md) (nhãn `S-`, `A-`, `H-`).
