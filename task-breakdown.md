# Chia task: nguyên tắc, truy vết spec, ràng buộc đặc thù và chỗ hở

Tài liệu này mô tả cách backlog LAB-5 được chia từ bộ thiết kế LAB-4 (nộp ngày 01/12/2026). Chỗ nào backlog khác LAB-4 thì nhãn `S-`, `A-`, `H-` trỏ về [PREMISE.md](PREMISE.md). Mã issue ghi dạng chữ thường ([E02-13 (#48)][i48], [E08-03b (#165)][i165]); epic ghi [E08 (#160)][i160].

- [1. Nguyên tắc chia task](#1-nguyên-tắc-chia-task)
- [2. Spec → issue](#2-spec--issue)
- [3. Hạng mục chịu ràng buộc đặc thù của đề](#3-hạng-mục-chịu-ràng-buộc-đặc-thù-của-đề)
- [4. Chỗ hở hoặc mâu thuẫn của spec LAB-4 phát hiện khi break](#4-chỗ-hở-hoặc-mâu-thuẫn-của-spec-lab-4-phát-hiện-khi-break)

## 1. Nguyên tắc chia task

Quy mô hiện tại: 10 epic, 126 issue (trong đó 53 issue được tách thành 113 sub-issue), tức 186 mục lá, tổng 515 SWP.

### 1.1 Độ hạt

- **Cỡ tối đa:** issue không quá 8 SWP, sub-issue không quá 5 SWP (backlog hiện có sub lớn nhất 5 SWP).
- **Khi nào tách sub-issue:** issue từ 5 SWP trở lên, hoặc có từ 3 phần việc độc lập. Một issue chưa đến ngưỡng đó thì giữ nguyên, không tách cho đẹp.
- **Ngoại lệ có lý do:** issue dưới 5 SWP vẫn được tách khi các phần do vai trò khác nhau làm hoặc có cách chạy và kiểm khác hẳn nhau. Backlog hiện có đúng 2 ngoại lệ: [E05-06 (#100)][i100] (4 SWP: API đọc do BE làm, danh sách trên giao diện do FE làm); [E10-11 (#228)][i228] (4 SWP: test giao diện sinh từ ma trận vai trò khác với test người đề xuất khác người duyệt, hai nhóm có đầu vào và cách chạy riêng). Mọi issue từ 5 SWP trở lên đều đã tách sub-issue.
- **Tách theo lớp** theo thứ tự ưu tiên: DB/migration → hàm quy tắc kèm test → API → giao diện → E2E. Mỗi sub-issue thuộc một lớp để người nhận việc không phải chuyển ngữ cảnh.
- **Chia tới đâu thì dừng:** dừng khi mục lá làm trọn trong một lần, có tiêu chí chấp nhận kiểm được và không cần sub-issue khác xong trước mới chạy được test của nó.

### 1.2 Định nghĩa xong

Một mục lá chỉ chuyển sang Done khi đủ cả năm điều:

1. Mọi tiêu chí chấp nhận ghi trong issue đều đạt và kiểm được.
2. Test đơn vị viết kèm trong cùng issue, không để sang một issue test riêng (test đơn vị nằm trong SWP của issue).
3. Có review chéo: người review khác người viết.
4. Lint và CI xanh trên nhánh của issue.
5. Không mở rộng phạm vi: việc phát sinh ngoài spec tách thành issue mới, không nhét vào issue đang làm.

### 1.3 Epic → issue → sub-issue trên GitHub Project

- **Ba cấp, một trường Loại:** trường `Loại` của Project nhận ba giá trị `Epic`, `Issue`, `Sub-issue`. Quan hệ cha/con là quan hệ sub-issue của GitHub (epic chứa issue, issue chứa sub-issue).
- **SWP lấy trên mục lá.** Issue cha và epic mang số tổng của các mục lá bên dưới. Muốn tổng SWP của một tập việc mà không đếm đôi, lọc `Loại` để chỉ lấy mục lá (Sub-issue, cộng Issue không có sub); không cộng các dòng Epic và Issue cha.
- **Giờ:** trường `Giờ ước lượng` tính từ SWP theo một hệ số cố định (trong backlog hiện tại: 6 giờ trên mỗi SWP).
- **Vai trò là giả định:** nhãn `role:BE`, `role:FE`, `role:DB`, `role:QA`, `role:DevOps`, `role:BA` và trường `Người phụ trách (giả định)` chỉ để lập kế hoạch công suất; chưa có đội thật nên không phải phân công thật.
- **Iteration:** 12 Iteration (`Sprint 1` … `Sprint 12`) là kế hoạch sprint **giả định**, mỗi mục lá thuộc đúng một Iteration; trạng thái Sprint 1 trong báo cáo tiến độ là giả lập.
- **Ràng buộc đặc thù:** trường `Ràng buộc đặc thù` đánh dấu issue thuộc ba nhóm ở phần 3, để lọc và theo dõi riêng.

## 2. Spec → issue

Bảng 2.1 liệt kê từng file thiết kế LAB-4 mà backlog dẫn tới, kèm epic và issue (mã issue cha bao gồm cả sub-issue của nó). Bảng 2.2 liệt kê phần spec chưa thành issue và vì sao. Đường dẫn tính từ thư mục `specs/` của bộ LAB-4.

### 2.1 File spec và issue dựa vào nó

| Spec | Epic | Issue/sub-issue | Phần spec chưa thành issue và vì sao |
|---|---|---|---|
| `PREMISE.md` (của LAB-4) | [E01 (#1)][i1], [E02 (#20)][i20], [E03 (#49)][i49], [E07 (#132)][i132], [E08 (#160)][i160], [E10 (#207)][i207] | [E01 (#1)][i1]: [E01-01 (#2)][i2]; [E02 (#20)][i20]: [E02-03 (#23)][i23], [E02-04 (#26)][i26], [E02-05 (#27)][i27], [E02-13 (#48)][i48]; [E03 (#49)][i49]: [E03-02 (#53)][i53], [E03-03 (#56)][i56]; [E07 (#132)][i132]: [E07-20 (#159)][i159]; [E08 (#160)][i160]: [E08-02 (#162)][i162], [E08-03 (#163)][i163], [E08-04 (#167)][i167], [E08-06 (#169)][i169], [E08-08 (#173)][i173], [E08-09 (#176)][i176], [E08-10 (#177)][i177], [E08-11 (#178)][i178], [E08-14 (#183)][i183], [E08-19 (#191)][i191]; [E10 (#207)][i207]: [E10-01 (#208)][i208], [E10-04 (#213)][i213], [E10-11 (#228)][i228], [E10-12 (#231)][i231], [E10-14 (#235)][i235], [E10-15 (#238)][i238], [E10-21 (#246)][i246], [E10-23 (#248)][i248] | — |
| `adr/ADR-001-stack-nextjs-postgresql.md` | [E01 (#1)][i1] | — | Không có issue riêng; stack TypeScript + Next.js + PostgreSQL là nền của mọi epic, nêu ở phạm vi epic [E01 (#1)][i1] |
| `adr/ADR-002-pure-function-rules.md` | [E01 (#1)][i1], [E06 (#104)][i104], [E08 (#160)][i160], [E10 (#207)][i207] | [E01 (#1)][i1]: [E01-03 (#9)][i9]; [E06 (#104)][i104]: [E06-01 (#105)][i105]; [E08 (#160)][i160]: [E08-01 (#161)][i161]; [E10 (#207)][i207]: [E10-01 (#208)][i208], [E10-02 (#209)][i209] | — |
| `adr/ADR-003-versioned-thresholds-as-data.md` | [E02 (#20)][i20], [E03 (#49)][i49], [E07 (#132)][i132], [E08 (#160)][i160] | [E02 (#20)][i20]: [E02-02 (#22)][i22], [E02-03 (#23)][i23], [E02-04 (#26)][i26], [E02-10 (#39)][i39], [E02-13 (#48)][i48]; [E03 (#49)][i49]: [E03-07 (#68)][i68]; [E07 (#132)][i132]: [E07-04 (#136)][i136]; [E08 (#160)][i160]: [E08-01 (#161)][i161], [E08-11 (#178)][i178] | — |
| `adr/ADR-004-atomic-allocation-server-recompute.md` | [E01 (#1)][i1], [E06 (#104)][i104], [E10 (#207)][i207] | [E01 (#1)][i1]: [E01-07 (#17)][i17]; [E06 (#104)][i104]: [E06-07 (#115)][i115], [E06-09 (#119)][i119]; [E10 (#207)][i207]: [E10-12 (#231)][i231] | — |
| `adr/ADR-005-append-only-history-reversal-entries.md` | [E02 (#20)][i20], [E05 (#88)][i88], [E10 (#207)][i207] | [E02 (#20)][i20]: [E02-07 (#31)][i31], [E02-08 (#34)][i34], [E02-12 (#45)][i45]; [E10 (#207)][i207]: [E10-14 (#235)][i235] | — |
| `adr/ADR-006-rbac-maker-checker.md` | [E03 (#49)][i49] | [E03 (#49)][i49]: [E03-01 (#50)][i50], [E03-02 (#53)][i53], [E03-04 (#59)][i59], [E03-05 (#62)][i62], [E03-06 (#65)][i65], [E03-07 (#68)][i68], [E03-08 (#71)][i71], [E03-09 (#72)][i72], [E03-10 (#249)][i249] | N-12 (bảng 2.2) |
| `adr/ADR-007-hosting-prototype-vs-aws-tokyo.md` | [E01 (#1)][i1], [E03 (#49)][i49] | [E01 (#1)][i1]: [E01-01 (#2)][i2], [E01-02 (#5)][i5], [E01-03 (#9)][i9], [E01-04 (#10)][i10], [E01-05 (#13)][i13], [E01-07 (#17)][i17]; [E03 (#49)][i49]: [E03-02 (#53)][i53], [E03-03 (#56)][i56] | — |
| `adr/ADR-008-logger-csv-import-hash-dedup.md` | [E02 (#20)][i20], [E07 (#132)][i132], [E10 (#207)][i207] | [E02 (#20)][i20]: [E02-09 (#35)][i35]; [E07 (#132)][i132]: [E07-01 (#133)][i133], [E07-03 (#135)][i135], [E07-05 (#137)][i137], [E07-06 (#138)][i138], [E07-07 (#139)][i139], [E07-08 (#142)][i142]; [E10 (#207)][i207]: [E10-09 (#224)][i224], [E10-20 (#245)][i245] | — |
| `adr/README.md` | — | — | Mục lục các ADR, không có việc cần làm |
| `architecture/architecture.md` | [E01 (#1)][i1], [E03 (#49)][i49], [E07 (#132)][i132], [E08 (#160)][i160], [E10 (#207)][i207] | [E01 (#1)][i1]: [E01-01 (#2)][i2], [E01-02 (#5)][i5], [E01-03 (#9)][i9], [E01-04 (#10)][i10], [E01-05 (#13)][i13], [E01-06 (#16)][i16], [E01-07 (#17)][i17]; [E03 (#49)][i49]: [E03-02 (#53)][i53], [E03-03 (#56)][i56], [E03-04 (#59)][i59]; [E07 (#132)][i132]: [E07-06 (#138)][i138], [E07-07 (#139)][i139], [E07-13 (#147)][i147]; [E08 (#160)][i160]: [E08-12 (#179)][i179]; [E10 (#207)][i207]: [E10-01 (#208)][i208], [E10-04 (#213)][i213], [E10-11 (#228)][i228], [E10-13 (#234)][i234], [E10-14 (#235)][i235], [E10-15 (#238)][i238], [E10-16 (#239)][i239], [E10-17 (#240)][i240], [E10-18 (#241)][i241], [E10-19 (#242)][i242], [E10-20 (#245)][i245], [E10-23 (#248)][i248] | N-01, N-02, N-03, N-04, N-05, N-06 (bảng 2.2) |
| `database/data-model-as-built.md` | [E01 (#1)][i1], [E02 (#20)][i20] | [E01 (#1)][i1]: [E01-04 (#10)][i10], [E01-07 (#17)][i17] | — |
| `database/data-model-target.md` | [E01 (#1)][i1], [E02 (#20)][i20], [E03 (#49)][i49], [E04 (#73)][i73], [E05 (#88)][i88], [E06 (#104)][i104], [E07 (#132)][i132], [E08 (#160)][i160], [E09 (#193)][i193], [E10 (#207)][i207] | [E01 (#1)][i1]: [E01-02 (#5)][i5], [E01-06 (#16)][i16]; [E02 (#20)][i20]: [E02-01 (#21)][i21], [E02-02 (#22)][i22], [E02-03 (#23)][i23], [E02-04 (#26)][i26], [E02-05 (#27)][i27], [E02-06 (#30)][i30], [E02-07 (#31)][i31], [E02-08 (#34)][i34], [E02-09 (#35)][i35], [E02-10 (#39)][i39], [E02-11 (#42)][i42], [E02-12 (#45)][i45]; [E03 (#49)][i49]: [E03-01 (#50)][i50], [E03-05 (#62)][i62], [E03-06 (#65)][i65], [E03-07 (#68)][i68], [E03-08 (#71)][i71], [E03-10 (#249)][i249]; [E04 (#73)][i73]: [E04-02 (#77)][i77], [E04-03 (#80)][i80], [E04-06 (#86)][i86]; [E05 (#88)][i88]: [E05-02 (#90)][i90], [E05-03 (#93)][i93]; [E06 (#104)][i104]: [E06-08 (#118)][i118], [E06-09 (#119)][i119], [E06-10 (#122)][i122]; [E07 (#132)][i132]: [E07-01 (#133)][i133], [E07-03 (#135)][i135], [E07-06 (#138)][i138], [E07-17 (#154)][i154], [E07-18 (#155)][i155], [E07-19 (#156)][i156], [E07-20 (#159)][i159]; [E08 (#160)][i160]: [E08-05 (#168)][i168], [E08-07 (#170)][i170], [E08-09 (#176)][i176], [E08-10 (#177)][i177], [E08-13 (#182)][i182], [E08-14 (#183)][i183], [E08-16 (#185)][i185], [E08-20 (#192)][i192]; [E10 (#207)][i207]: [E10-14 (#235)][i235], [E10-18 (#241)][i241] | N-07, N-08, N-23, N-25, N-45 (bảng 2.2) |
| `database/prototype-vs-design-gaps.md` | [E01 (#1)][i1], [E02 (#20)][i20], [E03 (#49)][i49], [E04 (#73)][i73], [E05 (#88)][i88], [E06 (#104)][i104], [E07 (#132)][i132], [E08 (#160)][i160], [E09 (#193)][i193], [E10 (#207)][i207] | [E01 (#1)][i1]: [E01-04 (#10)][i10]; [E02 (#20)][i20]: [E02-01 (#21)][i21], [E02-03 (#23)][i23], [E02-04 (#26)][i26], [E02-05 (#27)][i27], [E02-06 (#30)][i30], [E02-07 (#31)][i31], [E02-08 (#34)][i34], [E02-09 (#35)][i35], [E02-10 (#39)][i39], [E02-11 (#42)][i42], [E02-12 (#45)][i45], [E02-13 (#48)][i48]; [E03 (#49)][i49]: [E03-01 (#50)][i50], [E03-04 (#59)][i59], [E03-05 (#62)][i62], [E03-10 (#249)][i249]; [E04 (#73)][i73]: [E04-01 (#74)][i74], [E04-02 (#77)][i77], [E04-03 (#80)][i80], [E04-06 (#86)][i86], [E04-07 (#87)][i87]; [E05 (#88)][i88]: [E05-02 (#90)][i90], [E05-06 (#100)][i100], [E05-07 (#103)][i103]; [E06 (#104)][i104]: [E06-02 (#108)][i108], [E06-04 (#110)][i110], [E06-06 (#114)][i114], [E06-08 (#118)][i118], [E06-09 (#119)][i119], [E06-10 (#122)][i122]; [E07 (#132)][i132]: [E07-01 (#133)][i133], [E07-02 (#134)][i134], [E07-04 (#136)][i136], [E07-05 (#137)][i137], [E07-06 (#138)][i138], [E07-09 (#143)][i143], [E07-10 (#144)][i144], [E07-12 (#146)][i146], [E07-17 (#154)][i154], [E07-18 (#155)][i155], [E07-19 (#156)][i156]; [E08 (#160)][i160]: [E08-01 (#161)][i161], [E08-03 (#163)][i163], [E08-05 (#168)][i168], [E08-07 (#170)][i170], [E08-08 (#173)][i173], [E08-11 (#178)][i178], [E08-12 (#179)][i179], [E08-13 (#182)][i182], [E08-16 (#185)][i185], [E08-19 (#191)][i191], [E08-20 (#192)][i192]; [E09 (#193)][i193]: [E09-01 (#194)][i194], [E09-02 (#195)][i195], [E09-03 (#198)][i198], [E09-04 (#201)][i201], [E09-06 (#206)][i206]; [E10 (#207)][i207]: [E10-03 (#212)][i212], [E10-05 (#216)][i216], [E10-06 (#219)][i219], [E10-07 (#220)][i220], [E10-10 (#227)][i227], [E10-11 (#228)][i228], [E10-12 (#231)][i231], [E10-13 (#234)][i234], [E10-14 (#235)][i235], [E10-18 (#241)][i241] | N-09, N-10, N-19, N-29, N-31 (bảng 2.2) |
| `permissions/permissions-matrix.md` | [E02 (#20)][i20], [E03 (#49)][i49], [E04 (#73)][i73], [E05 (#88)][i88], [E06 (#104)][i104], [E07 (#132)][i132], [E08 (#160)][i160], [E09 (#193)][i193], [E10 (#207)][i207] | [E02 (#20)][i20]: [E02-02 (#22)][i22], [E02-12 (#45)][i45]; [E03 (#49)][i49]: [E03-01 (#50)][i50], [E03-02 (#53)][i53], [E03-03 (#56)][i56], [E03-04 (#59)][i59], [E03-05 (#62)][i62], [E03-06 (#65)][i65], [E03-07 (#68)][i68], [E03-08 (#71)][i71], [E03-09 (#72)][i72], [E03-10 (#249)][i249]; [E04 (#73)][i73]: [E04-04 (#81)][i81]; [E05 (#88)][i88]: [E05-03 (#93)][i93], [E05-04 (#96)][i96], [E05-05 (#99)][i99]; [E06 (#104)][i104]: [E06-07 (#115)][i115], [E06-10 (#122)][i122], [E06-12 (#128)][i128], [E06-13 (#131)][i131]; [E07 (#132)][i132]: [E07-14 (#148)][i148], [E07-16 (#150)][i150], [E07-18 (#155)][i155]; [E08 (#160)][i160]: [E08-15 (#184)][i184], [E08-17 (#186)][i186], [E08-18 (#190)][i190]; [E09 (#193)][i193]: [E09-02 (#195)][i195], [E09-05 (#202)][i202]; [E10 (#207)][i207]: [E10-04 (#213)][i213], [E10-11 (#228)][i228], [E10-21 (#246)][i246] | N-12, N-13, N-14, N-15 (bảng 2.2) |
| `rules/business-rules.md` | [E01 (#1)][i1], [E02 (#20)][i20], [E03 (#49)][i49], [E04 (#73)][i73], [E05 (#88)][i88], [E06 (#104)][i104], [E07 (#132)][i132], [E08 (#160)][i160], [E09 (#193)][i193], [E10 (#207)][i207] | [E01 (#1)][i1]: [E01-05 (#13)][i13]; [E02 (#20)][i20]: [E02-01 (#21)][i21], [E02-03 (#23)][i23], [E02-04 (#26)][i26], [E02-05 (#27)][i27], [E02-06 (#30)][i30], [E02-08 (#34)][i34], [E02-10 (#39)][i39], [E02-11 (#42)][i42], [E02-13 (#48)][i48]; [E03 (#49)][i49]: [E03-06 (#65)][i65]; [E04 (#73)][i73]: [E04-01 (#74)][i74], [E04-02 (#77)][i77]; [E05 (#88)][i88]: [E05-01 (#89)][i89], [E05-02 (#90)][i90], [E05-03 (#93)][i93]; [E06 (#104)][i104]: [E06-01 (#105)][i105], [E06-02 (#108)][i108], [E06-03 (#109)][i109], [E06-04 (#110)][i110], [E06-05 (#113)][i113], [E06-06 (#114)][i114], [E06-08 (#118)][i118], [E06-10 (#122)][i122], [E06-13 (#131)][i131]; [E07 (#132)][i132]: [E07-02 (#134)][i134], [E07-03 (#135)][i135], [E07-04 (#136)][i136], [E07-07 (#139)][i139], [E07-09 (#143)][i143], [E07-10 (#144)][i144], [E07-11 (#145)][i145], [E07-12 (#146)][i146], [E07-17 (#154)][i154], [E07-18 (#155)][i155], [E07-19 (#156)][i156]; [E08 (#160)][i160]: [E08-01 (#161)][i161], [E08-02 (#162)][i162], [E08-03 (#163)][i163], [E08-04 (#167)][i167], [E08-05 (#168)][i168], [E08-06 (#169)][i169], [E08-07 (#170)][i170], [E08-08 (#173)][i173], [E08-09 (#176)][i176], [E08-10 (#177)][i177], [E08-11 (#178)][i178], [E08-12 (#179)][i179], [E08-14 (#183)][i183], [E08-19 (#191)][i191], [E08-20 (#192)][i192]; [E09 (#193)][i193]: [E09-01 (#194)][i194], [E09-02 (#195)][i195], [E09-03 (#198)][i198]; [E10 (#207)][i207]: [E10-02 (#209)][i209], [E10-03 (#212)][i212], [E10-05 (#216)][i216], [E10-06 (#219)][i219], [E10-07 (#220)][i220], [E10-08 (#221)][i221], [E10-09 (#224)][i224], [E10-10 (#227)][i227], [E10-12 (#231)][i231], [E10-19 (#242)][i242], [E10-20 (#245)][i245], [E10-21 (#246)][i246], [E10-22 (#247)][i247] | N-20 (bảng 2.2) |
| `screens/SCR-02-02-inbound-inspection.md` | [E04 (#73)][i73], [E10 (#207)][i207] | [E04 (#73)][i73]: [E04-01 (#74)][i74], [E04-02 (#77)][i77], [E04-03 (#80)][i80], [E04-04 (#81)][i81], [E04-05 (#85)][i85], [E04-06 (#86)][i86], [E04-07 (#87)][i87]; [E10 (#207)][i207]: [E10-06 (#219)][i219] | N-16, N-17, N-18 (bảng 2.2) |
| `screens/SCR-03-06-inventory-status-change.md` | [E05 (#88)][i88], [E10 (#207)][i207] | [E05 (#88)][i88]: [E05-01 (#89)][i89], [E05-02 (#90)][i90], [E05-03 (#93)][i93], [E05-04 (#96)][i96], [E05-05 (#99)][i99], [E05-06 (#100)][i100], [E05-07 (#103)][i103]; [E10 (#207)][i207]: [E10-07 (#220)][i220] | N-22, N-24 (bảng 2.2) |
| `screens/SCR-04-01-allocation.md` | [E06 (#104)][i104], [E10 (#207)][i207] | [E06 (#104)][i104]: [E06-01 (#105)][i105], [E06-02 (#108)][i108], [E06-03 (#109)][i109], [E06-04 (#110)][i110], [E06-05 (#113)][i113], [E06-06 (#114)][i114], [E06-07 (#115)][i115], [E06-09 (#119)][i119], [E06-10 (#122)][i122], [E06-11 (#125)][i125], [E06-12 (#128)][i128], [E06-13 (#131)][i131]; [E10 (#207)][i207]: [E10-05 (#216)][i216] | N-26, N-27, N-28, N-30 (bảng 2.2) |
| `screens/SCR-07-02-driver-hours-check.md` | [E08 (#160)][i160], [E10 (#207)][i207] | [E08 (#160)][i160]: [E08-02 (#162)][i162], [E08-03 (#163)][i163], [E08-04 (#167)][i167], [E08-06 (#169)][i169], [E08-07 (#170)][i170], [E08-08 (#173)][i173], [E08-09 (#176)][i176], [E08-10 (#177)][i177], [E08-15 (#184)][i184], [E08-17 (#186)][i186], [E08-19 (#191)][i191], [E08-20 (#192)][i192]; [E10 (#207)][i207]: [E10-08 (#221)][i221], [E10-17 (#240)][i240] | — |
| `screens/SCR-07-03-route-publish.md` | [E08 (#160)][i160], [E10 (#207)][i207] | [E08 (#160)][i160]: [E08-12 (#179)][i179], [E08-13 (#182)][i182], [E08-14 (#183)][i183], [E08-15 (#184)][i184], [E08-18 (#190)][i190]; [E10 (#207)][i207]: [E10-08 (#221)][i221], [E10-16 (#239)][i239] | — |
| `screens/SCR-08-01-logger-import.md` | [E07 (#132)][i132], [E10 (#207)][i207] | [E07 (#132)][i132]: [E07-02 (#134)][i134], [E07-03 (#135)][i135], [E07-05 (#137)][i137], [E07-07 (#139)][i139], [E07-13 (#147)][i147], [E07-14 (#148)][i148], [E07-15 (#149)][i149], [E07-20 (#159)][i159]; [E10 (#207)][i207]: [E10-03 (#212)][i212], [E10-09 (#224)][i224], [E10-13 (#234)][i234], [E10-16 (#239)][i239] | — |
| `screens/SCR-08-02-alarm-queue.md` | [E07 (#132)][i132], [E10 (#207)][i207] | [E07 (#132)][i132]: [E07-09 (#143)][i143], [E07-10 (#144)][i144], [E07-11 (#145)][i145], [E07-12 (#146)][i146], [E07-13 (#147)][i147], [E07-16 (#150)][i150], [E07-19 (#156)][i156], [E07-20 (#159)][i159]; [E10 (#207)][i207]: [E10-09 (#224)][i224], [E10-17 (#240)][i240], [E10-19 (#242)][i242] | — |
| `screens/SCR-09-01-trace-search.md` | [E09 (#193)][i193], [E10 (#207)][i207] | [E09 (#193)][i193]: [E09-01 (#194)][i194], [E09-02 (#195)][i195], [E09-03 (#198)][i198], [E09-04 (#201)][i201], [E09-05 (#202)][i202], [E09-06 (#206)][i206]; [E10 (#207)][i207]: [E10-10 (#227)][i227] | N-44, N-46 (bảng 2.2) |
| `screens/screen-flow.md` | [E10 (#207)][i207] | [E10 (#207)][i207]: [E10-21 (#246)][i246] | — |
| `wireframes/SCR-07-02.html` | [E08 (#160)][i160] | [E08 (#160)][i160]: [E08-17 (#186)][i186] | — |
| `wireframes/SCR-07-03.html` | [E08 (#160)][i160] | [E08 (#160)][i160]: [E08-18 (#190)][i190] | — |
| `wireframes/SCR-08-01.html` | [E07 (#132)][i132] | [E07 (#132)][i132]: [E07-14 (#148)][i148] | — |
| `wireframes/SCR-08-02.html` | [E07 (#132)][i132] | [E07 (#132)][i132]: [E07-16 (#150)][i150] | — |
| Mã chức năng LAB-1 (F07-04, F07-07) | [E08 (#160)][i160] | [E08 (#160)][i160]: [E08-13 (#182)][i182], [E08-16 (#185)][i185] | — |

File LAB-4 không có issue nào dẫn tới (backlog dựng các màn tương ứng theo screen spec, không dựa vào wireframe riêng): `wireframes/SCR-02-02.html`, `wireframes/SCR-03-06.html`, `wireframes/SCR-04-01.html`, `wireframes/SCR-09-01.html`, `wireframes/index.html`.

### 2.2 Phần spec chưa thành issue

| # | Spec (phần chưa thành issue) | Epic | Vì sao chưa thành issue |
|---|---|---|---|
| N-01 | architecture/architecture.md §2 (Job nền), §3 (Cache / hàng đợi) | [E01 (#1)][i1] | Spec ghi bản đầu không dùng cache hay hàng đợi để tránh thành phần chưa cần. Chưa có tính năng thuộc 8 màn lõi cần bộ lập lịch; dựng khi có việc dùng (IF-ERP-01, F08-05, F10-04). |
| N-02 | architecture/architecture.md §5 (IF-ERP-01, IF-MAP-01, IF-MAIL-01, IF-ARCH-01) | [E01 (#1)][i1] | Bốn điểm tích hợp này chưa có thiết kế chi tiết, các thông số còn chờ Q03, Q04, Q08. Chỉ IF-LOG-01 và IF-IDP-01 nằm trong các epic nghiệp vụ và E03. |
| N-03 | architecture/architecture.md §7 NFR-OPS-01 (metrics, log có cấu trúc, trace, alert, runbook) | [E01 (#1)][i1] | Thuộc E10. [E01 (#1)][i1] chỉ dựng correlation ID để [E10 (#207)][i207] có chỗ bám. |
| N-04 | architecture/architecture.md §2 (Client: thiết bị dùng chung, thiết bị tài xế, POD offline) | [E01 (#1)][i1] | Giao diện cho thiết bị dùng chung và tài xế (F11-03, F06-02) chưa có thiết kế chi tiết; ngoài 8 màn lõi. |
| N-05 | architecture/architecture.md §6 (Sao lưu / DR theo NFR-AVL/BCP) | [E01 (#1)][i1], [E10 (#207)][i207] | [E01 (#1)][i1]: Spec để ngoài phạm vi và không nêu số RPO/RTO; [E01-01b (#4)][i4] chỉ cấu hình mặc định của dịch vụ managed và kiểm phục hồi. [E10 (#207)][i207]: Kiến trúc ghi là ngoài phạm vi file này và không có số đo; [E10-23 (#248)][i248] chỉ hỏi Khách hàng, chưa có issue dựng sao lưu hay kiểm khôi phục. |
| N-06 | architecture/architecture.md §7 NFR-ACC-01 (truy cập) | [E01 (#1)][i1] | Spec ghi chưa kiểm và không có bằng chứng trong code; không có tiêu chí để dựng. |
| N-07 | database/data-model-target.md §7 (vehicles, customer_code_history, inbound_appointments, stock_movements, pod_records, rice_transactions, v.v.) | [E02 (#20)][i20] | Spec ghi rõ các bảng này chưa thiết kế chi tiết, để đợt sau; làm khi có thiết kế. |
| N-08 | database/data-model-target.md §7 (FN-13: migration_batches, di chuyển dữ liệu cũ) | [E02 (#20)][i20] | Chưa có thiết kế chi tiết; phụ thuộc Q17 (Khách hàng tự quyết định và ký danh sách nghi ngờ). |
| N-09 | database/prototype-vs-design-gaps.md GAP-23 (SLA 15 phút thành tham số cấu hình có version) | [E02 (#20)][i20] | Chưa có bảng cấu hình trong data-model-target; thuộc [E07 (#132)][i132] khi dựng hàng đợi cảnh báo. |
| N-10 | database/prototype-vs-design-gaps.md GAP-05, GAP-06, GAP-14, GAP-30, GAP-31 (phần thuật toán và dữ liệu tính giờ lái) | [E02 (#20)][i20] | [E02 (#20)][i20] chỉ dựng bảng và tham số; thuật toán và nguồn dữ liệu tính thuộc E08. |
| N-11 | Dữ liệu thử và seed demo (supabase/seed.sql, reset-demo.sql) | [E02 (#20)][i20] | Dữ liệu để thử và kiểm thử thuộc [E10 (#207)][i207]; [E02 (#20)][i20] chỉ seed các master bắt buộc (zones, ba dải nhiệt, bộ giá trị giờ lái). |
| N-12 | adr/ADR-006-rbac-maker-checker.md (Hệ quả: R-DRV chỉ thấy tuyến của mình); permissions/permissions-matrix.md §6 (xác thực managed device cho tài xế) | [E03 (#49)][i49] | Các màn tài xế (SCR-06-x, SCR-07-04, SCR-07-05) chưa có thiết kế chi tiết, nên chưa có ràng buộc dữ liệu theo tài xế để dựng. |
| N-13 | permissions/permissions-matrix.md §4 (Duyệt chênh lệch số lượng nhập, Duyệt chênh lệch kiểm kê, Duyệt thông báo thu hồi, Đóng case sai lệch) | [E03 (#49)][i49] | Các màn SCR-02-03, SCR-03-05, SCR-09-03 chưa có thiết kế chi tiết. Dịch vụ ở [E03-06 (#65)][i65] mở cho thêm hành động mới qua registry; thêm khi có thiết kế. Đóng case sai lệch (SCR-08-03) thuộc E07. |
| N-14 | permissions/permissions-matrix.md §4 (Duyệt phân bổ lại sau chốt đơn, Bút toán đảo lịch sử giao) | [E03 (#49)][i49] | Hai hành động này có bảng riêng ở [E02-08 (#34)][i34] kèm check maker-checker; luồng nghiệp vụ và màn thuộc E06. |
| N-15 | permissions/permissions-matrix.md §7 (Phân quyền cấu hình được, Q14) | [E03 (#49)][i49] | Cơ chế cấu hình ma trận đã có ở dữ liệu `role_permissions` ([E03-01b (#52)][i52], [E03-04a (#60)][i60]); không có màn chỉnh ma trận trong spec. |
| N-16 | screens/SCR-02-02-inbound-inspection.md §8 (SCR-02-01 入荷予定) | [E04 (#73)][i73] | Hẹn nhập (F02-01) chưa có spec chi tiết; form kiểm hàng không phụ thuộc phiếu hẹn nên chạy độc lập. |
| N-17 | screens/SCR-02-02-inbound-inspection.md §8 (SCR-02-03 入荷差異承認) | [E04 (#73)][i73] | Chênh lệch số lượng so với phiếu hẹn (F02-03, Q20) chưa có spec chi tiết. |
| N-18 | screens/SCR-02-02-inbound-inspection.md §3 ⑱ (SCR-02-04 仮温度帯チケット) | [E04 (#73)][i73] | Ngoại lệ vùng nhiệt (F02-06, Q15) chưa có spec chi tiết; trong phạm vi này ZONE_MISMATCH chặn tuyệt đối. |
| N-19 | database/prototype-vs-design-gaps.md GAP-21 (rice_transactions) | [E04 (#73)][i73] | Cấu trúc giao dịch gạo (transaction ID, số lượng, đối tác) thuộc mục 'chưa thiết kế chi tiết' của data-model-target §7; giữ một ô xuất xứ như BR-TR-01. |
| N-20 | rules/business-rules.md §7 BR-HA-01 và quy trình HOLD → đo lại 15 phút (Q11) | [E04 (#73)][i73] | Thuộc vòng đời sai lệch HACCP (F08-04), phụ trách bởi nhóm giám sát nhiệt. |
| N-21 | Test E2E và dữ liệu thử của từng màn (kiểm hàng nhập, đổi trạng thái lô, phân bổ, tra cứu) | [E04 (#73)][i73], [E05 (#88)][i88], [E06 (#104)][i104], [E09 (#193)][i193] | Theo quy ước chia việc, E2E, dữ liệu thử và quality gate thuộc nhóm kiểm thử và chất lượng ([E10 (#207)][i207]); test đơn vị và test hàm DB nằm trong issue của từng epic |
| N-22 | screens/SCR-03-06-inventory-status-change.md §1 (SCR-03-07 在庫照会) | [E05 (#88)][i88] | Màn tra cứu tồn đầy đủ (F03-07) chưa có spec chi tiết; chỉ dựng danh sách tối thiểu để chọn lô vào màn đổi trạng thái ([E05-06 (#100)][i100]). |
| N-23 | database/data-model-target.md §7 (F03-01…03, F03-05, stock_movements) | [E05 (#88)][i88] | Sức chứa, đề xuất vị trí, di chuyển tồn, kiểm kê và sổ chuyển động tồn chưa thiết kế chi tiết; ánh xạ vị trí sau gỡ cách ly dùng cấu hình tối thiểu cho tới khi có F03-02. |
| N-24 | SCR-08-03 逸脱ケース (quản lý ca sai lệch; screens/SCR-03-06-inventory-status-change.md §3 ⑭, §8) | [E05 (#88)][i88], [E07 (#132)][i132] | [E05 (#88)][i88]: Màn quản lý ca sai lệch thuộc nhóm giám sát nhiệt; [E05 (#88)][i88] chỉ đọc quan hệ lô và ca để quyết định mức cao và hiển thị liên kết. [E07 (#132)][i132]: Chưa có screen spec chi tiết (ngoài 8 màn lõi). [E07 (#132)][i132] chỉ làm DB, quy tắc và API của ca ([E07-17 (#154)][i154]…[E07-19 (#156)][i156]). |
| N-25 | database/data-model-target.md §4.4 (allocation_reversals) cho trường hợp giải phóng phân bổ khi lô bị cách ly hoặc hủy | [E05 (#88)][i88] | Phụ thuộc quyết định của [E05-07 (#103)][i103] và nhóm phân bổ; chưa thành issue riêng. |
| N-26 | screens/SCR-04-01-allocation.md §8 (SCR-04-02 業務レビュー保留 và SCR-01-03 cấu hình quy tắc hợp đồng) | [E06 (#104)][i104] | Hai màn này chưa có spec chi tiết; đường đưa đơn 業務レビュー保留 trở lại OPEN chưa được dựng ở E06. |
| N-27 | screens/SCR-04-01-allocation.md §8 (SCR-04-03 納品履歴照会) và bút toán đảo lịch sử giao (F04-09) | [E06 (#104)][i104] | Màn tra cứu và luồng tạo bút toán đảo chưa có spec chi tiết; [E06 (#104)][i104] chỉ đọc delivery_history_reversals để bỏ dòng đã đảo ([E06-04b (#112)][i112]). |
| N-28 | screens/SCR-04-01-allocation.md §3 ⑰ (納品確定 mock) và SCR-06-02 | [E06 (#104)][i104] | POD và xác nhận giao (F06) không nằm trong danh sách epic của đợt này; nút mock của prototype không đưa vào bản thật. |
| N-29 | database/prototype-vs-design-gaps.md GAP-24 (kiểm lại 日付逆転 và hạn lúc giao) | [E06 (#104)][i104] | Thuộc luồng giao hàng/POD ngoài các epic hiện có; ghi ở phần 4 của tài liệu này. |
| N-30 | screens/SCR-04-01-allocation.md §1 (SCR-05-01 受注) | [E06 (#104)][i104] | Danh sách đơn đầy đủ (F05) chưa có spec chi tiết; [E06-11a (#126)][i126] chỉ dựng danh sách tối thiểu để chọn đơn phân bổ. |
| N-31 | database/prototype-vs-design-gaps.md GAP-25 (comment nhắc hàm allocate_lot) | [E06 (#104)][i104] | Lỗi tài liệu trong mã prototype, không còn tồn tại khi viết lại hàm allocate_order cho bản thật. |
| N-32 | LAB-1 F08-05…F08-07 (hồ sơ HACCP thiếu, vệ sinh, review ngày/tháng) | [E07 (#132)][i132] | data-model-target §7 liệt kê là chưa thiết kế chi tiết, thuộc đợt thiết kế sau. |
| N-33 | SCR-11-02 thông báo alarm mới/quá hạn và leo thang alarm quá hạn | [E07 (#132)][i132] | Chưa có spec; SCR-08-02 chỉ nêu là hướng thiết kế đích. GAP-23 ghi alarm quá hạn chỉ tô đỏ. |
| N-34 | Kết nối logger trực tuyến (OPT-1) và SLA tính từ lúc đọc | [E07 (#132)][i132] | PREMISE §1 chốt nhập file CSV, ngoài phạm vi. |
| N-35 | SCR-01-04, SCR-01-06 (master logger và quản lý version ngưỡng nhiệt) | [E07 (#132)][i132] | Thuộc [E02 (#20)][i20]; [E07 (#132)][i132] chỉ đọc master loggers và version chính sách. |
| N-36 | SCR-00-02 ô '未レビューの温度警報' trên trang chủ | [E07 (#132)][i132] | Màn trang chủ ngoài phạm vi 8 màn lõi. |
| N-37 | LAB-1 SCR-07-01 ルート計画 và F07-01 (tạo, sửa tuyến từ đơn) | [E08 (#160)][i160] | Chưa có screen spec chi tiết (ngoài 8 màn lõi); [E08 (#160)][i160] chỉ kiểm và công bố tuyến đã có. |
| N-38 | LAB-1 F07-03 (chèn nghỉ tự động), F07-05 và SCR-07-04 ドライバー行程表 | [E08 (#160)][i160] | Data-model-target §7 liệt kê là chưa thiết kế chi tiết. |
| N-39 | LAB-1 F07-06 sự kiện bất khả kháng | [E08 (#160)][i160] | Bảng route_events do [E02-10 (#39)][i39] tạo; API và giao diện chưa có spec. |
| N-40 | SCR-01-07 拘束時間ルール版管理 (giao diện quản lý version quy tắc giờ lái) | [E08 (#160)][i160] | Thuộc [E02 (#20)][i20]/E03 (master có version); [E08 (#160)][i160] chỉ đọc version đang hiệu lực. |
| N-41 | BR-DH-03 giới hạn số lần kéo dài trong kỳ (Q21) | [E08 (#160)][i160] | Khách hàng chưa trả lời; [E08-14 (#183)][i183] chỉ ghi số lần vào extension_count. |
| N-42 | Nạp file chấm công hoặc dữ liệu giờ thực tế từ hệ thống của Khách hàng | [E08 (#160)][i160] | Chưa có đặc tả tích hợp; chờ trả lời ở [E08-20 (#192)][i192], [E08-16 (#185)][i185] chỉ có API nhập tay/thiết bị. |
| N-43 | IF-MAP-01 (khoảng cách và thời gian từ dịch vụ bản đồ) | [E08 (#160)][i160] | Ngoài phạm vi epic; thời gian leg do người lập tuyến nhập. |
| N-44 | screens/SCR-09-01-trace-search.md §3 ⑯ và §8 (SCR-09-02 回収ケース) | [E09 (#193)][i193] | Nút chuyển sang thu hồi (F09-05) chưa dựng vì màn và bảng recall_cases, recall_items chưa có spec chi tiết; mở lại khi có SCR-09-02. |
| N-45 | database/data-model-target.md §7 (F09-01…03: rice_transactions, trace_links; F09-06 thông báo thu hồi) | [E09 (#193)][i193] | Cấu trúc giao dịch gạo, liên kết lô nội bộ và thông báo thu hồi chưa thiết kế chi tiết; tra cứu dùng các cột sẵn có (rice_origin, beef_id, supplier). |
| N-46 | screens/SCR-09-01-trace-search.md Implementation Mapping (mục tiêu 60 giây với dữ liệu 3 năm, Q07, NFR-PERF-02) | [E09 (#193)][i193] | Đo hiệu năng với dữ liệu 3 năm cần dữ liệu thử và quality gate, thuộc nhóm kiểm thử và chất lượng ([E10 (#207)][i207]); [E09-04 (#201)][i201] chỉ tạo chỉ mục và kiểm bằng kế hoạch truy vấn. |
| N-47 | Thực hiện UAT với Khách hàng | [E10 (#207)][i207] | Epic chỉ chuẩn bị kịch bản, dữ liệu và tiêu chí ([E10-21 (#246)][i246]); buổi UAT thuộc kế hoạch dự án. |
| N-48 | Test E2E cho 47 màn không có screen spec chi tiết | [E10 (#207)][i207] | PREMISE §2 chỉ thiết kế chi tiết 8 màn lõi. |
| N-49 | Test đơn vị của các hàm quy tắc (phân bổ, nhiệt, giờ lái) | [E10 (#207)][i207] | Nằm trong issue của từng epic ([E06 (#104)][i104], [E07 (#132)][i132], [E08 (#160)][i160]), theo quy tắc test là một phần của issue. |
| N-50 | Kiểm thử tích hợp ERP, IdP, mail relay, dịch vụ bản đồ, archive (IF-ERP-01, IF-IDP-01, IF-MAIL-01, IF-MAP-01, IF-ARCH-01) | [E10 (#207)][i207] | Chưa có spec chi tiết ngoài bảng điểm tích hợp; thuộc epic tích hợp tương ứng. |
| N-51 | Kiểm thử thâm nhập và rà soát bảo mật bởi bên thứ ba | [E10 (#207)][i207] | Spec không yêu cầu; [E10-15 (#238)][i238] chỉ có kiểm tự động trong CI. |
| N-52 | Kiểm thử trên thiết bị dùng chung ở cửa nhập/xuất và thiết bị tài xế | [E10 (#207)][i207] | Các màn dành cho thiết bị này (F11-03, F06-02) chưa có spec chi tiết. |
| N-53 | Kiểm thử di chuyển dữ liệu (FN-13) | [E10 (#207)][i207] | data-model-target §7 liệt kê là chưa thiết kế chi tiết. |

Những phần này dựng khi có thiết kế chi tiết (thường là màn ngoài 8 màn lõi) hoặc khi Khách hàng trả lời các issue làm rõ; chúng không nằm trong tổng SWP của backlog hiện tại.

## 3. Hạng mục chịu ràng buộc đặc thù của đề

Đề bài đặt ba ràng buộc; backlog đánh dấu mọi issue chịu ràng buộc bằng trường `Ràng buộc đặc thù` (xem 1.3). Cột SWP là SWP của mục ghi ở cột Issue (issue cha là tổng các sub). Mục lá kế thừa ràng buộc của issue cha khi không có trường riêng; nếu chỉ một sub-issue chịu ràng buộc thì ghi riêng sub-issue đó.

### 3.1 Giờ lái xe tải từ 2024

Giới hạn cụ thể của quy định áp dụng từ 04/2024: 拘束 13 giờ/ngày (kéo dài tối đa 15 giờ có điều kiện); lái liên tục 4 giờ, gián đoạn hợp lệ, ngoại lệ 4 giờ 30; nghỉ giữa ca 11 giờ (mục tiêu) và 9 giờ (tối thiểu); trung bình 2 ngày; tháng, năm, ngoại lệ thỏa thuận 310 giờ/3.400 giờ; làm thêm 960 giờ/năm; trung bình 2 tuần 44 giờ/tuần. [E02 (#20)][i20] dựng bảng version và tham số, [E08 (#160)][i160] từng nhóm giới hạn, khóa công bố và các issue làm rõ. Các giá trị còn đánh dấu suy luận trong spec được xác nhận ở [E08-19 (#191)][i191] và [E02-13 (#48)][i48].

| Ràng buộc | Issue | SWP | Giới hạn / phần ràng buộc | Vì sao tách riêng |
|---|---|---|---|---|
| giờ lái xe tải 2024 | [E02-04 (#26)][i26] | 3 | Bảng `driver_rule_versions` thay hằng số `LIMITS`; bộ giá trị gốc theo 改善基準告示 áp dụng từ 04/2024; nhóm giờ ràng buộc `restraint_*` tách khỏi giờ làm thêm `overtime_year_min` | Nguồn là quy định pháp lý, phải là dữ liệu có version để khi quy định đổi không sửa mã; một bảng riêng để đối chiếu từng con số với bản chính thức |
| giờ lái xe tải 2024 | [E02-05 (#27)][i27] | 5 | Tham số luật gián đoạn lái liên tục (mỗi lần từ 10′, tổng từ 30′, tối đa 2 lần ngắn liên tiếp, ngưỡng gần 10′) và trung bình 2 ngày, 2 tuần | Phần luật còn nhiều điểm suy luận ([E02-13 (#48)][i48]) nên tách khỏi [E02-04 (#26)][i26] để đổi giá trị bằng phiếu master mà không động vào các giới hạn đã chắc |
| giờ lái xe tải 2024 | [E02-10 (#39)][i39] | 7 | Tuyến có version, giờ thực tế và sự kiện; version quy tắc giờ lái cố định lúc công bố | Tuyến đã công bố không bao giờ được đánh giá lại theo quy tắc mới: rủi ro pháp lý cao, kèm chuyển dữ liệu cũ nên cần kiểm thử migration riêng |
| giờ lái xe tải 2024 | [E02-13 (#48)][i48] | 1 | Chốt `break_near_min`, nhãn version bản thật và đối chiếu giá trị PREMISE §4 với bản chính thức (OPS-LAW-01) | Việc của BA và Khách hàng, không phải mã; phải xong trước khi đóng băng thiết kế để [E02-04 (#26)][i26], [E02-05 (#27)][i27] và [E08 (#160)][i160] dùng chung một giá trị |
| giờ lái xe tải 2024 | [E08-01 (#161)][i161] | 3 | Hàm thuần `checkRoute` nhận bộ tham số của một version thay cho hằng số | Khung chung mà mọi nhóm giới hạn cắm vào; kiểm thử riêng bằng test đơn vị, không đụng DB |
| giờ lái xe tải 2024 | [E08-02 (#162)][i162] | 3 | 拘束 13 giờ/ngày: vượt 13:00 chặn trừ khi có cờ 延長条件 承認済み; vượt 15:00 luôn chặn | Chỉ cần dữ liệu của một tuyến, nguồn dữ liệu đơn giản nhất; sai là cho công bố tuyến vi phạm nên có bộ test riêng |
| giờ lái xe tải 2024 | [E08-03 (#163)][i163] | 5 | Lái liên tục 4 giờ; gián đoạn hợp lệ từ 10′ mỗi lần, đủ 30′ thì reset, đoạn ngắn tối đa 2 lần liên tiếp; ngoại lệ 4 giờ 30 khi không đỗ được ở SA/PA | Thuật toán phức tạp nhất của epic với nhiều ca biên, có hai điểm còn suy luận (gộp BREAK, ngưỡng 9 phút) nên tách thành ba sub-issue để thay từng phần khi Khách hàng trả lời |
| giờ lái xe tải 2024 | [E08-04 (#167)][i167] | 3 | Nghỉ giữa ca: dưới 9 giờ chặn; từ 9 giờ đến dưới 11 giờ chỉ cảnh báo | Cần dữ liệu tuyến liền trước ([E08-05 (#168)][i168]) chứ không chỉ một tuyến; hai mức chặn/cảnh báo cần test riêng |
| giờ lái xe tải 2024 | [E08-05 (#168)][i168] | 3 | Chọn tuyến liền trước/liền sau của tài xế, chỉ trong các tuyến đã công bố | Là truy vấn dữ liệu, không phải quy tắc; cấp số liệu cho nghỉ giữa ca (9/11 giờ) và trung bình 2 ngày, dễ chọn sai tuyến nếu lẫn bản nháp |
| giờ lái xe tải 2024 | [E08-06 (#169)][i169] | 3 | Trung bình 2 ngày không quá 9 giờ/ngày, xét cả cặp (hôm trước, hôm nay) và (hôm nay, hôm sau) | Phụ thuộc dữ liệu liền kề của [E08-05 (#168)][i168], khác nguồn với nhóm trong ngày; ca biên (bằng 9 giờ) cần test riêng |
| giờ lái xe tải 2024 | [E08-07 (#170)][i170] | 6 | Gom giờ theo ngày, tháng lịch, năm lịch, 14 ngày liền kề (JST), hợp nhất giờ thực tế và kế hoạch | Nguồn dữ liệu khác hẳn các nhóm trên: cần số liệu lịch sử thực tế của tài xế, mà việc nạp dữ liệu chấm công chưa rõ ([E08-20 (#192)][i192]) |
| giờ lái xe tải 2024 | [E08-08 (#173)][i173] | 5 | Tháng 284 giờ, năm 3.300 giờ; ngoại lệ theo thỏa thuận tối đa 310 giờ/tháng, không quá 6 tháng/năm, năm tối đa 3.400 giờ | Dùng số liệu lịch sử ([E08-07 (#170)][i170]) và cờ thỏa thuận chưa có nơi lưu ([E08-20 (#192)][i192]): tách để kiểm bằng dữ liệu thử và đổi khi Khách hàng trả lời |
| giờ lái xe tải 2024 | [E08-09 (#176)][i176] | 2 | Làm thêm (時間外) tối đa 960 giờ/năm, tách khỏi giờ ràng buộc | Là nhóm giới hạn thuộc F01-07 tách riêng khỏi giờ ràng buộc; cách tính giờ làm thêm chưa được định nghĩa nên hàm nhận tổng đã tính sẵn |
| giờ lái xe tải 2024 | [E08-10 (#177)][i177] | 2 | Trung bình 2 tuần không quá 44 giờ/tuần (tổng lái 14 ngày liền kề không quá 88 giờ) | Cách tính cửa sổ 14 ngày là suy luận chờ xác nhận ([E08-19 (#191)][i191]) và cần dữ liệu lịch sử thực tế: nếu sai chỉ phải làm lại một hàm nhỏ |
| giờ lái xe tải 2024 | [E08-11 (#178)][i178] | 2 | Nối bộ đọc `DriverRuleParams` vào dịch vụ kiểm tuyến; tuyến đã công bố dùng version đã lưu | Điểm nối giữa dữ liệu version ([E02 (#20)][i20]) và hàm thuần ([E08-01 (#161)][i161]); lỗi ở đây làm tuyến cũ bị đánh giá lại theo quy tắc mới |
| giờ lái xe tải 2024 | [E08-12 (#179)][i179] | 8 | API công bố: tính lại ở server, từ chối khi còn vi phạm chặn, lưu version quy tắc và kết quả kiểm lúc công bố | Công bố một tuyến vi phạm là rủi ro pháp lý lớn nhất của epic; công bố có điều kiện chống đồng thời cần test riêng |
| giờ lái xe tải 2024 | [E08-13 (#182)][i182] | 3 | Sửa tuyến sau công bố: tạo phiên bản mới bắt buộc có lý do, phiên bản cũ giữ nguyên | Quy tắc bất biến của tuyến đã công bố, khác luồng công bố nên kiểm thử riêng |
| giờ lái xe tải 2024 | [E08-14 (#183)][i183] | 3 | Cờ 延長条件 承認済み (kéo dài 13 giờ sang tối đa 15 giờ) do R-PLN đề xuất, R-APR duyệt qua phiếu duyệt chung | Dùng cơ chế maker-checker chung ([E03-06 (#65)][i65]) và là chỗ duy nhất cho phép vượt 13 giờ, nên tách để kiểm người đề xuất khác người duyệt |
| giờ lái xe tải 2024 | [E08-15 (#184)][i184] | 3 | API đọc: danh sách tuyến, version quy tắc đang áp dụng, tổng hợp giờ của tài xế (tháng, năm, 2 tuần), lịch sử phiên bản | Chỉ đọc, không có quy tắc mới; tách để giao diện ([E08-17 (#186)][i186], [E08-18 (#190)][i190]) có hợp đồng API ổn định và để kiểm quyền đọc theo vai trò |
| giờ lái xe tải 2024 | [E08-16 (#185)][i185] | 3 | API ghi giờ thực tế của leg, chỉ thêm, nguồn DEVICE hoặc MANUAL | Là đường vào duy nhất của dữ liệu thực tế cho các giới hạn dài hạn; sửa bằng bản ghi bổ sung nên cần test bất biến riêng |
| giờ lái xe tải 2024 | [E08-17 (#186)][i186] | 7 | Màn SCR-07-02: timeline, vi phạm và cảnh báo tiếng Nhật, giờ tích lũy tháng/năm/2 tuần | Giao diện hiển thị kết quả các giới hạn trên; kiểm thử trực quan và trợ năng khác hẳn kiểm thử hàm thuần |
| giờ lái xe tải 2024 | [E08-18 (#190)][i190] | 3 | Màn SCR-07-03: nút 公開 khóa khi còn vi phạm chặn, version quy tắc, lịch sử phiên bản, sửa sau công bố | Giao diện của khóa công bố và lịch sử phiên bản, tách khỏi màn kết quả kiểm vì luồng và người dùng thao tác khác nhau |
| giờ lái xe tải 2024 | [E08-19 (#191)][i191] | 1 | Xác nhận các điểm luật còn suy luận và đối chiếu lại giá trị với bản chính thức (OPS-LAW-01) | Việc của BA và Khách hàng; kết quả có thể buộc làm lại [E08-03b (#165)][i165], [E08-08 (#173)][i173], [E08-09 (#176)][i176], [E08-10 (#177)][i177] nên theo dõi riêng |
| giờ lái xe tải 2024 | [E08-20 (#192)][i192] | 1 | Làm rõ nguồn dữ liệu giờ thực tế (chấm công), nơi lưu cờ thỏa thuận 310h/3.400h và định nghĩa giờ làm thêm | Việc của BA và Khách hàng; quyết định các giới hạn tháng, năm, làm thêm, 2 tuần có kiểm được bằng dữ liệu thật hay không |
| giờ lái xe tải 2024 | [E10-08 (#221)][i221] | 6 | E2E hai màn SCR-07-02 và SCR-07-03: hiển thị vi phạm, khóa công bố, version cố định, cờ kéo dài, sửa sau công bố | Kiểm luồng nhìn thấy trên màn, không lặp lại test đơn vị từng giới hạn ở [E08 (#160)][i160]; cần chạy trên môi trường E2E riêng với đồng hồ giả |

Tổng 25 mục (issue, hoặc sub-issue khi chỉ sub đó chịu ràng buộc), 35 mục lá, 91 SWP.

### 3.2 消費期限/賞味期限 và 日付逆転

Phân biệt hạn tiêu thụ (消費期限, chặn cứng) với hạn ngon (賞味期限, chỉ cảnh báo) và quy tắc 日付逆転 (không giao lô có hạn cũ hơn lô đã giao gần nhất cho cùng cặp khách × SKU).

| Ràng buộc | Issue | SWP | Giới hạn / phần ràng buộc | Vì sao tách riêng |
|---|---|---|---|---|
| 消費期限/賞味期限 và 日付逆転 | [E02-08 (#34)][i34] | 3 | Bút toán đảo cho phân bổ và lịch sử giao, view loại dòng đã đảo; mỗi dòng lịch sử giao chỉ đảo tối đa một lần | Là nguồn dữ liệu của kiểm 日付逆転: dòng giao đã đảo không được tính; bảng chỉ-thêm nên cần test bất biến riêng |
| 消費期限/賞味期限 và 日付逆転 | [E02-11 (#42)][i42] | 5 | Sửa `lots`, `inspections`, `orders`, `allocations`, `delivery_history` theo mô hình đích; dữ liệu cũ phải ánh xạ, không mất | Các cột hạn dùng và lịch sử giao nằm trong nhóm bảng này; migration có dữ liệu cũ nên rủi ro mất dữ liệu cao và cần kiểm riêng |
| 消費期限/賞味期限 và 日付逆転 | [E05-02 (#90)][i90] | 8 | Chuyển trạng thái lô 隔離 và 隔離解除 thường, ghi lịch sử bất biến; gỡ cách ly lô quá hạn tạm chỉ cảnh báo | Giao dịch DB đổi trạng thái là chỗ quyết định lô quá hạn có quay lại tồn khả dụng hay không; tách khỏi luồng cần duyệt ([E05-03 (#93)][i93]) |
| 消費期限/賞味期限 và 日付逆転 | [E06-01 (#105)][i105] | 6 | Khung đánh giá lô theo thứ tự loại trừ ①→⑤ và xếp FEFO/FIFO | Ghép các quy tắc hạn dùng thành một thứ tự cố định; thứ tự sai cho kết quả phân bổ khác nên có test riêng cho từng thứ tự |
| 消費期限/賞味期限 và 日付逆転 | [E06-02 (#108)][i108] | 2 | Quy tắc ①: SKU 消費期限 có hạn lô không sau ngày giao thì chặn cứng, không phụ thuộc hợp đồng; ghi sự kiện ngoại lệ bất biến | Khác 賞味期限 ở chỗ không có đường nới: một hàm thuần riêng với test biên (hạn bằng ngày giao) |
| 消費期限/賞味期限 và 日付逆転 | [E06-03 (#109)][i109] | 1 | Quy tắc: 賞味期限 chỉ cảnh báo, không chặn; giữ hay loại do quy tắc hợp đồng ở bước ④ | Nhánh ngược với 消費期限, tách để hai loại hạn không bị nhập nhằng trong cùng một hàm |
| 消費期限/賞味期限 và 日付逆転 | [E06-04 (#110)][i110] | 5 | Quy tắc ⑤: 日付逆転 theo cặp khách × SKU, bỏ qua dòng lịch sử giao đã bị đảo | Có hai phần: hàm so sánh thuần và truy vấn lần giao gần nhất; ca biên (bằng nhau, chưa có lịch sử, khách khác) cần test riêng |
| 消費期限/賞味期限 và 日付逆転 | [E06-05 (#113)][i113] | 2 | Quy tắc ④: cửa sổ giao theo hợp đồng (1/3, 1/2 vòng đời, hoặc chỉ hạn in trên nhãn) | Phụ thuộc giả định làm tròn xuống chưa được khách xác nhận (xem PREMISE.md A-29 cho Q12, Q13, Q28), tách để đổi nhanh |
| 消費期限/賞味期限 và 日付逆転 | [E06-06 (#114)][i114] | 3 | Quyết định BUSINESS_REVIEW khi hợp đồng chưa cấu hình hoặc không có hợp đồng; không áp mặc định | Là nhánh "không tự quyết" của phân bổ, an toàn hơn đoán; cần test riêng cho từng nguyên nhân |
| 消費期限/賞味期限 và 日付逆転 | [E06-09 (#119)][i119] | 8 | Hàm DB `allocate_order` tự kiểm bất biến cứng (SKU, tổng, trạng thái, hạn) và đóng đường gọi trực tiếp; API tính lại ở server | Chốt chặn cuối cùng để không phân bổ lô quá hạn dù client gửi gì; test đồng thời và khóa quyền gọi riêng |
| 消費期限/賞味期限 và 日付逆転 | [E06-11b (#127)][i127] | 5 | Panel tóm tắt, banner cảnh báo và bảng đánh giá lô: hiển thị 契約納品期限 hoặc "—", cảnh báo ⚠ 賞味期限, lý do loại và chú thích thứ tự loại trừ | Chỉ sub-issue này của màn [E06-11 (#125)][i125] hiển thị kết quả quy tắc hạn dùng ([E06-11a (#126)][i126] là danh sách đơn); tách riêng để kiểm nhãn tiếng Nhật và cảnh báo đúng với kết quả của hàm quy tắc |
| 消費期限/賞味期限 và 日付逆転 | [E10-05 (#216)][i216] | 6 | E2E màn SCR-04-01: luồng thành công và các nhánh loại trừ theo hạn dùng | Kiểm hành vi nhìn thấy trên màn và kết quả trong DB, không lặp test đơn vị của quy tắc ở [E06 (#104)][i104] |

Tổng 12 mục (issue, hoặc sub-issue khi chỉ sub đó chịu ràng buộc), 18 mục lá, 54 SWP.

### 3.3 Ngưỡng 3 dải nhiệt có version

Ngưỡng của ba dải nhiệt là dữ liệu có version và hiệu lực theo thời điểm, không còn là hằng số; mọi đánh giá nhiệt phải dùng version hiệu lực tại thời điểm đo hoặc nhập.

| Ràng buộc | Issue | SWP | Giới hạn / phần ràng buộc | Vì sao tách riêng |
|---|---|---|---|---|
| ngưỡng 3 dải nhiệt có version | [E02-03 (#23)][i23] | 6 | `temp_policy_versions` thay `zone_policies`; seed đúng ba dải của version `YUKI-TEMP-2026.04`; hàm chọn version hiệu lực theo zone và thời điểm | Ngưỡng nhiệt là dữ liệu có version để nạp được version tương lai; không chồng thời gian hiệu lực cần ràng buộc DB và test riêng |
| ngưỡng 3 dải nhiệt có version | [E04-01 (#74)][i74] | 6 | Hàm đánh giá nhiệt đo thực theo ngưỡng của version đang hiệu lực và quyết định lô nhận hoặc cách ly | Hàm thuần, kiểm bằng test đơn vị theo ngưỡng từng dải, tách khỏi API và giao diện |
| ngưỡng 3 dải nhiệt có version | [E04-02 (#77)][i77] | 8 | API nhập hàng chọn version nhiệt đang hiệu lực lúc nhập, kiểm lại ở server, ghi lô, kiểm nhập, ảnh và audit trong một giao dịch | Phần ghi dữ liệu và chống trùng khác hẳn phần quy tắc; lô bị cách ly hay nhận được quyết định ở đây |
| ngưỡng 3 dải nhiệt có version | [E04-04a (#82)][i82] | 3 | Form kiểm hàng: nhãn ngưỡng ⑧ và version ⑬ lấy từ dữ liệu trả về ([E04-06 (#86)][i86]), không viết cứng; ⑨ chỉ liệt kê vị trí thuộc vùng nhiệt của SKU | Chỉ sub-issue này của màn [E04-04 (#81)][i81] hiển thị ngưỡng và version nhiệt; tách riêng để kiểm rằng giao diện không cứng hóa ngưỡng |
| ngưỡng 3 dải nhiệt có version | [E04-06 (#86)][i86] | 2 | API đọc trả ngưỡng của version đang hiệu lực cho từng vùng nhiệt cho form kiểm hàng | Form hiển thị cùng ngưỡng mà server dùng; tách để lộ ngưỡng đúng version và không để client tự cứng hóa |
| ngưỡng 3 dải nhiệt có version | [E06-08 (#118)][i118] | 3 | Nhật ký quyết định phân bổ lưu version chính sách nhiệt, version hợp đồng, version quy tắc | Truy vết được vì sao một lô được hoặc bị loại ở thời điểm đó, kể cả khi ngưỡng đổi sau này |
| ngưỡng 3 dải nhiệt có version | [E07-04 (#136)][i136] | 3 | Hàm thuần chọn version ngưỡng theo thời điểm từng lần đo rồi gom các lần vượt ngưỡng thành đợt | Đợt vắt qua ngày hiệu lực của hai version là ca biên riêng (xem PREMISE.md H-09) |
| ngưỡng 3 dải nhiệt có version | [E07-07 (#139)][i139] | 6 | Luồng nhập logger kiểm file, đánh giá nhiệt và tạo alarm trong một giao dịch | Đánh giá theo version tại thời điểm đo; giao dịch toàn bộ nên cần test không để dữ liệu nửa chừng |
| ngưỡng 3 dải nhiệt có version | [E10-03 (#212)][i212] | 1 | Bộ file CSV logger mẫu, gồm file vượt ngưỡng 冷蔵 (5,6 và 6,4 ℃) và file vắt qua ngày hiệu lực của hai version chính sách | Dữ liệu thử dùng chung cho test đơn vị, tích hợp và E2E của ngưỡng nhiệt |
| ngưỡng 3 dải nhiệt có version | [E10-06 (#219)][i219] | 3 | E2E màn SCR-02-02: nhiệt đo ngoài ngưỡng vào cách ly và các nhánh kiểm hàng | Kiểm luồng trên giao diện, không lặp test đơn vị của hàm đánh giá nhiệt |
| ngưỡng 3 dải nhiệt có version | [E10-09 (#224)][i224] | 6 | E2E màn SCR-08-01 và SCR-08-02: nhập logger, chống trùng, sinh alarm, đồng hồ review 15 phút | Kiểm luồng trên giao diện với đồng hồ giả; test đơn vị của hàm phân tích và đánh giá nằm ở [E07 (#132)][i132] |

Tổng 11 mục (issue, hoặc sub-issue khi chỉ sub đó chịu ràng buộc), 16 mục lá, 47 SWP.

## 4. Chỗ hở hoặc mâu thuẫn của spec LAB-4 phát hiện khi break

Có 84 mục, đánh số theo thứ tự duyệt epic [E01 (#1)][i1] → [E10 (#207)][i207] và trong mỗi epic theo thứ tự ghi nhận. Cột Xử lý bắt đầu bằng một trong các dạng: `đã sửa thiết kế (PREMISE.md S-xx)`, `giả định (PREMISE.md A-xx)` hoặc `giả định (PREMISE.md H-xx)`, `tạo issue làm rõ (Exx-xx)`, `để mở`. Với `tạo issue làm rõ`, giả định tạm trong lúc chờ ghi ở hàng `A-` được dẫn kèm.

| # | Epic | Spec | Chỗ hở / mâu thuẫn | Xử lý |
|---|---|---|---|---|
| 01 | [E01 (#1)][i1] | adr/ADR-007-hosting-prototype-vs-aws-tokyo.md (bảng Truy cập dữ liệu) | Lớp truy cập dữ liệu mới ghi là 'ví dụ ORM/query builder, chưa chọn'. | giả định (PREMISE.md H-01) |
| 02 | [E01 (#1)][i1] | adr/ADR-007-hosting-prototype-vs-aws-tokyo.md (bảng Ứng dụng), architecture/architecture.md §6 | Nơi chạy ứng dụng trên AWS ghi là 'container hoặc dịch vụ ứng dụng, chưa chốt'. | giả định (PREMISE.md H-02) |
| 03 | [E01 (#1)][i1] | architecture/architecture.md §6 (Sao lưu / DR) | Spec không nêu RPO/RTO hay thời gian giữ bản sao lưu. | để mở (PREMISE.md A-01): mọi con số RPO/RTO đặt ra bây giờ đều là con số tự nghĩ ra, chưa có yêu cầu nào để dựa |
| 04 | [E01 (#1)][i1] | architecture/architecture.md §6 (Lưu file: khóa chống sửa cho file gốc/archive [Suy luận]) | Không nêu thời hạn giữ và chế độ khóa của object storage. | để mở (PREMISE.md A-02): thời hạn giữ là quyết định pháp lý/vận hành của Khách hàng, spec không có cơ sở để chọn |
| 05 | [E02 (#20)][i20] | database/data-model-target.md §3 (dòng Đếm) | Dòng đếm ghi 24 bảng thêm mới ở phần tổng nhưng cộng chi tiết trong ngoặc ra 23; tổng 39 chỉ khớp khi có 24 bảng mới. | đã sửa thiết kế (PREMISE.md S-01) |
| 06 | [E02 (#20)][i20] | database/data-model-target.md §4.2 (driver_rule_versions) so với rules/business-rules.md §4.1, §6 | Business-rules nói cần thêm `break_near_min` và gọi cột trung bình 2 tuần là `drive_avg2week_min`, còn data-model-target dùng `drive_avg2week_per_week_min` và chưa có `break_near_min`. | đã sửa thiết kế (PREMISE.md S-02) |
| 07 | [E02 (#20)][i20] | rules/business-rules.md §4.1; PREMISE.md §4 (Ngắt lái liên tục) | Ngưỡng dưới của gián đoạn ngắn và cách tính cửa sổ 14 ngày chưa chốt, chờ xác nhận ở OPS-LAW-01. | tạo issue làm rõ ([E02-13 (#48)][i48]); giả định tạm: PREMISE.md A-03 |
| 08 | [E02 (#20)][i20] | database/data-model-target.md §4.2 (driver_rule_versions); rules/business-rules.md §6 | Nhãn version giờ lái của bản thật chưa có; prototype dùng nhãn 'KAIZEN-KIJUN-2024.04 (prototype)'. | giả định (PREMISE.md A-04) |
| 09 | [E02 (#20)][i20] | database/data-model-target.md §4.2 (temp_policy_versions, change_request_id) | Spec không nói bộ ngưỡng khởi tạo ban đầu đi qua phiếu đổi master như thế nào. | giả định (PREMISE.md A-05) |
| 10 | [E02 (#20)][i20] | database/data-model-target.md §4.3 (locations); rules/business-rules.md BR-QC-01 | Khi gỡ cách ly, prototype dùng ánh xạ cứng C-Q-01 sang C-01-01 và F-Q-01 sang F-01-01, còn `locations` đích không có cột chỉ vị trí đích. | để mở (PREMISE.md A-06): đây là quyết định của luồng gỡ cách ly ở [E05 (#88)][i88], không phải của bảng master; [E05 (#88)][i88] có giả định tạm riêng (xem hàng A-21) |
| 11 | [E02 (#20)][i20] | database/data-model-target.md §4.7 (route_versions.extension_count) | Giới hạn số lần kéo dài của tài xế chưa rõ [Giả định Q21]. | để mở (PREMISE.md A-07): Khách hàng chưa trả lời Q21, con số giới hạn không có nguồn |
| 12 | [E02 (#20)][i20] | rules/business-rules.md §4.1 (ngoại lệ 4h30) so với database/data-model-target.md §4.7 | Cờ 'không đỗ được ở SA/PA' được mô tả gắn ở leg DRIVE nhưng `route_legs` đích không có cột nào cho cờ này. | đã sửa thiết kế (PREMISE.md S-03) |
| 13 | [E02 (#20)][i20] | database/data-model-target.md §5 (lots: supplier thành supplier_code) | Spec không nói cách ánh xạ giá trị text tự do của `lots.supplier` (kể cả giá trị thay thế '（未入力）') sang bảng `suppliers`. | giả định (PREMISE.md A-08) |
| 14 | [E02 (#20)][i20] | database/data-model-target.md §4.8 (audit_events: hash chuỗi [Suy luận]) | Chuỗi hash toàn bảng buộc mọi lần ghi audit xếp hàng tuần tự; spec không nói phạm vi chuỗi. | giả định (PREMISE.md H-03) |
| 15 | [E02 (#20)][i20] | database/data-model-target.md §4.8 (idempotency_keys.expires_at) | Thời hạn giữ khóa idempotency không được nêu. | giả định (PREMISE.md A-09) |
| 16 | [E02 (#20)][i20] | adr/ADR-003-versioned-thresholds-as-data.md (vòng đời created, review, active, retired) so với database/data-model-target.md §4.2 | ADR liệt kê vòng đời bốn trạng thái, còn data-model-target thêm REJECTED [Suy luận từ SCR-01-08]. | đã sửa thiết kế (PREMISE.md S-04) |
| 17 | [E03 (#49)][i49] | database/data-model-target.md §4.1 (app_users.id và idp_subject) | Spec ghi `id uuid` là sub của IdP đồng thời có cột `idp_subject` riêng; hai điều này mâu thuẫn vì sub của IdP thường không phải uuid. | đã sửa thiết kế (PREMISE.md S-05) |
| 18 | [E03 (#49)][i49] | database/data-model-target.md §4.1 (role_permissions.permission_code) | Danh mục mã quyền chưa được định nghĩa trong permissions-matrix. | giả định (PREMISE.md A-10) |
| 19 | [E03 (#49)][i49] | adr/ADR-006-rbac-maker-checker.md (Quyết định 5) | Vai trò ánh xạ từ nhóm của IdP hay từ bảng người dùng nội bộ chưa chốt. | giả định (PREMISE.md H-04) |
| 20 | [E03 (#49)][i49] | permissions/permissions-matrix.md §7 (MFA) | Danh sách vai trò đặc quyền chỉ là đề xuất R-ADM, R-APR, R-IT [Suy luận]; spec cũng không nói MFA do IdP hay hệ thống thực hiện. | giả định (PREMISE.md A-11) |
| 21 | [E03 (#49)][i49] | permissions/permissions-matrix.md §6, §7 (phiên ngắn trên thiết bị dùng chung) | Không nêu thời hạn phiên cho từng loại thiết bị. | giả định (PREMISE.md A-12) |
| 22 | [E03 (#49)][i49] | permissions/permissions-matrix.md §4 (dòng Gỡ cách ly) so với database/data-model-target.md §4.4 (approval_requests) | Ma trận ghi R-MGR duyệt gỡ cách ly lô sai lệch mức cao, còn data-model-target ghi vai trò duyệt của `approval_requests` là R-APR. | đã sửa thiết kế (PREMISE.md S-06) |
| 23 | [E03 (#49)][i49] | permissions/permissions-matrix.md §8 (mục 1: Trưởng kho, Quản lý tồn có là vai trò riêng không) | Chưa rõ có tách vai trò khỏi R-MGR hay không. | để mở (PREMISE.md A-13): câu trả lời là quyết định tổ chức của Khách hàng; đã dựng sao cho cả hai đáp án đều rẻ |
| 24 | [E03 (#49)][i49] | permissions/permissions-matrix.md §4 (SCR-01-08, SCR-11-01); §1 (SCR-00-02) | Ba màn này chỉ có mô tả ở mức LAB-1, không có screen spec chi tiết hay wireframe. | giả định (PREMISE.md A-14) |
| 25 | [E03 (#49)][i49] | database/data-model-target.md §4.2 (master_change_requests.entity_type: SKU, CUSTOMER, LOCATION, SUPPLIER) | Bốn loại master này không có bảng version, nhưng spec vẫn cho đi qua phiếu duyệt. | giả định (PREMISE.md A-15) |
| 26 | [E04 (#73)][i73] | screens/SCR-02-02-inbound-inspection.md §3 ⑯ và Implementation Mapping; database/data-model-target.md §4.4 | Screen spec nói data-model-target chỉ có một cột photo_key và bảng cho nhiều ảnh chưa thiết kế, nhưng data-model-target §4.4 đã có inspection_photos. | đã sửa thiết kế (PREMISE.md S-07) |
| 27 | [E04 (#73)][i73] | screens/SCR-02-02-inbound-inspection.md §3 ③ so với database/data-model-target.md §5 (lots.supplier_code) | Screen spec để ③ là ô nhập tay, trong khi mô hình đích đã thay lots.supplier bằng supplier_code khóa ngoại sang suppliers. | đã sửa thiết kế (PREMISE.md S-08) |
| 28 | [E04 (#73)][i73] | screens/SCR-02-02-inbound-inspection.md §6 (ô ④ 'toàn hệ thống') so với database/data-model-target.md §5 | Screen spec nói lot_code duy nhất toàn hệ thống, mô hình đích đổi thành duy nhất theo (supplier_code, sku_id, lot_code); hai chỗ mâu thuẫn. | đã sửa thiết kế (PREMISE.md S-09) |
| 29 | [E04 (#73)][i73] | screens/SCR-02-02-inbound-inspection.md §6 (LOT_ALREADY_EXISTS 409) so với database/data-model-target.md §4.8 và F02-04 | Spec chỉ nói thử lại trả 409, mô hình đích lại có idempotency_keys 'trả kết quả cũ'; không nói endpoint nhập hàng dùng cơ chế nào. | đã sửa thiết kế (PREMISE.md S-10) |
| 30 | [E04 (#73)][i73] | screens/SCR-02-02-inbound-inspection.md §3 ⑮ (nhãn và bộ giá trị 包装), ⑯ (số ảnh) | Bộ giá trị 包装 và giới hạn ảnh đều đánh dấu [Suy luận], chờ BA/khách xác nhận (Q27) nhưng quyết định hình dạng cột dữ liệu và validation. | tạo issue làm rõ ([E04-07 (#87)][i87]); giả định tạm: PREMISE.md A-16 |
| 31 | [E04 (#73)][i73] | database/prototype-vs-design-gaps.md GAP-22 | GAP-22 nói thêm check DB và kiểm ngày JST nhưng 'ngưỡng cảnh báo hỏi khách'; chưa rõ lô 期限日 đã quá hạn bị chặn hay chỉ cảnh báo. | tạo issue làm rõ ([E04-07 (#87)][i87]); giả định tạm: PREMISE.md A-17 |
| 32 | [E04 (#73)][i73] | database/data-model-target.md §4.4 (lot_status_events) | Spec nói mỗi lần QC RELEASE/SCRAP ghi một dòng lịch sử, không nói lô mới tạo khi nhập (nhất là lô vào QUARANTINE ngay) có dòng khởi tạo hay không. | đã sửa thiết kế (PREMISE.md S-11) |
| 33 | [E04 (#73)][i73] | screens/SCR-02-02-inbound-inspection.md §3 ⑰ [Giả định Q04] | Spec chỉ nói GS1-128 chứa lô và hạn, không nêu mã định danh nào, cũng không nói hạn trong mã là 賞味期限 hay 消費期限. | giả định (PREMISE.md A-18) |
| 34 | [E04 (#73)][i73] | screens/SCR-02-02-inbound-inspection.md §4 (ZONE_MISMATCH) và §3 ⑱ | Ngoại lệ vùng nhiệt đã duyệt (仮温度帯, Q15) làm vị trí được lệch vùng SKU, nhưng SCR-02-04 chưa có spec nên chưa biết ticket ảnh hưởng thế nào lên kiểm hàng. | để mở (PREMISE.md A-19): chưa có spec SCR-02-04 nên chưa biết phiếu ngoại lệ tác động thế nào lên kiểm hàng; mở lại khi có spec |
| 35 | [E05 (#88)][i88] | screens/SCR-03-06-inventory-status-change.md §3 ⑮ và §4.1 | Spec chỉ cảnh báo khi lô đang gắn đơn phân bổ bị chuyển 隔離 hoặc 廃棄, không nói phân bổ và đơn đó được xử lý thế nào. | tạo issue làm rõ ([E05-07 (#103)][i103]); giả định tạm: PREMISE.md A-20 |
| 36 | [E05 (#88)][i88] | screens/SCR-03-06-inventory-status-change.md Implementation Mapping (số lượng hủy, Q22); database/data-model-target.md §4.4 | 廃棄 được hiểu là số lượng đã duyệt hủy, nhưng không nói hủy từng phần hay cả lô; prototype đặt qty_available về 0. | giả định (PREMISE.md H-05); tạm trong lúc chờ làm rõ ở [E05-07 (#103)][i103] |
| 37 | [E05 (#88)][i88] | screens/SCR-03-06-inventory-status-change.md §4 Interaction Notes, Prototype khác thiết kế điểm 7 | Vị trí lô sau gỡ cách ly đang là bảng cứng C-Q-01→C-01-01, F-Q-01→F-01-01; thiết kế đích dùng locations nhưng F03-02 (đề xuất vị trí) chưa thiết kế. | tạo issue làm rõ ([E05-07 (#103)][i103]); giả định tạm: PREMISE.md A-21 |
| 38 | [E05 (#88)][i88] | database/prototype-vs-design-gaps.md GAP-32 | Spec nói cảnh báo hoặc chặn khi gỡ cách ly lô quá hạn và 'mức chặn hỏi khách', chưa chốt. | tạo issue làm rõ ([E05-07 (#103)][i103]); giả định tạm: PREMISE.md A-22 |
| 39 | [E05 (#88)][i88] | screens/SCR-03-06-inventory-status-change.md §4.2; database/data-model-target.md §4.5 (deviation_cases, deviation_case_lots) | 'Ca sai lệch mức cao' quyết định ai duyệt gỡ cách ly, nhưng quản lý ca (SCR-08-03) chưa có spec chi tiết nên chưa biết cách xác định lô thuộc ca mức cao. | giả định (PREMISE.md A-23) |
| 40 | [E05 (#88)][i88] | database/data-model-target.md §3 (lots: trạng thái HOLD suy từ deviation_case_lots) so với screens/SCR-03-06-inventory-status-change.md §4.1 | Mô hình đích nói lô có thể ở HOLD (suy từ ca sai lệch) nhưng bảng chuyển trạng thái chỉ có 可用, 隔離中, 廃棄; không nói HOLD có cho 隔離 hoặc 廃棄 trực tiếp không. | giả định (PREMISE.md A-24) |
| 41 | [E05 (#88)][i88] | database/data-model-target.md §4.4 (approval_requests) so với permissions/permissions-matrix.md §4 | approval_requests không có cột nhóm người duyệt, trong khi ⑬ cho chọn R-MGR hoặc R-APR; chưa nói ai quyết định nhóm duyệt. | đã sửa thiết kế (PREMISE.md S-12) |
| 42 | [E06 (#104)][i104] | screens/SCR-04-01-allocation.md §4.1 (③ status = AVAILABLE) so với database/data-model-target.md §3 (lots: HOLD suy từ deviation_case_lots) và §4.5 | Mô hình đích nói lô thuộc ca sai lệch đang mở là HOLD và không được phân bổ, nhưng thứ tự loại trừ chỉ có ③ trạng thái khác AVAILABLE; HOLD không phải giá trị cột nên có thể lọt qua. | đã sửa thiết kế (PREMISE.md S-13) |
| 43 | [E06 (#104)][i104] | rules/business-rules.md §7 BR-OR-01; screens/SCR-04-01-allocation.md §3 ㉔ [Giả định Q10] | Spec nói chốt đơn 11:00 và 16:00 nhưng không nói ngày áp dụng so với ngày giao, slot gắn theo đơn hay theo chuyến, và đơn lập sau giờ chốt xử lý ra sao. | tạo issue làm rõ ([E06-13 (#131)][i131]); giả định tạm: PREMISE.md A-25 |
| 44 | [E06 (#104)][i104] | screens/SCR-04-01-allocation.md §3 ㉒ và Implementation Mapping (POST /api/approvals/{id}/decide) so với database/data-model-target.md §4.4 | Spec nói R-APR duyệt qua API duyệt chung, nhưng approval_requests chỉ liệt kê entity LOT, ROUTE_VERSION…, còn allocation_reversals tự có requested_by/approved_by mà không có trạng thái chờ. | đã sửa thiết kế (PREMISE.md S-14) |
| 45 | [E06 (#104)][i104] | screens/SCR-04-01-allocation.md §4 (Prototype khác thiết kế điểm 2); permissions/permissions-matrix.md §4 (Duyệt phân bổ lại sau chốt đơn) | Phiếu duyệt nói 'duyệt phân bổ lại sau chốt', còn screen spec nói 'duyệt rồi giải phóng + phân bổ lại'; không rõ duyệt vào bước nào và đơn quay về trạng thái nào (OPEN hay ALLOCATION_RELEASED). | giả định (PREMISE.md H-06); tạm trong lúc chờ làm rõ ở [E06-13 (#131)][i131] |
| 46 | [E06 (#104)][i104] | screens/SCR-04-01-allocation.md §4 (Prototype khác thiết kế điểm 3) và §8 (SCR-04-02, SCR-01-03) | Đơn 業務レビュー保留 chỉ có đường quay lại OPEN qua SCR-04-02 và cấu hình ở SCR-01-03, cả hai chưa có spec chi tiết; nếu không có thì đơn kẹt vĩnh viễn. | để mở (PREMISE.md A-26): đường thoát khỏi trạng thái này thuộc hai màn chưa được thiết kế, dựng tạm sẽ phải tự bịa luồng nghiệp vụ |
| 47 | [E06 (#104)][i104] | database/data-model-target.md §4.2 (agreement_versions) và §5 (allocations.decision.agreementVersion) | Có nhiều version hợp đồng theo thời gian nhưng không nói chọn version tại thời điểm nào (lúc phân bổ, lúc đặt đơn hay theo 納品日). | giả định (PREMISE.md H-07) |
| 48 | [E06 (#104)][i104] | rules/business-rules.md §6 (dòng 'Quy tắc phân bổ': ghi version thuật toán vào decision) | Spec yêu cầu ghi version thuật toán nhưng không nói định dạng hoặc nơi quản lý giá trị đó. | giả định (PREMISE.md A-27) |
| 49 | [E06 (#104)][i104] | database/prototype-vs-design-gaps.md GAP-24; rules/business-rules.md §1 (F04-02 'chặn phân bổ và giao') | F04-02 yêu cầu chặn cả lúc giao, nhưng bước giao (POD, F06) không thuộc epic nào trong đợt này nên 日付逆転 và hạn dùng không được kiểm lại giữa lúc phân bổ và lúc giao. | để mở (PREMISE.md A-28): bước giao không nằm trong epic nào của đợt này, và GAP-24 còn hỏi Khách hàng có chấp nhận cảnh báo thay vì chặn; cần quyết ở nhóm POD |
| 50 | [E06 (#104)][i104] | screens/SCR-04-01-allocation.md §4 (Prototype khác thiết kế điểm 8) | Prototype loại lô SCRAPPED khỏi truy vấn nên không hiện ở ⑭; thiết kế đích 'nên hiện với lý do' nhưng không có mã loại trừ cho trạng thái này. | đã sửa thiết kế (PREMISE.md S-15) |
| 51 | [E06 (#104)][i104] | PREMISE.md §5 (Q12, Q13, Q28); rules/business-rules.md §1, §2 | Ba quy tắc cốt lõi (làm tròn xuống cửa sổ giao, hạn bằng nhau vẫn giao, 'đến hạn' là hạn ≤ ngày giao) vẫn là giả định chờ khách. | giả định (PREMISE.md A-29) |
| 52 | [E07 (#132)][i132] | screens/SCR-08-02-alarm-queue.md §4 'Alarm ngoài giờ dịch vụ' | Giờ dịch vụ 06:00–22:00 JST và câu '時間外' chỉ là mặc định suy luận; Q02 chưa có trả lời. | tạo issue làm rõ ([E07-20 (#159)][i159]); giả định tạm: PREMISE.md A-30 |
| 53 | [E07 (#132)][i132] | screens/SCR-08-01-logger-import.md §6 | Giới hạn 5 MB, chỉ UTF-8, mẫu tên file logger-{mã}-{yyyymmdd}.csv, timestamp không offset coi là JST đều là mặc định chờ xác nhận. | tạo issue làm rõ ([E07-20 (#159)][i159]); giả định tạm: PREMISE.md A-31 |
| 54 | [E07 (#132)][i132] | database/data-model-target.md §4.5 deviation_cases | Liệt kê 8 trạng thái nhưng không nêu bảng chuyển hợp lệ và không định nghĩa 3 mức độ (Q14); BR-HA-01 chỉ nói mọi mức QC duyệt, mức cao thêm quản lý. | tạo issue làm rõ ([E07-20 (#159)][i159]); giả định tạm: PREMISE.md A-32 |
| 55 | [E07 (#132)][i132] | adr/ADR-008-logger-csv-import-hash-dedup.md Hệ quả | Ràng buộc duy nhất (logger, first_at) chỉ là đề xuất suy luận; không nói xử lý khi một đợt vượt ngưỡng kéo dài thêm ở file xuất lại. | giả định (PREMISE.md H-08) |
| 56 | [E07 (#132)][i132] | rules/business-rules.md §3 (peak) và GAP-20 | Không nói cách gom khi các lần đo liên tiếp vượt ngưỡng ở hai hướng, hoặc khi đợt vắt qua ngày hiệu lực của hai version chính sách. | giả định (PREMISE.md H-09) |
| 57 | [E07 (#132)][i132] | database/data-model-target.md (39 bảng) và rules/business-rules.md §6 | SLA review và giờ dịch vụ cần tham số cấu hình có version nhưng mô hình đích không có bảng nào cho việc này (GAP-23 chỉ gợi ý bảng cấu hình chung). | đã sửa thiết kế (PREMISE.md S-16) |
| 58 | [E08 (#160)][i160] | rules/business-rules.md §4.1 và PREMISE.md §4 'Ngắt lái liên tục' | Ngưỡng dưới của gián đoạn ngắn (break_near_min = 9) chỉ là mặc định suy luận; PREMISE chỉ nêu 5 phút không hợp lệ và 9 phút hợp lệ. Cũng chưa chốt việc gộp BREAK liền kề thành một đoạn. | tạo issue làm rõ ([E02-13 (#48)][i48], [E08-19 (#191)][i191]); giả định tạm: PREMISE.md A-33 |
| 59 | [E08 (#160)][i160] | screens/SCR-07-02-driver-hours-check.md §4 L1a | Cờ 'không đỗ được ở SA/PA' do R-PLN ghi kèm lý do, không có bước duyệt, là mặc định suy luận. | giả định (PREMISE.md A-34) |
| 60 | [E08 (#160)][i160] | rules/business-rules.md §4 BR-DH-16, screens/SCR-07-02 L10 | Cách tính cửa sổ 14 ngày (tổng lái 14 ngày liền kề kết thúc ở ngày tuyến không quá 88h) và mã vi phạm TWO_WEEK_AVG đều là suy luận. | tạo issue làm rõ ([E08-19 (#191)][i191]); giả định tạm: PREMISE.md A-35 |
| 61 | [E08 (#160)][i160] | screens/SCR-07-02-driver-hours-check.md §4 L7, L8, L9, L10 | Giới hạn tháng, năm, làm thêm, 2 tuần ghi 'Chặn [Suy luận]' và không có mã vi phạm cho L7, L8, L9. | giả định (PREMISE.md A-36) |
| 62 | [E08 (#160)][i160] | screens/SCR-07-02-driver-hours-check.md §4 L3a, rules/business-rules.md BR-DH-03 | Giới hạn số lần kéo dài 13h sang 15h trong kỳ chờ Q21, hệ thống mới có cờ boolean. | để mở (PREMISE.md A-37): Khách hàng chưa trả lời Q21, con số giới hạn không có nguồn |
| 63 | [E08 (#160)][i160] | rules/business-rules.md §4 BR-DH-10…13, 16 và GAP-06 | Không nêu dữ liệu giờ thực tế đến từ đâu (chỉ có bảng route_leg_actuals với nguồn DEVICE hoặc MANUAL) và không có đặc tả nạp dữ liệu chấm công. | tạo issue làm rõ ([E08-20 (#192)][i192]); giả định tạm: PREMISE.md A-38 |
| 64 | [E08 (#160)][i160] | screens/SCR-07-02-driver-hours-check.md §4 L7 'tuyến không gắn thỏa thuận' | Nhắc cờ thỏa thuận cho mức 310h/3.400h nhưng mô hình dữ liệu đích không có cột hay bảng lưu cờ này. | tạo issue làm rõ ([E08-20 (#192)][i192]); giả định tạm: PREMISE.md A-39 |
| 65 | [E08 (#160)][i160] | rules/business-rules.md §4 BR-DH-13 | Giờ làm thêm (時間外) được nêu tách khỏi giờ ràng buộc nhưng không định nghĩa cách tính từ dữ liệu giờ làm. | tạo issue làm rõ ([E08-20 (#192)][i192]); giả định tạm: PREMISE.md A-40 |
| 66 | [E08 (#160)][i160] | rules/business-rules.md §6 và database/prototype-vs-design-gaps.md GAP-06 | Hai spec đặt hai tên cột khác nhau cho ngưỡng 44h/tuần: drive_avg2week_min (business-rules §6, SCR-07-02) và drive_avg2week_per_week_min (data-model-target §4.2, GAP-06). | đã sửa thiết kế (PREMISE.md S-02) |
| 67 | [E08 (#160)][i160] | database/data-model-target.md §4.7 route_versions và database/prototype-vs-design-gaps.md GAP-31 | GAP-31 yêu cầu lưu kết quả kiểm theo version nhưng route_versions không có cột để lưu. | đã sửa thiết kế (PREMISE.md S-17) |
| 68 | [E08 (#160)][i160] | rules/business-rules.md §4 BR-DH-09 | Prototype ghi 'chưa xét cặp ngày với ngày sau' nhưng không nói thiết kế đích có xét hay không. | giả định (PREMISE.md A-41) |
| 69 | [E08 (#160)][i160] | screens/SCR-07-02-driver-hours-check.md Prototype khác thiết kế 8 | Timeline cố định 04:00–24:00 làm tuyến qua nửa đêm bị cắt, spec không nói thiết kế đích cho trục thời gian. | giả định (PREMISE.md A-42) |
| 70 | [E08 (#160)][i160] | database/data-model-target.md §4.7 route_leg_actuals | Không nêu vai trò nào được ghi giờ thực tế và ai là nguồn DEVICE. | giả định (PREMISE.md A-43) |
| 71 | [E08 (#160)][i160] | screens/SCR-07-03-route-publish.md Technical Appendix, PREMISE.md D-06 | Vai trò duyệt cờ 延長条件 là R-APR chỉ ở mức suy luận vì Q21 chưa trả lời. | giả định (PREMISE.md A-44) |
| 72 | [E09 (#193)][i193] | screens/SCR-09-01-trace-search.md §4.1 (khóa 仕入先: chứa chuỗi trên lots.supplier) so với database/data-model-target.md §5 (lots.supplier_code → suppliers) | Mô hình đích thay lots.supplier bằng supplier_code khóa ngoại nên 'chứa chuỗi trên lots.supplier' không còn cột để so khớp. | giả định (PREMISE.md A-45) |
| 73 | [E09 (#193)][i193] | screens/SCR-09-01-trace-search.md §4 (Prototype khác thiết kế điểm 4) và §5 (partial) | Thiết kế đích bỏ giới hạn 20 và thêm phân trang nhưng không nói thứ tự kết quả và kích thước trang. | đã sửa thiết kế (PREMISE.md S-18) |
| 74 | [E09 (#193)][i193] | screens/SCR-09-01-trace-search.md §3 ⑦-5 và §7.1 (R-SLS ẩn nhà cung cấp [Suy luận]) | Việc ẩn nhà cung cấp với R-SLS chỉ là suy luận, 'chưa có nguồn, cần xác nhận' nhưng quyết định hình dạng phản hồi API. | tạo issue làm rõ ([E09-06 (#206)][i206]); giả định tạm: PREMISE.md A-46 |
| 75 | [E09 (#193)][i193] | screens/SCR-09-01-trace-search.md §3 ⑭ (nhãn 連携切れ) và §6 (các câu tiếng Nhật [Suy luận]) | Nhãn và câu thông báo là đề xuất chờ BA/khách duyệt. | tạo issue làm rõ ([E09-06 (#206)][i206]); giả định tạm: PREMISE.md A-47 |
| 76 | [E09 (#193)][i193] | screens/SCR-09-01-trace-search.md §4.2 (điều kiện đơn SHIPPED không có dòng nhận) và Implementation Mapping | Spec so 'dòng nhận cho lô đó' nhưng không nói delivery_history liên kết tới lô bằng cột nào (mô hình đích chỉ nêu pod_ref, customer, SKU). | giả định (PREMISE.md A-48) |
| 77 | [E09 (#193)][i193] | database/data-model-target.md §5 (lots: unique theo supplier_code, sku_id, lot_code) so với screens/SCR-09-01-trace-search.md §4.1 | Khi mã lô chỉ duy nhất theo nhà cung cấp và SKU, tìm theo mã lô có thể trả nhiều lô cùng mã; spec chưa nói cách phân biệt khi truy xuất để thu hồi. | đã sửa thiết kế (PREMISE.md S-19) |
| 78 | [E10 (#207)][i207] | architecture/architecture.md §7 và §6 'Sao lưu/DR' | Bảng NFR chỉ nêu SEC, AUD, OPS, LOC, ACC dạng mô tả; không có số đo hiệu năng, khả dụng hay thời gian khôi phục, và NFR-ACC-01 không nêu chuẩn cụ thể. | tạo issue làm rõ ([E10-23 (#248)][i248]); giả định tạm: PREMISE.md A-49 |
| 79 | [E10 (#207)][i207] | rules/business-rules.md §8 (TC-AL, TC-DH và seed theo ngày D) | Kết quả mong đợi tính theo ngày chạy D và mốc 15 phút của alarm, nhưng spec chỉ nói tầng API đọc đồng hồ, không nêu cách thay đồng hồ khi test. | giả định (PREMISE.md A-50) |
| 80 | [E10 (#207)][i207] | rules/business-rules.md §8.4 TC-DH-08 | Ca tháng/năm/làm thêm/2 tuần chỉ nêu 'vượt giá trị §4', không có đầu vào và kết quả mong đợi cụ thể, và cần giờ thực tế (F07-07). | để mở (PREMISE.md A-51): test case không có đầu vào/kết quả cụ thể và phụ thuộc dữ liệu giờ thực tế chưa có nguồn |
| 81 | [E10 (#207)][i207] | rules/business-rules.md §8 và repo bản mẫu (supabase/seed.sql) | Spec chỉ tóm tắt dữ liệu seed qua test case; số liệu đầy đủ (lô, hợp đồng, tuyến) nằm trong bản mẫu. | giả định (PREMISE.md A-52) |
| 82 | [E10 (#207)][i207] | architecture/architecture.md §7 NFR-OPS-01 (F11-11) | Chỉ nêu metrics, log có cấu trúc, trace, alert, runbook chung chung; không có danh sách metric, ngưỡng cảnh báo hay kênh nhận. | giả định (PREMISE.md A-53) |
| 83 | [E10 (#207)][i207] | PREMISE.md §2 và screens/screen-flow.md | Bộ thiết kế không có kế hoạch UAT hay tiêu chí chấp nhận của Khách hàng. | giả định (PREMISE.md A-54) |
| 84 | [E10 (#207)][i207] | architecture/architecture.md §6 'Quan sát' và backlog [E01 (#1)][i1] | Kiến trúc nêu metrics, trace, alert, runbook nhưng nền tảng [E01 (#1)][i1] không có issue dựng hạ tầng thu thập metrics và cảnh báo. | giả định (PREMISE.md A-55) |

Đếm theo cột Xử lý: 20 mục `đã sửa thiết kế`, 36 mục `giả định`, 18 mục `tạo issue làm rõ`, 10 mục `để mở`. Trong 36 mục `giả định` có 9 mục dẫn nhãn H-, 27 mục dẫn nhãn A-.

<!-- issue-links -->

[i1]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/1
[i2]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/2
[i4]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/4
[i5]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/5
[i9]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/9
[i10]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/10
[i13]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/13
[i16]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/16
[i17]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/17
[i20]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/20
[i21]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/21
[i22]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/22
[i23]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/23
[i26]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/26
[i27]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/27
[i30]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/30
[i31]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/31
[i34]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/34
[i35]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/35
[i39]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/39
[i42]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/42
[i45]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/45
[i48]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/48
[i49]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/49
[i50]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/50
[i52]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/52
[i53]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/53
[i56]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/56
[i59]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/59
[i60]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/60
[i62]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/62
[i65]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/65
[i68]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/68
[i71]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/71
[i72]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/72
[i73]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/73
[i74]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/74
[i77]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/77
[i80]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/80
[i81]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/81
[i82]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/82
[i85]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/85
[i86]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/86
[i87]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/87
[i88]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/88
[i89]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/89
[i90]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/90
[i93]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/93
[i96]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/96
[i99]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/99
[i100]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/100
[i103]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/103
[i104]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/104
[i105]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/105
[i108]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/108
[i109]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/109
[i110]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/110
[i112]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/112
[i113]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/113
[i114]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/114
[i115]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/115
[i118]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/118
[i119]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/119
[i122]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/122
[i125]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/125
[i126]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/126
[i127]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/127
[i128]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/128
[i131]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/131
[i132]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/132
[i133]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/133
[i134]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/134
[i135]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/135
[i136]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/136
[i137]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/137
[i138]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/138
[i139]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/139
[i142]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/142
[i143]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/143
[i144]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/144
[i145]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/145
[i146]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/146
[i147]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/147
[i148]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/148
[i149]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/149
[i150]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/150
[i154]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/154
[i155]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/155
[i156]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/156
[i159]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/159
[i160]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/160
[i161]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/161
[i162]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/162
[i163]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/163
[i165]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/165
[i167]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/167
[i168]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/168
[i169]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/169
[i170]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/170
[i173]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/173
[i176]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/176
[i177]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/177
[i178]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/178
[i179]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/179
[i182]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/182
[i183]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/183
[i184]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/184
[i185]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/185
[i186]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/186
[i190]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/190
[i191]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/191
[i192]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/192
[i193]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/193
[i194]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/194
[i195]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/195
[i198]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/198
[i201]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/201
[i202]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/202
[i206]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/206
[i207]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/207
[i208]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/208
[i209]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/209
[i212]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/212
[i213]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/213
[i216]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/216
[i219]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/219
[i220]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/220
[i221]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/221
[i224]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/224
[i227]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/227
[i228]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/228
[i231]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/231
[i234]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/234
[i235]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/235
[i238]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/238
[i239]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/239
[i240]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/240
[i241]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/241
[i242]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/242
[i245]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/245
[i246]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/246
[i247]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/247
[i248]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/248
[i249]: https://github.com/ngocntb-3518/yuki-cold-chain-backlog/issues/249
