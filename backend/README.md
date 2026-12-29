# 🖥️ Backend Module - Smart Personal Finance App

Dịch vụ RESTful API trung tâm của ứng dụng Quản lý Tài chính Cá nhân Thông minh, xây dựng trên nền tảng **Java 21** và **Spring Boot 3.2.5**. Chịu trách nhiệm xử lý nghiệp vụ tài chính, xác thực người dùng, tích hợp mô hình AI ONNX Runtime và lưu trữ dữ liệu vào MySQL.

---

## 🚀 Công nghệ & Thư viện sử dụng

- **Ngôn ngữ:** Java 21 (LTS).
- **Framework chính:** Spring Boot 3.2.5.
- **Bảo mật & Xác thực:** Spring Security 6, Firebase Admin SDK 9.2.0 (Xác thực Firebase ID Token).
- **Truy xuất dữ liệu:** Spring Data JPA, Hibernate ORM 6.4, HikariCP, MySQL Connector/J 8.3.
- **Data Validation:** Spring Boot Starter Validation (Hibernate Validator, `@Valid`, `@NotNull`, `@NotBlank`, `@PositiveOrZero`).
- **Giảm mã (Boilerplate Reduction):** Lombok (tự sinh getter/setter/constructor/builder).
- **AI & Machine Learning Inference:**
  - Microsoft ONNX Runtime Java (`ai.onnxruntime:1.17.1`) - Nạp và dự đoán trực tiếp mô hình Random Forest (`random_forest_model.onnx`).
  - **Google Gemini** (Generative AI LLM) - Bóc tách dữ liệu có cấu trúc JSON từ text thô OCR hóa đơn.
  - Smile Machine Learning (`com.github.haifengl:smile-core:3.0.2`).
- **Build tool & Containerization:** Apache Maven 3.9+, Docker, Docker Compose (Multi-stage build / JRE 21 Temurin).

---

## 📁 Cấu trúc thư mục mã nguồn

```text
backend/
├── src/
│   ├── main/
│   │   ├── java/com/example/financebackend/
│   │   │   ├── config/               # Cấu hình Spring Security, CORS, Firebase Admin SDK
│   │   │   │   ├── FirebaseConfig.java
│   │   │   │   ├── FirebaseAuthFilter.java
│   │   │   │   └── SecurityConfig.java
│   │   │   ├── controller/           # 11 REST Controllers tiếp nhận HTTP requests
│   │   │   │   ├── AccountController.java
│   │   │   │   ├── AiProductController.java
│   │   │   │   ├── AiScanController.java
│   │   │   │   ├── AuthController.java
│   │   │   │   ├── BudgetController.java
│   │   │   │   ├── CategoryController.java
│   │   │   │   ├── RecurringTransactionController.java
│   │   │   │   ├── ReportController.java
│   │   │   │   ├── TransactionController.java
│   │   │   │   ├── TransactionImageController.java
│   │   │   │   └── UserController.java
│   │   │   ├── dto/                  # Data Transfer Objects
│   │   │   │   ├── request/          # DTO nhận từ Client có tích hợp Bean Validation
│   │   │   │   │   ├── LoginRequest.java
│   │   │   │   │   ├── AiProductClassifyRequest.java
│   │   │   │   │   ├── AiProductFeedbackRequest.java
│   │   │   │   │   └── ...
│   │   │   │   └── response/         # Chuẩn hóa ApiResponse<T> trả về cho Client
│   │   │   │       ├── ApiResponse.java
│   │   │   │       └── ...
│   │   │   ├── model/                # Các JPA Entities ánh xạ tới bảng MySQL
│   │   │   ├── exception/            # Xử lý ngoại lệ tập trung (GlobalExceptionHandler)
│   │   │   │   ├── GlobalExceptionHandler.java
│   │   │   │   ├── ResourceNotFoundException.java
│   │   │   │   └── BadRequestException.java
│   │   │   ├── repository/           # Spring Data JPA Repositories
│   │   │   ├── util/                 # Tiện ích (FileStorageUtil, giải mã JWT...)
│   │   │   └── service/              # Tầng nghiệp vụ xử lý logic tài chính
│   │   │       ├── ai/               # Dịch vụ AI (ONNX, Rule-based, Gemini)
│   │   │       │   ├── AiProductService.java       # Quản lý log AI nhận diện sản phẩm
│   │   │       │   ├── AiScanService.java          # Quản lý log AI quét hóa đơn
│   │   │       │   ├── ocr/ReceiptParser.java        # Phân tích hóa đơn khi Gemini lỗi
│   │   │       │   ├── GeminiService.java          # Tích hợp Google Gemini LLM
│   │   │       │   ├── ProductClassifierService.java  # ONNX Runtime Random Forest
│   │   │       │   └── ocr/                    # Utilities xử lý OCR
│   │   │       └── ...                   # Các Service triển khai cụ thể
│   │   └── resources/
│   │       ├── application.properties
│   │       ├── firebase-service-account.json # Chứng chỉ Firebase Admin SDK
│   │       └── random_forest_model.onnx      # Mô hình Random Forest đã biên dịch ONNX
│   └── test/                         # Unit Tests & Integration Tests
├── Dockerfile                        # Dockerfile đóng gói ứng dụng trên nền JRE 21
├── pom.xml                           # Quản lý dependencies Maven
└── README.md
```

