# 💰 Smart Personal Finance App

> **Ứng dụng quản lý tài chính cá nhân thông minh tích hợp Trí tuệ Nhân tạo & Thị giác Máy tính (AI & Computer Vision)**  
> Tự động quét hóa đơn (OCR + Gemini LLM), nhận diện sản phẩm mua sắm qua camera và phân loại danh mục chi tiêu theo thời gian thực.

---

## 🌟 Tính năng nổi bật

- 📊 **Quản lý thu chi toàn diện:** Theo dõi dòng tiền, thu nhập, chi phí và số dư các tài khoản/ví điện tử (Tiền mặt, Ngân hàng, Ví điện tử) theo thời gian thực.
- 🧾 **Quét hóa đơn thông minh (OCR + AI):** Google ML Kit Text Recognition đọc nội dung hóa đơn trên thiết bị; backend dùng Gemini để bóc tách số tiền, ngày, cửa hàng và gợi ý danh mục. Khi Gemini không khả dụng, hệ thống dùng bộ phân tích hóa đơn cục bộ.
- 📸 **Nhận diện sản phẩm bằng Camera AI:** 
  - Mô hình **YOLOv8** phát hiện 18 nhóm mặt hàng/sản phẩm trực tiếp qua camera với khung nhận diện (Bounding Box) thời gian thực.
  - Mô hình **Random Forest** (triển khai qua Microsoft ONNX Runtime Java) phân tích 27 đặc trưng đa chiều để gợi ý chuẩn xác danh mục chi tiêu.
  - Backend tra danh mục theo từ khóa trong danh sách của người dùng. Nếu thiếu gợi ý, hãy kiểm tra danh mục ở màn hình thêm giao dịch trước khi lưu.
- 🎯 **Quản lý ngân sách & Cảnh báo vượt hạn mức:** Thiết lập hạn mức chi tiêu theo danh mục/tháng. Thanh tiến độ trực quan tự động đổi màu cảnh báo khi tiệm cận hoặc vượt quá ngân sách.
- 🔄 **Giao dịch định kỳ (Recurring Transactions):** Tự động lên lịch và ghi nhận các khoản chi cố định (tiền thuê nhà, hóa đơn điện nước, dịch vụ định kỳ) qua lịch 00:05 giờ Việt Nam hàng ngày, kèm tiện ích kích hoạt tức thì (`POST /api/recurring-transactions/trigger`) hỗ trợ kiểm thử và demo nhanh.
- 📈 **Báo cáo & Phân tích trực quan:** Biểu đồ cơ cấu chi tiêu (PieChart) và xu hướng tài chính (BarChart) đa góc nhìn (theo tháng, theo năm) với MPAndroidChart.
- 🎨 **Giao diện Obsidian Dark Theme cao cấp:** Thiết kế tối màu hiện đại, tối ưu trải nghiệm người dùng và tiết kiệm pin OLED.
- 🔐 **Bảo mật & Đăng nhập chuẩn hóa:** Xác thực qua Firebase Authentication (Email/Mật khẩu và Google Sign-In 1 chạm).
- 🖼️ **Hình ảnh:** Tải ảnh đại diện và đính kèm ảnh chứng từ cho giao dịch.

---

## 🏗️ Kiến trúc Hệ thống Tổng quan

