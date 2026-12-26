import os
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

OUT_PATH = r"D:\Project\KHMT\DATN\NOI_DUNG_BO_SUNG_BAO_CAO_DATN.docx"

doc = Document()

# Page margins
for section in doc.sections:
    section.top_margin = Inches(0.8)
    section.bottom_margin = Inches(0.8)
    section.left_margin = Inches(1.0)
    section.right_margin = Inches(0.8)

# Base font: Times New Roman 13pt (standard Vietnamese thesis format)
normal = doc.styles["Normal"]
normal.font.name = "Times New Roman"
normal.font.size = Pt(13)
normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
normal.paragraph_format.line_spacing = 1.25
normal.paragraph_format.space_after = Pt(4)


def set_cell_shading(cell, fill_hex):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill_hex)
    tc_pr.append(shd)


def set_run_font(run, size=13, bold=False, italic=False, color=None):
    run.font.name = "Times New Roman"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if color:
        run.font.color.rgb = RGBColor(*color)


def add_h(text, level=1):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12 if level <= 2 else 8)
    p.paragraph_format.space_after = Pt(4)
    if level == 1:
        r = p.add_run(text)
        set_run_font(r, size=15, bold=True, color=(0, 51, 102))
    elif level == 2:
        r = p.add_run(text)
        set_run_font(r, size=14, bold=True, color=(0, 51, 102))
    else:
        r = p.add_run(text)
        set_run_font(r, size=13, bold=True)
    return p