---

## 🛡️ Thiết kế Kiến trúc & Chuẩn hóa API

### 1. Chuẩn hóa phản hồi API (`ApiResponse<T>`)
Mọi phản hồi từ Backend đều tuân thủ định dạng thống nhất:
```json
{
  "success": true,
  "status": "success",
  "message": "Thao tác thành công",
  "data": {},
  "errors": null
}
```
Khi có lỗi xác thực hoặc lỗi hệ thống, mã lỗi HTTP chuẩn (400, 401, 403, 404, 500) được trả về cùng mô tả chi tiết:
```json
{
  "success": false,
  "status": "error",
  "message": "Dữ liệu yêu cầu không hợp lệ",
  "data": null,
  "errors": {
    "amount": "Số tiền phải lớn hơn 0",
    "accountId": "Tài khoản không được để trống"
  }
}
```

### 2. Tầng lọc bảo mật (`FirebaseAuthFilter`)
- Mọi request (ngoại trừ `/api/auth/**` và `/uploads/**`) đều yêu cầu Header: `Authorization: Bearer <Firebase_ID_Token>`.
- Filter tự động xác minh tính hợp lệ của Token qua Firebase Admin SDK, giải mã `uid` và gắn danh tính người dùng vào `SecurityContextHolder`.

---

## 36 API trong 11 controller

Các đường dẫn dưới đây có tiền tố `/api`. Với danh sách theo người dùng, truyền `userId` trong query string. Ngày có dạng `YYYY-MM-DD`.

| Nhóm | Phương thức và đường dẫn | Tham số hoặc mục đích |
| --- | --- | --- |
| Xác thực | `POST /auth/firebase-login`, `POST /auth/demo-login` | Đồng bộ Firebase hoặc đăng nhập demo |
| Hồ sơ | `GET /users/{id}`, `PUT /users/{id}`, `POST /users/{id}/avatar` | Ảnh đại diện dùng multipart `file` |
| Ví | `GET /accounts`, `POST /accounts`, `PUT /accounts/{id}`, `DELETE /accounts/{id}` | Danh sách, tạo, sửa và xóa ví |
| Danh mục | `GET /categories`, `POST /categories`, `PUT /categories/{id}`, `DELETE /categories/{id}` | Danh mục mặc định và cá nhân |
| Giao dịch | `GET /transactions`, `POST /transactions`, `GET /transactions/{id}`, `PUT /transactions/{id}`, `DELETE /transactions/{id}` | Danh sách có thể lọc theo `startDate`, `endDate` |
| Chứng từ | `POST /transaction-images/upload` | Multipart gồm `transactionId` và `file` |
| Ngân sách | `GET /budgets`, `POST /budgets`, `GET /budgets/{id}`, `PUT /budgets/{id}`, `DELETE /budgets/{id}` | Bộ lọc `activeDate` tùy chọn |
| Định kỳ | `GET /recurring-transactions`, `POST /recurring-transactions`, `PUT /recurring-transactions/{id}`, `DELETE /recurring-transactions/{id}`, `POST /recurring-transactions/trigger` | Lịch chạy lúc 00:05 giờ Việt Nam. Gọi trigger có thể tạo giao dịch đến hạn |
| Báo cáo | `GET /reports/daily`, `GET /reports/monthly`, `GET /reports/by-category` | Ngoài `userId`, lần lượt truyền `date`, cặp `year` và `month`, hoặc cặp `startDate` và `endDate` |
| Hóa đơn | `POST /ai-scan/classify`, `POST /ai-scan/feedback` | Phân tích văn bản OCR và ghi nhận phản hồi |
| Sản phẩm | `POST /ai-product/classify`, `POST /ai-product/feedback` | Phân loại vật thể và liên kết `aiProductLogId` với `transactionId` |

