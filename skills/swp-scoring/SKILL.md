---
name: swp-scoring
description: Chấm SWP (software work point) cho từng issue của backlog theo Scope × Complexity, quy đổi ra giờ, kiểm trần kích thước và xuất báo cáo HTML. Dùng khi break task từ spec thành issue/sub-issue và cần ước lượng nhất quán.
---

# swp-scoring

Skill tự viết cho LAB-5 (không phải skill chuẩn của khóa học). Mọi quy ước nằm ở đây và ở `scripts/swp_model.py`; sửa một chỗ thì báo cáo đổi theo.

## Thang chấm

**Scope (S): độ rộng, tức phải chạm bao nhiêu thành phần.**

| S | Nghĩa |
|---|---|
| 1 | Một chỗ: một hàm, một cột, một trường trên màn hình |
| 2 | Một đơn vị làm việc trọn vẹn: một API kèm test, hoặc một màn đơn giản, hoặc một bảng kèm migration |
| 3 | Một lát cắt dọc nhỏ: màn + API + bảng, hoặc hai thành phần liên quan |
| 4 | Lát cắt dọc đầy đủ nhiều trạng thái hoặc nhiều màn; dịch vụ kèm tích hợp |
| 5 | Xuyên nhiều module; nền tảng dùng chung |

**Complexity (C): độ khó và rủi ro.**

| C | Nghĩa |
|---|---|
| 1 | CRUD, khuôn mẫu đã rõ |
| 2 | Có vài validation hoặc nhánh đơn giản |
| 3 | Nhiều quy tắc/nhánh có nguồn rõ; phải đồng bộ nhiều tầng |
| 4 | Quy tắc đặc thù, hoặc đồng thời/giao dịch/phê duyệt; nhiều ca biên |
| 5 | Thuật toán nhiều biến theo luật và dữ liệu lịch sử, hoặc bảo mật/pháp lý mà sai là bị phạt hoặc không qua audit |

## Quy đổi

- Tích S×C quy ra SWP theo bảng Fibonacci: 1–2→1, 3–4→2, 5–6→3, 8–9→5, 10–12→8, 15–16→13, 20–25→21.
- **1 SWP = 6 giờ**: một dev, giờ làm thực, đã gồm viết test đơn vị và tự review; chưa gồm họp, review chéo, QA.
- Trần kích thước: issue ≤ 8 SWP, sub-issue ≤ 5 SWP. Vượt trần là lỗi, phải tách.
- Issue từ 5 SWP trở lên mà không có sub-issue bị cảnh báo "nên tách".
- Issue có sub-issue lấy SWP và giờ bằng tổng các sub-issue (rollup). Mọi tổng của báo cáo tính trên **mục lá** (issue không có sub-issue, và sub-issue), để không đếm đôi.

## Cách chấm

1. Chọn S trước, chỉ nhìn số thành phần phải chạm. Chọn C sau, chỉ nhìn độ khó. Không điều chỉnh S để bù C.
2. Mỗi điểm phải có một câu lý do ngắn (`why_scope`, `why_complexity`) dẫn tới điều cụ thể trong spec.
3. Việc nào làm phát sinh thêm công mà spec không nói (dữ liệu để thử, môi trường, review) thì tách thành issue riêng, không nhét vào hệ số.
4. Chạy script; xử lý mọi lỗi; đọc cảnh báo; người làm kiểm các mục mà báo cáo chọn.

## Dữ liệu vào

Mỗi epic một file `backlog/Exx.json`:

```json
{
  "epic": {"id": "E08", "title": "...", "goal": "...", "specs": ["screens/SCR-07-02-..."], "constraint": null},
  "issues": [{
    "id": "E08-01", "title": "...", "role": "BE", "specs": ["rules/business-rules.md §4"],
    "summary": "...", "acceptance": ["...", "..."],
    "scope": 3, "complexity": 4, "why_scope": "...", "why_complexity": "...",
    "constraint": null, "depends_on": [],
    "subs": [{"id": "E08-01a", "title": "...", "role": "BE", "acceptance": ["...", "..."], "scope": 2, "complexity": 3, "why_scope": "...", "why_complexity": "..."}]
  }],
  "not_covered": [{"spec": "...", "reason": "..."}],
  "spec_gaps": [{"spec": "...", "gap": "...", "handling": "giả định | tạo issue làm rõ | để mở | đã sửa thiết kế", "note": "..."}]
}
```

`constraint` ghi tên ràng buộc đặc thù (ví dụ "giờ lái xe tải 2024") khi issue chịu ảnh hưởng.

## Chạy

```powershell
python scripts/swp_score.py backlog swp-report/swp-report.html --title "Backlog" --json backlog/scored.json
python -m unittest discover -s tests
```

Mã thoát 1 khi còn lỗi mức ERROR.

## Giới hạn

- Thang S/C và bảng quy đổi do người làm tự đặt, chưa hiệu chỉnh bằng số liệu thật của một đội. Hệ số 6 giờ cho mỗi SWP là giả định; cần đối chiếu với tốc độ thật của đội sau một vài sprint.
- Skill không đọc spec; người (hoặc AI) chấm S và C rồi script mới tính.