def add_p(text, bold_prefix=None, italic=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
    p = doc.add_paragraph()
    p.alignment = align
    if bold_prefix:
        r0 = p.add_run(bold_prefix)
        set_run_font(r0, bold=True)
    r = p.add_run(text)
    set_run_font(r, italic=italic)
    return p


def add_bullet(text, bold_prefix=None):
    p = doc.add_paragraph(style="List Bullet")
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = Pt(2)
    if bold_prefix:
        r0 = p.add_run(bold_prefix)
        set_run_font(r0, bold=True)
    r = p.add_run(text)
    set_run_font(r)
    return p


def add_num(idx, text, bold_prefix=None):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.left_indent = Inches(0.25)
    p.paragraph_format.space_after = Pt(2)
    rn = p.add_run(f"{idx}. ")
    set_run_font(rn, bold=True)
    if bold_prefix:
        r0 = p.add_run(bold_prefix)
        set_run_font(r0, bold=True)
    r = p.add_run(text)
    set_run_font(r)
    return p


def add_caption(placeholder, caption):
    p1 = doc.add_paragraph()
    p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p1.paragraph_format.space_before = Pt(6)
    p1.paragraph_format.space_after = Pt(2)
    r1 = p1.add_run(placeholder)
    set_run_font(r1, size=11, italic=True, color=(120, 120, 120))
    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_after = Pt(6)
    r2 = p2.add_run(caption)
    set_run_font(r2, size=12, bold=True, italic=True)


def add_table(headers, rows, col_widths=None):
    table = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    # Header row
    for j, h in enumerate(headers):
        cell = table.rows[0].cells[j]
        set_cell_shading(cell, "D9E2F3")
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(h)
        set_run_font(r, size=11.5, bold=True)
    # Body rows
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            cell = table.rows[i + 1].cells[j]
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            r = p.add_run(str(val))
            set_run_font(r, size=11.5)
    if col_widths:
        for row in table.rows:
            for j, w in enumerate(col_widths):
                row.cells[j].width = Inches(w)
    doc.add_paragraph()


# Title Banner
tp = doc.add_paragraph()
tp.alignment = WD_ALIGN_PARAGRAPH.CENTER
tr = tp.add_run("NỘI DUNG BỔ SUNG BÁO CÁO ĐỒ ÁN TỐT NGHIỆP")
set_run_font(tr, size=16, bold=True, color=(0, 51, 102))
sp = doc.add_paragraph()
sp.alignment = WD_ALIGN_PARAGRAPH.CENTER
sr = sp.add_run("(Bao gồm: Bảng 2.3.2.i, Mục 3.2 → 3.4, Chương 4, Chương 5 và bổ sung Chương 6)")
set_run_font(sr, size=12, italic=True)

# ==========================================================
# BỔ SUNG MỤC 2.3.2.i
# ==========================================================
add_h("BỔ SUNG MỤC 2.3.2: i. Bảng ai_product_logs – Nhật ký nhận diện đồ vật AI", 2)
add_p(
    "Bảng ai_product_logs dùng để lưu trữ kết quả nhận diện đồ vật từ camera bằng mô hình "
    "YOLOv8 và danh mục chi tiêu do mô hình Random Forest đề xuất, phục vụ cho việc đối chiếu, "
    "đánh giá độ chính xác và cải thiện mô hình trong tương lai."
)
add_table(
    ["STT", "Tên trường", "Kiểu dữ liệu", "Khóa", "Null", "Mô tả"],
    [
        ["1", "ai_product_log_id", "INT", "PK", "No", "ID tự động tăng, dùng để định danh bản ghi nhận diện đồ vật."],
        ["2", "user_id", "INT", "FK", "No", "Liên kết tới user_id trong bảng users."],
        ["3", "transaction_id", "INT", "FK", "Yes", "Liên kết tới giao dịch được tạo sau khi người dùng xác nhận lưu."],
        ["4", "raw_yolo_json", "TEXT", "", "No", "Kết quả JSON thô gồm nhãn vật thể và độ tin cậy do YOLOv8 trả về."],
        ["5", "suggested_category_id", "INT", "FK", "No", "Danh mục chi tiêu do mô hình Random Forest (ONNX) đề xuất."],
        ["6", "created_at", "DATETIME", "", "Yes", "Thời điểm người dùng thực hiện nhận diện đồ vật."],
    ],
    [0.5, 1.5, 1.0, 0.55, 0.55, 2.6],
)

# ==========================================================
# 3.2 TRIỂN KHAI BACKEND (SPRING BOOT)
# ==========================================================
add_h("3.2. Triển khai Backend (Spring Boot)", 2)
add_p(
    "Backend của hệ thống được xây dựng bằng Spring Boot theo mô hình nhiều tầng (Layered Architecture), "
    "giúp tách biệt giữa tầng giao tiếp, tầng xử lý nghiệp vụ và tầng truy xuất dữ liệu. "
    "Kiến trúc này giúp hệ thống dễ dàng bảo trì, nâng cấp và mở rộng trong tương lai."
)
add_p(
    "Backend chịu trách nhiệm tiếp nhận các yêu cầu từ ứng dụng Android, xử lý các nghiệp vụ liên quan "
    "đến quản lý tài chính cá nhân, xác thực người dùng, thống kê dữ liệu và cung cấp dữ liệu cho các "
    "chức năng trí tuệ nhân tạo."
)

add_h("3.2.1. Kiến trúc Backend", 3)
add_p(
    "Hệ thống Backend được phát triển trên nền tảng Spring Boot 3.2.5 (Java 21), kết nối cơ sở dữ liệu "
    "MySQL thông qua Spring Data JPA / Hibernate và sử dụng Firebase Admin SDK để xác thực người dùng. "
    "Mã nguồn được tổ chức theo kiến trúc nhiều tầng (Layered Architecture) rõ ràng, gồm 5 tầng chính:"
)
add_table(
    ["Tầng", "Vai trò chính", "Các thành phần tiêu biểu"],
    [
        [
            "Tầng Cấu hình & Bảo mật (config/, security/)",
            "Cấu hình CORS, phục vụ file tĩnh (/uploads/**), khởi tạo Firebase Admin SDK và kiểm soát xác thực JWT Token cho mọi request.",
            "SecurityConfig, FirebaseConfig, FirebaseAuthFilter, CorsConfig, WebConfig",
        ],
        [
            "Tầng Điều khiển (controller/)",
            "Tiếp nhận yêu cầu HTTP/REST từ ứng dụng Android, kiểm tra dữ liệu đầu vào (@Valid) và trả về phản hồi chuẩn hóa ApiResponse<T>.",
            "AuthController, UserController, AccountController, CategoryController, TransactionController, BudgetController, RecurringTransactionController, ReportController, TransactionImageController, AiScanController, AiProductController",
        ],
        [
            "Tầng Nghiệp vụ (service/)",
            "Xử lý logic nghiệp vụ tài chính, cập nhật số dư ví (@Transactional), kiểm tra trùng danh mục, dọn ảnh vật lý khi xóa giao dịch, tự động chạy giao dịch định kỳ (@Scheduled) và gọi mô hình AI.",
            "UserService, AccountService, CategoryService, TransactionService, BudgetService, RecurringTransactionService, ReportService, TransactionImageService, AiScanService, AiProductService, GeminiService, ReceiptParser, ProductClassifierService",
        ],
        [
            "Tầng Truy xuất dữ liệu (repository/)",
            "Tương tác trực tiếp với 9 bảng trong MySQL thông qua JpaRepository và các câu truy vấn tùy biến.",
            "UserRepository, AccountRepository, CategoryRepository, TransactionRepository, BudgetRepository, RecurringTransactionRepository, TransactionImageRepository, AiScanLogRepository, AiProductLogRepository",
        ],
        [
            "Tầng Thực thể & DTO (model/, dto/)",
            "Định nghĩa ánh xạ đối tượng–bảng CSDL (Entity) và cấu trúc dữ liệu trao đổi qua API (DTO), tránh lộ trực tiếp Entity ra bên ngoài.",
            "User, Account, Category, Transaction, Budget, RecurringTransaction, TransactionImage, AiScanLog, AiProductLog và các DTO tương ứng",
        ],
    ],
    [1.6, 2.5, 2.6],
)
add_caption("[Chèn ảnh chụp cây thư mục backend/src/main/java/com/example/financebackend/]", "Hình 3.12. Cấu trúc thư mục mã nguồn Backend Spring Boot")

add_h("3.2.2. Thiết kế tầng dữ liệu (Entity và Repository)", 3)
add_p(
    "Hệ thống ánh xạ trực tiếp 9 bảng trong cơ sở dữ liệu MySQL sang 9 lớp Entity sử dụng JPA/Hibernate và Lombok (tại gói model/):"
)
add_table(
    ["Lớp Entity", "Bảng MySQL", "Mô tả vai trò"],
    [
        ["User", "users", "Lưu thông tin tài khoản, firebase_uid, nhà cung cấp đăng nhập (firebase/google/demo), ảnh đại diện."],
        ["Account", "accounts", "Quản lý các ví tài chính (cash, bank, saving...) và số dư hiện tại."],
        ["Category", "categories", "Lưu danh mục thu/chi mặc định (is_default = true) và danh mục riêng của người dùng."],
        ["Transaction", "transactions", "Lưu các giao dịch thu/chi gắn với người dùng, ví và danh mục."],
        ["TransactionImage", "transaction_images", "Lưu đường dẫn ảnh hóa đơn đính kèm (/uploads/...) và văn bản OCR tương ứng."],
        ["Budget", "budgets", "Lưu hạn mức ngân sách theo tháng hoặc theo danh mục cụ thể, theo dõi số tiền đã chi."],
        ["RecurringTransaction", "recurring_transactions", "Lưu cấu hình giao dịch lặp lại (daily, weekly, monthly...), ngày chạy tiếp theo (next_run_date)."],
        ["AiScanLog", "ai_scan_logs", "Ghi lịch sử quét hóa đơn OCR/Gemini và phản hồi chỉnh sửa từ người dùng."],
        ["AiProductLog", "ai_product_logs", "Ghi lịch sử nhận diện đồ vật (YOLO) và danh mục gợi ý từ Random Forest."],
    ],
    [1.55, 1.55, 3.6],
)
add_p(
    "Mỗi Entity đi kèm một giao diện Repository kế thừa JpaRepository (tại gói repository/), hỗ trợ đầy đủ thao tác CRUD "
    "và các truy vấn lọc theo userId, khoảng thời gian (findByUserUserIdAndTransactionDateBetween) và trạng thái hoạt động. "
    "Để đảm bảo an toàn dữ liệu và tránh lộ thông tin nội bộ, Backend sử dụng các lớp DTO (dto/) khi trao đổi dữ liệu qua API."
)

add_h("3.2.3. Xác thực và bảo mật với Firebase Admin SDK", 3)
add_p("Toàn bộ API nghiệp vụ được bảo vệ bằng cơ chế xác thực không trạng thái (Stateless Authentication) thông qua Firebase ID Token:")
add_num(1, "Khởi tạo FirebaseApp từ tệp khóa firebase-service-account.json khi Backend khởi động.", "FirebaseConfig: ")
add_num(2, "Cấu hình Spring Security vô hiệu hóa session/CSRF, mở quyền truy cập cho các đường dẫn công khai (/api/auth/**, /uploads/**) và yêu cầu xác thực với các API còn lại.", "SecurityConfig: ")
add_num(3, "Bộ lọc kế thừa OncePerRequestFilter, đọc header Authorization: Bearer <idToken> ở mỗi request, gọi FirebaseAuth.getInstance().verifyIdToken(token) để xác minh chữ ký và thời hạn token. Nếu hợp lệ, thông tin người dùng được đưa vào SecurityContextHolder; nếu không hợp lệ hoặc hết hạn, hệ thống trả về mã lỗi 401 Unauthorized.", "FirebaseAuthFilter: ")
add_num(4, "Khi người dùng đăng nhập thành công trên ứng dụng Android bằng Email/Password hoặc Google Sign-In, app gọi POST /api/auth/firebase-login để Backend tự động tạo mới hoặc cập nhật thông tin người dùng trong MySQL (đồng thời đảm bảo người dùng luôn có ví mặc định \"Ví chính\"). Ngoài ra, hệ thống hỗ trợ POST /api/auth/demo-login phục vụ trải nghiệm nhanh dữ liệu mẫu.", "Đồng bộ người dùng (AuthController): ")

add_h("3.2.4. Xây dựng hệ thống RESTful API", 3)
add_p("Backend triển khai 11 Controller với tổng cộng 36 endpoints chuẩn RESTful, phân nhóm chức năng rõ ràng:")
add_table(
    ["Nhóm API", "Đường dẫn gốc", "Số endpoint", "Chức năng chính"],
    [
        ["Xác thực", "/api/auth", "2", "Đăng nhập Firebase/Google, đăng nhập chế độ Demo"],
        ["Người dùng", "/api/users", "3", "Xem, cập nhật hồ sơ cá nhân, tải ảnh đại diện (avatar)"],
        ["Ví tài chính", "/api/accounts", "4", "Thêm, xem, sửa, xóa ví tài chính"],
        ["Danh mục", "/api/categories", "4", "Thêm, xem, sửa, xóa danh mục thu/chi"],
        ["Giao dịch", "/api/transactions", "5", "Lấy danh sách (theo khoảng ngày), xem chi tiết, thêm, sửa, xóa giao dịch"],
        ["Ảnh giao dịch", "/api/transaction-images", "1", "Tải ảnh hóa đơn đính kèm giao dịch (multipart/form-data)"],
        ["Ngân sách", "/api/budgets", "5", "Quản lý và giám sát hạn mức ngân sách"],
        ["Giao dịch định kỳ", "/api/recurring-transactions", "5", "CRUD giao dịch định kỳ và API kích hoạt chạy thủ công (/trigger)"],
        ["Báo cáo thống kê", "/api/reports", "3", "Thống kê theo ngày (/daily), theo tháng (/monthly), theo danh mục (/by-category)"],
        ["AI Quét hóa đơn", "/api/ai-scan", "2", "Phân tích hóa đơn OCR/Gemini và gửi phản hồi người dùng"],
        ["AI Nhận diện đồ vật", "/api/ai-product", "2", "Phân loại đồ vật YOLO → Random Forest và gửi phản hồi người dùng"],
    ],
    [1.4, 1.9, 0.9, 2.5],
)
add_caption("[Chèn ảnh chụp gọi thử API trên Postman trả về JSON ApiResponse]", "Hình 3.13. Kết quả kiểm thử REST API trên Postman")

add_h("3.2.5. Cài đặt các nghiệp vụ cốt lõi và xử lý tự động", 3)
add_p("Các xử lý nghiệp vụ quan trọng được triển khai tại tầng service/ gồm:")
add_bullet("Sử dụng annotation @Transactional để đảm bảo tính nguyên tử. Khi tạo giao dịch mới, Backend kiểm tra ngày giao dịch không vượt quá ngày hiện tại, tự động gán \"Ví chính\" nếu chưa chọn ví, sau đó cộng/trừ số dư tương ứng. Khi sửa hoặc xóa giao dịch, hệ thống hoàn tác số dư cũ trước khi áp dụng số dư mới.", "Quản lý giao dịch và toàn vẹn số dư ví (TransactionService): ")
add_bullet("Khi xóa một giao dịch có đính kèm hóa đơn, Backend đồng thời xóa các tệp ảnh tương ứng trong thư mục uploads/ để tránh rác ổ đĩa (orphan files).", "Dọn dẹp tệp ảnh vật lý khi xóa giao dịch: ")
add_bullet("Kiểm tra không phân biệt hoa/thường và khoảng trắng dư khi thêm hoặc sửa danh mục, tránh tạo nhiều danh mục trùng tên cho cùng một người dùng.", "Chống trùng lặp danh mục (CategoryService): ")
add_bullet("Sử dụng @Scheduled để quét các giao dịch định kỳ đang hoạt động (is_active = true) đã đến hạn (next_run_date <= hôm nay), tự động sinh giao dịch thực tế, cập nhật số dư ví và tính toán mốc next_run_date kế tiếp.", "Tự động thực thi giao dịch định kỳ (RecurringTransactionService): ")
add_bullet("Hỗ trợ upload tệp dung lượng tối đa 50MB, đổi tên tệp theo UUID để tránh ghi đè, lưu vào thư mục uploads/ và ánh xạ ra đường dẫn /uploads/** để ứng dụng Android hiển thị ảnh.", "Lưu trữ và phục vụ tệp tĩnh (TransactionImageService, WebConfig): ")
add_bullet("Tổng hợp dữ liệu thu, chi, chênh lệch ròng và tỷ trọng chi tiêu theo từng danh mục để vẽ biểu đồ trên giao diện di động.", "Báo cáo và thống kê (ReportService): ")

add_h("3.2.6. Xử lý ngoại lệ và chuẩn hóa phản hồi", 3)
add_bullet("Mọi API đều trả về cấu trúc JSON thống nhất gồm 3 trường: success (boolean), message (thông báo tiếng Việt) và data (dữ liệu trả về hoặc null).", "Chuẩn hóa phản hồi (ApiResponse<T>): ")
add_bullet("Sử dụng @RestControllerAdvice để bắt và chuyển đổi các ngoại lệ (ResourceNotFoundException → 404, BadRequestException → 400, lỗi validate @Valid → 400, lỗi hệ thống khác → 500) thành phản hồi JSON dễ hiểu, giúp phía Android hiển thị thông báo chính xác cho người dùng.", "Xử lý lỗi tập trung (GlobalExceptionHandler): ")

add_h("3.2.7. Kiểm thử đơn vị (Unit Test)", 3)
add_p(
    "Các tầng Controller và Service cốt lõi được viết kiểm thử tự động bằng JUnit 5 và Mockito "
    "(tại src/test/java/com/example/financebackend/), bao phủ các luồng chính và trường hợp biên "
    "(kiểm tra trùng tên danh mục, không cho tạo giao dịch ngày tương lai, hoàn tác số dư khi xóa/sửa giao dịch, "
    "dọn dẹp ảnh vật lý, xác thực dữ liệu đầu vào...). Kết quả chạy kiểm thử đạt 88/88 test case thành công (PASS 100%)."
)
add_caption("[Chèn ảnh chụp terminal chạy mvn test hiển thị Tests run: 88, Failures: 0, Errors: 0]", "Hình 3.14. Kết quả chạy kiểm thử tự động Unit Test phía Backend")

# ==========================================================
# 3.3 TÍCH HỢP AI / MACHINE LEARNING
# ==========================================================
add_h("3.3. Tích hợp AI / Machine Learning", 2)
add_p(
    "Nhằm tự động hóa thao tác nhập liệu chi tiêu và giảm thời gian thao tác thủ công cho người dùng, "
    "hệ thống tích hợp hai đường ống AI (AI Pipelines) hoạt động song song:"
)

add_h("3.3.1. Nhận diện và bóc tách hóa đơn (ML Kit OCR + Gemini API)", 3)
add_num(1, "Khi người dùng chụp ảnh hoặc chọn ảnh hóa đơn trên ứng dụng Android (ScanBillActivity), Google ML Kit Text Recognition chạy ngoại tuyến ngay trên thiết bị để trích xuất văn bản thô (rawOcrText). Cách làm này giúp không phải tải toàn bộ file ảnh nặng lên API AI.", "Nhận diện ký tự quang học trên thiết bị (On-device OCR): ")
add_num(2, "Ứng dụng gửi chuỗi rawOcrText lên endpoint POST /api/ai-scan/classify. Backend (GeminiService) gọi Google Gemini API (gemini-3.5-flash-lite) kèm kỹ thuật Prompt Engineering chặt chẽ để trả về JSON chuẩn gồm 4 trường: merchant (tên cửa hàng), amount (tổng tiền thanh toán), date (ngày giao dịch) và category (từ khóa danh mục), với điểm tin cậy mặc định 0.95.", "Phân tích ngữ nghĩa bằng LLM (Cloud AI): ")
add_num(3, "Trong trường hợp mất kết nối mạng, hết hạn ngạch API hoặc dịch vụ Gemini không phản hồi, AiScanController tự động chuyển sang bộ phân tích biểu thức chính quy nội bộ (ReceiptParser) với điểm tin cậy 0.65, đảm bảo ứng dụng vẫn hoạt động liên tục không bị gián đoạn.", "Cơ chế dự phòng (Fallback Mechanism): ")
add_num(4, "Từ khóa danh mục được ánh xạ với danh mục của người dùng trong MySQL qua CategoryService.findCategoryByKeyword(). Mọi lần quét và chỉnh sửa của người dùng đều được ghi vào bảng ai_scan_logs (endpoint POST /api/ai-scan/feedback) phục vụ theo dõi độ chính xác và cải tiến mô hình về sau.", "Ánh xạ danh mục & lưu nhật ký học phản hồi: ")

add_h("3.3.2. Nhận diện đồ vật và gợi ý danh mục chi tiêu (YOLOv8 TFLite + Random Forest ONNX)", 3)
add_num(1, "Ảnh từ camera được đưa vào mô hình YOLOv8 đã huấn luyện tùy chỉnh và chuyển đổi sang định dạng TensorFlow Lite (yolo_product.tflite), chạy trực tiếp trên thiết bị Android (YoloDetector) để phát hiện nhãn đồ vật, tọa độ hộp bao (bounding box) và độ tin cậy, sau đó hiển thị trực quan lên màn hình qua BoundingBoxOverlay.", "Phát hiện đối tượng trên thiết bị (Edge AI): ")
add_num(2, "Danh sách đối tượng phát hiện từ YOLO được gửi lên POST /api/ai-product/classify. Backend (ProductClassifierService) sử dụng ONNX Runtime Java để suy luận trực tiếp mô hình Random Forest (random_forest_model.onnx), ánh xạ tập đặc trưng đối tượng sang danh mục chi tiêu tối ưu nhất.", "Phân loại danh mục trên Backend: ")
add_num(3, "Kết quả suy luận và phản hồi xác nhận của người dùng được lưu vào bảng ai_product_logs (endpoint POST /api/ai-product/feedback).", "Ghi nhận phản hồi: ")

# ==========================================================
# 3.4 TRIỂN KHAI VÀ CẤU HÌNH HỆ THỐNG
# ==========================================================
add_h("3.4. Triển khai và cấu hình hệ thống", 2)

add_h("3.4.1. Môi trường triển khai", 3)
add_bullet("MySQL 8.x (database personal_finance_app, bảng mã utf8mb4_unicode_ci), khởi tạo cấu trúc 9 bảng bằng database/schema.sql và nạp 11 danh mục thu/chi mặc định bằng database/seed_data.sql.", "Cơ sở dữ liệu: ")
add_bullet("JDK 21, Spring Boot 3.2.5 chạy tại cổng 8080, hỗ trợ đóng gói và triển khai qua docker-compose.yml. Các tệp ảnh hóa đơn và ảnh đại diện tải lên được lưu tại thư mục uploads/ và phục vụ qua đường dẫn /uploads/**.", "Backend: ")
add_bullet("Biên dịch bằng Gradle / Android Studio, tương thích thiết bị Android thật và máy ảo (Android Emulator). Tệp cấu hình ApiClient hỗ trợ thay đổi địa chỉ IP server động ngay trên màn hình đăng nhập (nhấn giữ logo ứng dụng): mặc định http://10.0.2.2:8080/ cho Emulator và http://<IP_MÁY_CHỦ>:8080/ cho điện thoại thật.", "Ứng dụng Android: ")

add_h("3.4.2. Cấu hình xác thực Firebase và Google Sign-In", 3)
add_num(1, "Tạo dự án trên Firebase Console và bật hai phương thức xác thực Email/Password và Google trong mục Authentication → Sign-in method.")
add_num(2, "Đăng ký ứng dụng Android với package_name là com.example.personalfinance, đồng thời bổ sung mã dấu vân tay chứng chỉ SHA-1 / SHA-256 của keystore dùng để ký APK (tạo OAuth 2.0 Android Client client_type: 1 bên cạnh Web Client client_type: 3).")
add_num(3, "Tải tệp google-services.json đặt vào android-app/app/google-services.json.")
add_num(4, "Tạo khóa riêng trong mục Project Settings → Service accounts, đổi tên thành firebase-service-account.json và đặt vào backend/src/main/resources/firebase-service-account.json để Backend xác thực ID Token.")

add_h("3.4.3. Cấu hình API Key và bảo mật thông tin nhạy cảm", 3)
add_bullet("Đăng ký khóa miễn phí tại Google AI Studio và cấu hình qua biến môi trường GEMINI_API_KEY (hoặc khai báo cục bộ trong backend/src/main/resources/ai-settings.properties với endpoint gemini-3.5-flash-lite).", "Gemini API Key: ")
add_bullet("Toàn bộ các tệp chứa thông tin xác thực và khóa bí mật gồm google-services.json, firebase-service-account.json, ai-settings.properties, tệp .env và *.keystore / *.jks đều được loại trừ trong tệp .gitignore để ngăn ngừa rủi ro lộ khóa khi đồng bộ mã nguồn lên kho lưu trữ trực tuyến.", "Bảo mật mã nguồn trên Git: ")

# ==========================================================
# CHƯƠNG 4
# ==========================================================
add_h("CHƯƠNG 4: KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN", 1)

add_h("4.1. Kết luận", 2)
add_p(
    "Sau quá trình nghiên cứu, phân tích thiết kế và triển khai thực tế, đồ án \"Xây dựng ứng dụng quản lý tài chính cá nhân "
    "trên nền tảng Android tích hợp nhận diện và phân loại chi tiêu bằng Trí tuệ Nhân tạo\" đã hoàn thành các mục tiêu đề ra:"
)
add_bullet("Xây dựng hoàn chỉnh ứng dụng di động bằng ngôn ngữ Kotlin theo kiến trúc MVVM, giao diện trực quan, dễ thao tác với đầy đủ các màn hình: Đăng nhập/Đăng ký (Email/Password, Google Sign-In, Chế độ Demo), Trang chủ, Danh sách giao dịch, Lịch giao dịch theo ngày, Chi tiêu định kỳ, Quản lý ví, Quản lý danh mục, Hạn mức ngân sách, Thống kê biểu đồ và Hồ sơ cá nhân.", "Về mặt ứng dụng Android (Frontend): ")
add_bullet("Xây dựng hệ thống Spring Boot 3.2.5 (Java 21) theo kiến trúc nhiều tầng gồm 11 Controller / 36 REST API, kết nối cơ sở dữ liệu MySQL (9 bảng), xác thực người dùng bằng Firebase Admin SDK và xử lý tự động các giao dịch định kỳ qua @Scheduled. Bộ kiểm thử đơn vị JUnit 5/Mockito đạt kết quả 88/88 test case PASS (100%).", "Về mặt máy chủ (Backend): ")
add_bullet("Tích hợp thành công hai luồng AI thực tế: (1) Quét hóa đơn lai bằng Google ML Kit Text Recognition offline kết hợp Google Gemini API (gemini-3.5-flash-lite) bóc tách JSON có cấu trúc và có cơ chế dự phòng bằng Regex nội bộ (ReceiptParser); (2) Nhận diện đồ vật bằng YOLOv8 TFLite chạy trực tiếp trên Android kết hợp Random Forest (ONNX Runtime Java) trên Backend.", "Về mặt Trí tuệ Nhân tạo (AI/ML): ")

add_p("Hạn chế còn tồn tại:", bold_prefix="")
add_bullet("Ứng dụng di động hiện mới phát triển trên nền tảng Android (Kotlin native), chưa hỗ trợ iOS.")
add_bullet("Độ chính xác của bước quét hóa đơn vẫn phụ thuộc nhiều vào chất lượng ảnh (ánh sáng, độ mờ, chữ viết tay) khi ML Kit đọc ký tự.")
add_bullet("Số lượng lớp vật thể nhận diện của mô hình YOLOv8 còn giới hạn trong phạm vi tập dữ liệu đã thu thập và huấn luyện.")

add_h("4.2. Hướng phát triển", 2)
add_bullet("Đóng gói và triển khai Backend/MySQL lên máy chủ Cloud (HTTPS), cấu hình bản phát hành Release AAB đưa lên Google Play Store; mở rộng thêm giao diện iOS (SwiftUI hoặc Flutter/KMP) tái sử dụng chung hệ thống Backend.", "Triển khai đa nền tảng và Cloud: ")
add_bullet("Bổ sung dữ liệu huấn luyện hóa đơn in nhiệt tiếng Việt và mở rộng tập lớp vật thể cho YOLOv8; khai thác dữ liệu phản hồi từ ai_scan_logs và ai_product_logs để tái huấn luyện định kỳ.", "Nâng cao năng lực AI: ")
add_bullet("Xây dựng mô hình học máy chuỗi thời gian (Time-series / Regression) phân tích lịch sử giao dịch để dự đoán chi tiêu tháng tiếp theo và gửi thông báo đẩy (FCM) khi sắp vượt hạn mức ngân sách.", "Dự báo xu hướng chi tiêu và cảnh báo thông minh: ")
add_bullet("Hỗ trợ đồng bộ biến động số dư từ thông báo ngân hàng, xuất báo cáo PDF/Excel và quản lý tài chính nhóm/gia đình.", "Tích hợp nâng cao: ")

# ==========================================================
# CHƯƠNG 5
# ==========================================================
add_h("CHƯƠNG 5: HƯỚNG DẪN CÀI ĐẶT VÀ KHỞI CHẠY HỆ THỐNG", 1)

add_h("5.1. Yêu cầu môi trường", 2)
add_bullet("JDK 21, Maven 3.9+, MySQL 8.0+ (hoặc Docker Desktop), Android Studio (Gradle, Android SDK 24–34).", "Phần mềm: ")
add_bullet("Máy ảo Android Emulator hoặc điện thoại Android thật bật USB Debugging.", "Thiết bị kiểm thử: ")
add_bullet("Tài khoản Google để cấu hình Firebase Console và lấy khóa API tại Google AI Studio.", "Tài khoản dịch vụ: ")

add_h("5.2. Khởi tạo cơ sở dữ liệu MySQL", 2)
add_num(1, "Tạo cơ sở dữ liệu personal_finance_app và nạp cấu trúc bảng bằng tệp database/schema.sql.")
add_num(2, "Nạp danh mục thu/chi mặc định bằng tệp database/seed_data.sql.")

add_h("5.3. Cấu hình và chạy Backend (Spring Boot)", 2)
add_num(1, "Tải tệp khóa dịch vụ từ Firebase Console → Project Settings → Service accounts, đổi tên thành firebase-service-account.json và đặt vào backend/src/main/resources/.")
add_num(2, "Cấu hình biến môi trường GEMINI_API_KEY (hoặc điền cục bộ trong backend/src/main/resources/ai-settings.properties với endpoint gemini-3.5-flash-lite). Lưu ý: các tệp chứa khóa nhạy cảm đã được loại trừ trong .gitignore.")
add_num(3, "Khởi chạy Backend (cổng 8080) bằng IntelliJ IDEA, lệnh Maven (mvn spring-boot:run), hoặc chạy bằng docker compose up --build.")
add_num(4, "Kiểm thử đơn vị Backend bằng lệnh mvn test với JDK 21.")

add_h("5.4. Cấu hình và chạy ứng dụng Android", 2)
add_num(1, "Trên Firebase Console, bật đăng nhập Email/Password và Google; thêm ứng dụng Android với package_name là com.example.personalfinance kèm mã SHA-1 / SHA-256 của keystore trên máy.")
add_num(2, "Tải tệp google-services.json đặt vào android-app/app/google-services.json.")
add_num(3, "Mở thư mục android-app/ bằng Android Studio, thực hiện Sync Project with Gradle Files và nhấn Run để cài ứng dụng lên máy ảo hoặc điện thoại thật.")
add_num(4, "Kết nối Backend: trên Emulator dùng mặc định http://10.0.2.2:8080/; trên điện thoại thật kết nối chung Wi-Fi với máy tính, nhấn giữ Logo ứng dụng tại màn hình Đăng nhập và nhập địa chỉ IPv4 của máy chủ.")

# ==========================================================
# CHƯƠNG 6
# ==========================================================
add_h("CHƯƠNG 6: TÀI LIỆU THAM KHẢO (BỔ SUNG)", 1)
refs = [
    "[5] Google Developers, ML Kit Text Recognition v2 Documentation, https://developers.google.com/ml-kit/vision/text-recognition/v2",
    "[6] Google AI for Developers, Gemini API Documentation, https://ai.google.dev/gemini-api/docs",
    "[7] Ultralytics, YOLOv8 Documentation & TFLite Export, https://docs.ultralytics.com/",
    "[8] Microsoft, ONNX Runtime Documentation, https://onnxruntime.ai/docs/",
    "[9] VMware / Spring, Spring Boot 3 Reference Documentation, https://docs.spring.io/spring-boot/docs/current/reference/html/",
    "[10] Android Developers, Guide to App Architecture (MVVM), https://developer.android.com/topic/architecture",
    "[11] Docker Inc., Docker Compose Documentation, https://docs.docker.com/compose/",
]
for ref in refs:
    add_p(ref, align=WD_ALIGN_PARAGRAPH.LEFT)

doc.save(OUT_PATH)
print(f"SUCCESS: Saved {OUT_PATH} ({os.path.getsize(OUT_PATH)} bytes)")
