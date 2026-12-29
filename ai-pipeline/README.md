# 🧠 AI Pipeline Module - Smart Personal Finance App

Module Trí tuệ Nhân tạo & Thị giác Máy tính (AI & Computer Vision) chịu trách nhiệm nhận diện mặt hàng mua sắm qua camera và tự động phân loại giao dịch vào danh mục tài chính phù hợp (Ăn uống, Di chuyển, Mua sắm, Giải trí, Sức khỏe, Khác). Module này tập trung vào **Pipeline YOLO + Random Forest**. Tích hợp Gemini AI cho quét hóa đơn nằm trong Backend Service (`GeminiService.java`).

---

## 🏗️ Kiến trúc Pipeline AI 3 bước

```text
[ Ảnh chụp từ Camera ]
         │
         ▼
┌──────────────────────────────────────────────┐
│ Giai đoạn 1: On-Device Object Detection      │
│ Model: YOLOv8 (TFLite trên Android)          │
│ Nhiệm vụ: Phát hiện và định vị 18 loại đồ vật │
└──────────────────────┬───────────────────────┘
                       │ Danh sách nhãn (class_name) + độ tin cậy (confidence)
                       ▼
┌──────────────────────────────────────────────┐
│ Giai đoạn 2: Feature Engineering             │
│ Trích xuất 27 đặc trưng tài chính đa chiều   │
│ (One-hot presence, Group counts, Stats)      │
└──────────────────────┬───────────────────────┘
                       │ Vector đặc trưng [27 chiều]
                       ▼
┌──────────────────────────────────────────────┐
│ Giai đoạn 3: Financial Category Inference    │
│ Model: Random Forest Classifier (ONNX Java)  │
│ Nhiệm vụ: Dự đoán danh mục chi tiêu  │
└──────────────────────┬───────────────────────┘
                       │
                       ▼
     [ Danh mục đề xuất: Ăn uống, Mua sắm... ]
```

---

## 🏷️ 18 Nhãn Sản phẩm & Phân nhóm Danh mục

Mô hình nhận diện **18 lớp đối tượng mua sắm phổ biến**:

| Nhóm danh mục | Mã lớp mô hình | Các nhãn đồ vật nhận diện (YOLO Labels) |
| :--- | :---: | :--- |
| **Ăn uống (Food & Drink)** | `1` | `bottled_water`, `bread`, `coffee_cup`, `fastfood`, `milk_tea`, `noodle`, `rice_meal`, `snack`, `soft_drink` |
| **Di chuyển (Transport)** | `2` | `helmet`, `motorbike`, `taxi_car` |
| **Mua sắm (Shopping)** | `3` | `clothes`, `cosmetic`, `electronic_item`, `shoes` |
| **Giải trí (Entertainment)**| `5` | `toy_game` |
| **Sức khỏe (Health)** | `6` | `medicine` |
| **Khác (Other)** | `7` | Các vật thể không thuộc nhóm trên |

---

## 🔬 Kỹ thuật Đặc trưng (Feature Engineering - 27 Features)

Từ kết quả phát hiện của YOLO, hàm `compute_features()` trong [config.py](config.py) chuyển đổi thành vector 27 chiều:

1. **18 Đặc trưng Nhị phân (`has_<label>`):** Đánh dấu có sự xuất hiện của từng loại sản phẩm trong khung hình (Giá trị `0` hoặc `1`).
2. **5 Đặc trưng Nhóm đếm (`group_counts`):**
   - `food_drink_count`: Tổng số món đồ ăn/uống nhận diện được.
   - `transport_count`: Số lượng phương tiện/mũ bảo hiểm.
   - `shopping_count`: Số lượng quần áo, giày dép, mỹ phẩm, đồ công nghệ.
   - `entertainment_count`: Số lượng đồ chơi, thiết bị game.
   - `health_count`: Số lượng thuốc men, vật phẩm y tế.
3. **4 Đặc trưng Thống kê Độ tin cậy (`confidence_stats`):**
   - `total_objects`: Tổng số đồ vật nhận diện được trong ảnh.
   - `max_confidence`: Độ tin cậy cao nhất trong các vật thể.
   - `avg_confidence`: Độ tin cậy trung bình.
   - `low_confidence_count`: Số lượng vật thể có độ tin cậy thấp (`< 0.5`).

---

## Từ mã mô hình đến danh mục của người dùng

Backend đổi các mã 1, 2, 3, 5, 6 và 7 thành `food`, `transport`, `shopping`, `entertainment`, `health` và `other`. Sau đó backend tra danh mục theo từ khóa và người dùng. Android nhận `suggestedCategoryId` là khóa trong bảng `categories`. Ví dụ, lớp 3 vẫn có thể trả về một ID khác 3 khi dữ liệu đã thay đổi.

## Huấn luyện và xuất Random Forest

Chạy trong thư mục `ai-pipeline/` với Python 3.10 trở lên. Các lệnh sau đọc [dataset.csv](outputs/dataset.csv) và ghi lại các tệp mô hình trong `outputs/`. Sao lưu phiên bản cần giữ trước khi chạy.

```powershell
python -m pip install pandas scikit-learn joblib matplotlib skl2onnx
python train_rf.py
python evaluate_rf.py
python convert_rf.py
```

- [train_rf.py](train_rf.py) huấn luyện 200 cây và lưu `outputs/random_forest_model.joblib`.
- [evaluate_rf.py](evaluate_rf.py) đánh giá mô hình. Đối chiếu [ma trận nhầm lẫn](outputs/confusion_matrix.png) để xem các nhóm dễ nhầm.
- [convert_rf.py](convert_rf.py) xuất `outputs/random_forest_model.onnx`. Sao chép mô hình đã kiểm tra vào `backend/src/main/resources/` rồi build lại backend.

## Rà soát ảnh và xuất YOLO

Chuẩn bị trọng số cục bộ `my_model/my_model.pt` và cài `python -m pip install ultralytics pillow openpyxl`. Chọn lệnh theo mục đích.

| Lệnh | Đầu vào và kết quả |
| --- | --- |
| `python run_pipeline.py` | Đọc ảnh trong `dataset/images/`, chạy YOLO và Random Forest đã huấn luyện, xuất `outputs/review_dataset.xlsx` |
| `python convert_yolo.py` | Xuất trọng số YOLO sang TFLite. Đặt tệp tương thích tại `android-app/app/src/main/assets/yolo_product.tflite` |

Giữ thứ tự nhãn đồng nhất với [config.py](config.py). Luồng hóa đơn dùng ML Kit, Gemini và bộ phân tích dự phòng riêng, xem [backend](../backend/README.md).

## 👨‍🎓 Thông tin Đề tài Đồ án Tốt nghiệp
- **Đề tài:** Xây dựng ứng dụng quản lý tài chính cá nhân thông minh tích hợp Trí tuệ Nhân tạo và Thị giác Máy tính trên nền tảng Android
- **Sinh viên thực hiện:** Nguyễn Duy Khánh — Mã SV: 2255010114 — Lớp: 22CN4
- **Giảng viên hướng dẫn:** TS. Nguyễn Mạnh Thắng
- **Cơ sở đào tạo:** Khoa Công nghệ Thông tin – Trường Đại học Kiến trúc Hà Nội
