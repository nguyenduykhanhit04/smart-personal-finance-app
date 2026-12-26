---
name: datn-thesis-docs
description: >-
  Documentation and Word (.docx) thesis generation workflow for the Personal
  Finance App (DATN - Hanoi Architectural University). Use whenever writing,
  reviewing, auditing, syncing Markdown docs (mds/, docs/,
  HO_SO_TAI_LIEU_DO_AN_TOT_NGHIEP/), or exporting thesis chapters and reports
  to Word (.docx).
---

# DATN Thesis & Documentation Workflow

Follow this workflow whenever creating, updating, auditing, or exporting
documentation for the Personal Finance App graduation thesis (`D:\Project\DATN`).

## Thesis Identity (Verify Consistency)

- **University / Faculty**: Trường Đại học Kiến trúc Hà Nội – Khoa Công nghệ Thông tin
- **Degree / Major**: Đồ án Tốt nghiệp Kỹ sư – Ngành Công nghệ Thông tin (`7480201`), Khóa 2022–2027
- **Topic**: *Xây dựng ứng dụng quản lý tài chính cá nhân trên nền tảng Android tích hợp nhận diện và phân loại chi tiêu bằng Trí tuệ Nhân tạo*
- **Student**: Nguyễn Duy Khánh – Lớp `22CN4`
- **Advisor**: TS. Nguyễn Mạnh Thắng

## Source-of-Truth Facts (Always Re-check Before Writing)

Before asserting numbers or names in any document, verify against the live repo:

1. **Android**: **Kotlin** (never say Java for Android models/code), MVVM + ViewBinding, package `com.example.personalfinance` (NOT `com.example.financeapp`).
   - Key activities: `LoginActivity`, `RegisterActivity`, `MainActivity`, `ScanBillActivity`, `ScanProductActivity`.
   - Key utilities/network: `ApiClient`, `ApiService`, `CurrencyFormatter`, `DateUtils`, `Constants`.
2. **Backend**: Spring Boot 3.2.5, Java 21, MySQL 8.0 (`personal_finance_app`, `utf8mb4_unicode_ci`).
   - **9 tables** in `database/schema.sql`: `users`, `accounts`, `categories`, `transactions`, `budgets`, `transaction_images`, `ai_scan_logs`, `recurring_transactions`, `ai_product_logs`.
   - Count actual REST endpoints from `backend/src/main/java/com/example/financebackend/controller/*.java` (baseline: 11 controllers / 36 endpoints).
   - Count actual test results from the latest `mvn test` run (baseline: **88/88 PASS**).
3. **AI Pipelines**:
   - **Receipt OCR**: Google ML Kit Text Recognition (on-device offline) + Google Gemini API (**`gemini-3.5-flash-lite`**, configured via `GEMINI_API_KEY` / `ai-settings.properties`) with local regex fallback (`ReceiptParser`).
   - **Object Detection**: **YOLOv8 TFLite** (`yolo_product.tflite`, on-device) + **Random Forest ONNX** (`random_forest_model.onnx`, ONNX Runtime Java on backend) to **classify expense category** from detected objects (do NOT describe Random Forest as future spending prediction unless a new forecasting model is actually implemented).

---

## Step 1: Audit Existing Drafts / Docs

When reviewing or updating Markdown or Word content, check for:

- **Code mismatches**: outdated model names (e.g., `gemini-2.5-flash`), old test counts (e.g., `78/78`), wrong language (`Java` instead of `Kotlin`), wrong package (`com.example.financeapp`), missing tables (e.g., missing `ai_product_logs` in data dictionary).
- **Formatting / academic hygiene**:
  - Duplicate figure numbers (e.g., two `Hình 1.5`) or missing figure captions.
  - Missing spaces or typos (e.g., `lập trìnhKotlin`, `Androind`).
  - Tracking query params in URLs (e.g., `?utm_source=chatgpt.com`) — always strip them.
  - Lost table columns when copied to Word.
- **Security hygiene (CRITICAL)**:
  - Scan all `.md`, `.py`, and generated docs to ensure NO real API keys (`AIzaSy...`, `AQ....`) or Firebase private keys appear anywhere. Always use placeholders (`YOUR_GEMINI_API_KEY_HERE`) or env vars (`$env:GEMINI_API_KEY`).

---

## Step 2: Sync Project Documentation Folders

Keep the right folder updated without creating unnecessary duplicate files:

- `mds/02-features/`, `mds/01-database/`, `mds/traceability-matrix.md`, `mds/_progress.md` — technical feature specs.
- `HO_SO_TAI_LIEU_DO_AN_TOT_NGHIEP/` — numbered thesis reference pack (`00_` through `04_`, both `.md` and `.docx`).
- `HO_SO_THIET_KE_HE_THONG/` — BFC, Use Case, DFD, DB Dictionary, ERD.
- Keep temporary generator scripts inside `scratch/` (never clutter the project root with helper `.py` files).

---

## Step 3: Export Clean Word (`.docx`) Files

When the user wants Word output, write a Python script in `scratch/` using `python-docx` with standard Vietnamese thesis formatting:

- **Font**: `Times New Roman`, body `13pt`, tables `11.5pt`, captions `12pt` bold italic (always set `w:eastAsia` font so Vietnamese diacritics render cleanly).
- **Margins**: top `0.8"`, bottom `0.8"`, left `1.0"`, right `0.8"`.
- **Line spacing**: `1.25`, justified body text (`WD_ALIGN_PARAGRAPH.JUSTIFY`).
- **Tables**: `Table Grid` style, header shading `#D9E2F3`, centered bold header row, explicit column widths.
- **Images**: Embed real PNG/JPG files where available; otherwise insert a centered gray italic placeholder (`[Chèn ảnh...]`) directly above the bold italic caption (`Hình X.Y. ...`).
- **Naming**: Output clean uppercase Vietnamese filenames with no spaces (e.g., `NOI_DUNG_BO_SUNG_BAO_CAO_DATN.docx`).

After generating, run the script and verify the output `.docx` exists and report its path and size.