```text
                        ┌───────────────────────────────┐
                        │     Người dùng & Camera       │
                        └───────────────┬───────────────┘
                                        │
                                        ▼
┌──────────────────────────────────────────────────────────────────────────────┐
│                         MOBILE CLIENT (Android - Kotlin)                     │
│  ├── Kiến trúc MVVM, ViewBinding, LiveData, Coroutines (LifecycleScope), Navigation Component │
│  ├── CameraX Preview + Google ML Kit Text Recognition (OCR hóa đơn)          │
│  ├── TensorFlow Lite: YOLOv8 Object Detection (Vẽ khung Bounding Box)        │
│  ├── MPAndroidChart: Trực quan hóa dữ liệu thu chi đa chiều                  │
│  └── Retrofit 2 + OkHttp 4: Giao tiếp RESTful & Tự động gắn Firebase Token   │
└───────────────────────────────────────┬──────────────────────────────────────┘
                                        │
                                        │ RESTful API (JSON / Multipart Upload)
                                        │ Authorization: Bearer <Firebase_ID_Token>
                                        ▼
┌──────────────────────────────────────────────────────────────────────────────┐
│                     BACKEND API (Spring Boot 3 - Java 21)                    │
│  ├── Spring Security + FirebaseAuthFilter: Xác thực Token tập trung          │
│  ├── Controller Layer: 11 controller, 36 API chuẩn hóa ApiResponse<T>          │
│  ├── JUnit 5 + Mockito: 90/90 kiểm thử đạt ngày 29/12/2026                  │
│  ├── Bean Validation: Kiểm soát chặt chẽ dữ liệu đầu vào (@Valid)            │
│  ├── Service Layer: Xử lý toàn bộ logic nghiệp vụ tài chính                  │
│  ├── GeminiService: Tích hợp Gemini để bóc tách dữ liệu hóa đơn              │
│  ├── AI Engine: Microsoft ONNX Runtime Java nạp Random Forest Model          │
│  │   └── Cơ chế Fallback sang Rule-based Engine khi thiếu môi trường native  │
│  └── Spring Data JPA & Hibernate ORM: Quản lý truy xuất dữ liệu              │
└───────────────────────────────┬──────────────────────────┬───────────────────┘
                                │                          │
                      JDBC HikariCP (utf8mb4)      Google Gemini API (Cloud)
                                │
                                ▼
┌──────────────────────────────────────────────────────────────────────────────┐
│                           DATABASE (MySQL 8.0)                               │
│  ├── Chuẩn hóa 9 bảng: users, accounts, categories, transactions, budgets... │
│  ├── Ràng buộc khóa ngoại (Foreign Keys) & Tự động xóa liên đới (CASCADE)   │
│  └── Nạp sẵn dữ liệu danh mục mặc định chuẩn tiếng Việt có dấu               │
└──────────────────────────────────────────────────────────────────────────────┘
```

---

## 📁 Cấu trúc Thư mục & Tài liệu Chi tiết