## Cấu hình và chạy backend

Trong `src/main/resources/`, chuẩn bị `firebase-service-account.json` cùng dự án Firebase với Android. Tạo `ai-settings.properties` với hai thuộc tính mà `GeminiService` đọc. Ví dụ theo cấu hình cục bộ hiện tại

```properties
gemini.api.key=${GEMINI_API_KEY:}
gemini.api.url=https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent
```

Giữ khóa và tệp tài khoản dịch vụ ngoài Git. Với Maven, đặt biến môi trường `GEMINI_API_KEY` trong phiên chạy. Với Docker, khai báo thêm `GEMINI_API_KEY: ${GEMINI_API_KEY}` trong `services.backend.environment` để chuyển biến từ máy chủ vào container. Chỉ dùng image chứa cấu hình riêng trên máy phát triển.

Từ thư mục gốc, chọn một cách chạy

```powershell
# MySQL và API trong Docker
docker compose --profile full up -d --build
docker compose --profile full logs --tail 80 backend
```

```powershell
# MySQL trong Docker, API chạy bằng JDK 21 và Maven
docker compose up -d db
cd backend
mvn spring-boot:run
```

Compose chờ MySQL sẵn sàng rồi khởi động API ở cổng 8080. Backend đặt `restart: "no"`. Khi tiến trình dừng, xem log rồi chạy lại lệnh khởi động.

## Kiểm tra hai luồng AI

- **Hóa đơn**. Android gửi văn bản ML Kit. Nếu Gemini phát sinh lỗi, `AiScanController` dùng `ReceiptParser` trên backend và suy ra danh mục bằng từ khóa.
- **Sản phẩm**. Random Forest ONNX nhận 27 đặc trưng. Ví dụ, mã mô hình 3 tương ứng với `shopping`. `AiProductController` gọi `findCategoryByKeyword` theo người dùng và trả ID thực tế trong `suggestedCategoryId`. Nếu không có danh mục phù hợp, controller ném `ResourceNotFoundException`.

## Kiểm thử backend

Ngày **29/12/2026**, Maven 3.9.14 và JDK 21 chạy `mvn -o test` với các thư viện đã có trên máy. Kết quả **BUILD SUCCESS** trong 25,810 giây. Cả **90/90** bài kiểm thử đều đạt, không có lỗi hoặc bài bị bỏ qua.

| Tầng | Số lớp kiểm thử | Số bài đạt |
| --- | ---: | ---: |
| Controller | 10 | 37/37 |
| Service | 8 | 53/53 |
| **Tổng** | **18** | **90/90** |

Trong 37 bài kiểm thử controller, `AiProductControllerTest` có 2 bài kiểm tra việc tra ID danh mục thực tế theo từ khóa và xử lý trường hợp không tìm thấy danh mục.

Trong `backend/`, chạy `mvn test` để kiểm thử toàn bộ backend hoặc `mvn -Dtest=AiProductControllerTest test` để kiểm tra riêng hai trường hợp trên. Maven Surefire ghi kết quả từng lớp vào `target/surefire-reports/`.

## 👨‍🎓 Thông tin Đề tài Đồ án Tốt nghiệp
- **Đề tài:** Xây dựng ứng dụng quản lý tài chính cá nhân thông minh tích hợp Trí tuệ Nhân tạo và Thị giác Máy tính trên nền tảng Android
- **Sinh viên thực hiện:** Nguyễn Duy Khánh — Mã SV: 2255010114 — Lớp: 22CN4
- **Giảng viên hướng dẫn:** TS. Nguyễn Mạnh Thắng
- **Cơ sở đào tạo:** Khoa Công nghệ Thông tin – Trường Đại học Kiến trúc Hà Nội