| Tài liệu | Nội dung |
| --- | --- |
| [Android](android-app/README.md) | Cấu hình Firebase, camera và kết nối máy chủ |
| [Backend](backend/README.md) | 36 API, cấu hình Gemini và [kết quả kiểm thử](backend/README.md#kiểm-thử-backend) |
| [MySQL](database/README.md) | 9 bảng, 8 chỉ mục khai báo riêng và 11 danh mục mặc định |
| [AI](ai-pipeline/README.md) | Huấn luyện Random Forest, xuất mô hình và rà soát ảnh |
| [Đặc tả](documents/mds/README.md) | 16 chức năng và ma trận truy vết |
| [Thiết kế](documents/HO_SO_THIET_KE_HE_THONG/README_HO_SO_THIET_KE.md) | BFC, Use Case, DFD và ERD |
| [Tích hợp](INTEGRATIONS.md) | Các thành phần kết nối Android, backend và dịch vụ ngoài |

## ⚡ Hướng dẫn Khởi chạy Nhanh (Quick Start)

### 1. Khởi chạy Backend & Database bằng Docker (Khuyên dùng)
Trước khi build, chuẩn bị [cấu hình backend](backend/README.md) cho Firebase và Gemini. Chạy lệnh từ thư mục chứa [docker-compose.yml](docker-compose.yml).

Docker Compose mặc định khởi động MySQL. Để chạy cả backend, bật profile `full`:

```bash
docker compose --profile full up -d --build
```

Kiểm tra trạng thái các container:
```bash
docker compose --profile full ps
```
- **Database MySQL (`finance_db`):** Lắng nghe tại cổng `3306`.
- **Backend API (`finance_backend`):** Lắng nghe tại cổng `8080`.

Kiểm tra quá trình khởi động bằng `docker compose --profile full logs --tail 80 backend`. Nếu chạy Spring Boot bằng Maven, chỉ cần khởi động MySQL bằng `docker compose up -d db`.

### 2. Khởi chạy Ứng dụng Android trên Android Studio
1. Mở **Android Studio**, chọn **Open** và trỏ đến thư mục:
   ```text
   android-app
   ```
2. Chuẩn bị `app/google-services.json` và `app/src/main/assets/yolo_product.tflite` theo [hướng dẫn Android](android-app/README.md), sau đó đồng bộ Gradle.
3. Khởi chạy ứng dụng:
   - **Trên Máy ảo (Android Emulator):** Ứng dụng đã được cấu hình mặc định trỏ về `http://10.0.2.2:8080/` (cầu nối trực tiếp vào Docker Backend). Bạn chỉ cần bấm nút **Run ▶️** là app chạy và kết nối được ngay. *(Khuyến nghị tạo AVD với System Image 4KB page size chuẩn như API 34 hoặc 36.1 để thư viện C++ native TFLite hoạt động tối ưu).*
   - **Trên Điện thoại thật:**
     - *Dùng Wi-Fi:* Mở app, tại màn hình Đăng nhập **nhấn giữ vào Logo app** -> nhập IP máy tính của bạn (VD: `192.168.1.125:8080`) -> bấm **Lưu**.
     - *Dùng cáp USB:* Cắm cáp USB (bật USB Debugging) và chạy lệnh:
       ```bash
       adb reverse tcp:8080 tcp:8080
       ```
       Dùng địa chỉ `127.0.0.1:8080` trên điện thoại.

---

### 3. Xem và Quản trị Cơ sở Dữ liệu (DBeaver / Navicat)
Bạn có thể kết nối bất kỳ phần mềm quản lý CSDL nào vào cổng `3306`:
- **Host:** `localhost` | **Port:** `3306`
- **Database:** `personal_finance_app`
- **Username:** `root` *(hoặc `finance_user`)*
- **Password:** `rootpassword` *(hoặc `finance_pass`)*
- *(Lưu ý trên MySQL 8: Bật `allowPublicKeyRetrieval = true` và `useSSL = false` trong Driver Properties).*

---

## 🛠️ Công nghệ Sử dụng (Tech Stack)

| Thành phần | Công nghệ chính |
| :--- | :--- |
| **Mobile App** | Kotlin, Android SDK 34, MVVM, ViewBinding, LiveData, Coroutines (LifecycleScope), CameraX, Retrofit 2, OkHttp 4, MPAndroidChart |
| **Backend API** | Java 21, Spring Boot 3.2.5, Spring Security, Spring Data JPA, Hibernate, Bean Validation, Lombok |
| **AI / Machine Learning** | Google ML Kit (OCR), Gemini (phân tích hóa đơn), Ultralytics YOLOv8 (TFLite), Scikit-learn Random Forest, Microsoft ONNX Runtime Java |
| **Cơ sở dữ liệu** | MySQL 8.0 Community Server (utf8mb4 / utf8mb4_unicode_ci) |
| **Xác thực & Cloud** | Firebase Authentication, Firebase Admin SDK |
| **DevOps & Triển khai**| Docker, Docker Compose, Multi-stage Docker build, Eclipse Temurin JRE 21 |

---

## 👨‍🎓 Thông tin Đề tài Đồ án Tốt nghiệp
- **Đề tài:** Xây dựng ứng dụng quản lý tài chính cá nhân thông minh tích hợp Trí tuệ Nhân tạo và Thị giác Máy tính trên nền tảng Android
- **Sinh viên thực hiện:** Nguyễn Duy Khánh
- **Mã sinh viên:** 2255010114
- **Lớp:** 22CN4
- **Giảng viên hướng dẫn:** TS. Nguyễn Mạnh Thắng
- **Cơ sở đào tạo:** Khoa Công nghệ Thông tin – Trường Đại học Kiến trúc Hà Nội

---

## 📄 Bản quyền
Dự án được xây dựng và phát triển dưới dạng đồ án tốt nghiệp kỹ sư Công nghệ Thông tin phục vụ nghiên cứu và ứng dụng quản lý tài chính thông minh.
