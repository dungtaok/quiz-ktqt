#!/usr/bin/env python3
"""Builds KTQT web/data.js from built-in KTQT curriculum + slides/ + cauhoi/."""
import os
import re
import json
from urllib.parse import quote

WEB_DIR = os.path.dirname(os.path.abspath(__file__))
KTQT_DIR = os.path.dirname(WEB_DIR)
SLIDES_DIR = os.path.join(KTQT_DIR, 'slides')
CAUHOI_DIR = os.path.join(KTQT_DIR, 'cauhoi')

os.makedirs(SLIDES_DIR, exist_ok=True)
os.makedirs(CAUHOI_DIR, exist_ok=True)

# ---------------------------------------------------------------------------
# Built-in 6-Chapter Managerial Accounting (Ke toan quan tri) Content
# ---------------------------------------------------------------------------
OUTLINE = [
    {
        'title': 'CHƯƠNG 1. TỔNG QUAN VỀ KẾ TOÁN QUẢN TRỊ',
        'content': """### 1.1. Khái niệm & Vai trò
- **Kế toán quản trị (Managerial Accounting):** Thu thập, xử lý, phân tích và cung cấp thông tin kinh tế – tài chính theo yêu cầu quản trị nội bộ nhằm phục vụ chức năng **lập kế hoạch, tổ chức thực hiện, kiểm soát và ra quyết định**.
- **So sánh Kế toán tài chính (KTTC) và Kế toán quản trị (KTQT):**

| Tiêu chí | Kế toán tài chính (KTTC) | Kế toán quản trị (KTQT) |
| :--- | :--- | :--- |
| Đối tượng sử dụng | Bên ngoài (cổ đông, ngân hàng, cơ quan thuế) | Nhà quản trị nội bộ doanh nghiệp |
| Tính pháp lý | Bắt buộc tuân thủ chuẩn mực (VAS/IFRS) | Linh hoạt, không bắt buộc theo mẫu nhà nước |
| Định hướng thời gian | Phản ánh quá khứ (lịch sử) | Hướng về tương lai (dự toán, dự báo) |
| Đặc điểm thông tin | Chính xác, tổng hợp toàn doanh nghiệp | Kịp thời, chi tiết theo bộ phận/sản phẩm |

### 1.2. Các chức năng của nhà quản trị
- Lập kế hoạch (Planning) → Tổ chức & điều hành (Directing) → Kiểm soát (Controlling) → Ra quyết định (Decision Making)."""
    },
    {
        'title': 'CHƯƠNG 2. PHÂN LOẠI CHI PHÍ & GIÁ THÀNH SẢN PHẨM',
        'content': """### 2.1. Phân loại theo chức năng hoạt động
- **Chi phí sản xuất:** Nguyên vật liệu trực tiếp (NVLTT), Nhân công trực tiếp (NCTT), Sản xuất chung (SXC).
  - *Chi phí ban đầu (Prime Cost)* = NVLTT + NCTT.
  - *Chi phí chuyển đổi (Conversion Cost)* = NCTT + SXC.
- **Chi phí ngoài sản xuất (Chi phí thời kỳ):** Chi phí bán hàng + Chi phí quản lý doanh nghiệp.

### 2.2. Phân loại theo cách ứng xử của chi phí (Trọng tâm)
- **Biến phí (Variable Cost – VC):** Tổng biến phí thay đổi tỷ lệ thuận với mức độ hoạt động; **biến phí đơn vị ($v$) không đổi** trong phạm vi phù hợp.
- **Định phí (Fixed Cost – FC):** Tổng định phí không đổi trong phạm vi phù hợp; **định phí đơn vị giảm** khi sản lượng tăng.
- **Chi phí hỗn hợp:** Gồm cả yếu tố định phí và biến phí ($Y = a + bX$). Tách bằng **phương pháp cực đại – cực tiểu (High-Low)** hoặc **bình phương bé nhất**:
  - $b = \\frac{Y_{\\max} - Y_{\\min}}{X_{\\max} - X_{\\min}}$, $a = Y_{\\max} - b \\times X_{\\max}$.

### 2.3. Chi phí phục vụ ra quyết định
- **Chi phí chênh lệch (Differential Cost)**, **Chi phí cơ hội (Opportunity Cost)**, **Chi phí chìm (Sunk Cost – không thích hợp cho ra quyết định)**."""
    },
    {
        'title': 'CHƯƠNG 3. PHÂN TÍCH MỐI QUAN HỆ CHI PHÍ – KHỐI LƯỢNG – LỢI NHUẬN (CVP)',
        'content': """### 3.1. Các chỉ tiêu nền tảng
- **Số dư đảm phí đơn vị:** $cm = p - v$ (Giá bán đơn vị $-$ Biến phí đơn vị).
- **Tổng số dư đảm phí:** $CM = Q(p - v) = \\text{Doanh thu} - \\text{Tổng biến phí}$.
- **Tỷ lệ số dư đảm phí:** $CMR = \\frac{p - v}{p} = \\frac{CM}{\\text{Doanh thu}}$.
- **Lợi nhuận:** $LN = CM - FC = Q(p - v) - FC$.

### 3.2. Điểm hòa vốn & Sản lượng mục tiêu
- **Sản lượng hòa vốn:** $Q_{hv} = \\frac{FC}{p - v}$.
- **Doanh thu hòa vốn:** $DT_{hv} = \\frac{FC}{CMR}$.
- **Sản lượng đạt lợi nhuận mục tiêu ($LN_{mt}$):** $Q_{mt} = \\frac{FC + LN_{mt}}{p - v}$.
- **Số dư an toàn (Margin of Safety):** $DT_{at} = DT_{dự kiến} - DT_{hv}$; Tỷ lệ an toàn $= \\frac{DT_{at}}{DT_{dự kiến}}$.
- **Độ lớn đòn bẩy kinh doanh (DOL):** $DOL = \\frac{CM}{LN}$ (khi doanh thu tăng $x\\%$, lợi nhuận tăng $DOL \\times x\\%$)."""
    },
    {
        'title': 'CHƯƠNG 4. DỰ TOÁN NGÂN SÁCH (MASTER BUDGET)',
        'content': """### 4.1. Trình tự lập hệ thống dự toán
1. **Dự toán tiêu thụ (Sales Budget)** — Điểm xuất phát quan trọng nhất.
2. **Dự toán sản xuất:** $\\text{SL sản xuất} = \\text{SL tiêu thụ} + \\text{Tồn cuối kỳ} - \\text{Tồn đầu kỳ}$.
3. **Dự toán NVLTT, NCTT, SXC** (Lưu ý: lượng NVL cần mua = Nhu cầu SX + Tồn cuối kỳ $-$ Tồn đầu kỳ).
4. **Dự toán chi phí bán hàng & QLDN**.
5. **Dự toán tiền mặt (Cash Budget):** Thu tiền – Chi tiền – Vay/Trả nợ để đảm bảo số dư tiền tối thiểu.
6. **Báo cáo kết quả kinh doanh & Bảng cân đối kế toán dự toán**.

### 4.2. Dự toán tĩnh vs Dự toán linh hoạt
- **Dự toán tĩnh (Static Budget):** Lập cho một mức hoạt động duy nhất ban đầu.
- **Dự toán linh hoạt (Flexible Budget):** Điều chỉnh chi phí theo mức độ hoạt động thực tế để đánh giá hiệu quả kiểm soát chi phí chính xác."""
    },
    {
        'title': 'CHƯƠNG 5. CHI PHÍ TIÊU CHUẨN & PHÂN TÍCH BIẾN ĐỘNG',
        'content': """### 5.1. Nguyên tắc phân tích biến động (Variance Analysis)
- Biến động **thuận lợi (F – Favorable):** Chi phí thực tế < Chi phí tiêu chuẩn.
- Biến động **bất lợi (U – Unfavorable):** Chi phí thực tế > Chi phí tiêu chuẩn.

### 5.2. Công thức biến động NVLTT & NCTT
- **Biến động giá NVLTT:** $(P_1 - P_0) \\times Q_{mua}$ (thuộc trách nhiệm bộ phận mua hàng).
- **Biến động lượng NVLTT:** $(Q_1 - Q_0) \\times P_0$ (thuộc trách nhiệm bộ phận sản xuất).
- **Biến động đơn giá NCTT (Rate Variance):** $(R_1 - R_0) \\times H_1$.
- **Biến động hiệu suất/thời gian NCTT (Efficiency Variance):** $(H_1 - H_0) \\times R_0$.
- **SXC khả biến:** Biến động chi tiêu & Biến động hiệu suất; **SXC cố định:** Biến động dự toán & Biến động khối lượng."""
    },
    {
        'title': 'CHƯƠNG 6. THÔNG TIN THÍCH HỢP CHO RA QUYẾT ĐỊNH NGẮN HẠN',
        'content': """### 6.1. Nguyên tắc nhận diện thông tin thích hợp (Relevant Information)
- Thông tin thích hợp phải thỏa mãn đồng thời **2 điều kiện:** (1) Xảy ra trong **tương lai** và (2) Có sự **khác biệt** giữa các phương án.
- **Chi phí chìm (Sunk Cost)** và định phí chung không đổi là **không thích hợp**.

### 6.2. Các tình huống ra quyết định ngắn hạn điển hình
1. **Chấp nhận hay từ chối đơn hàng đặc biệt:** Chấp nhận nếu giá bán đặc biệt > biến phí tăng thêm + định phí tăng thêm (khi còn năng lực nhàn rỗi).
2. **Tự sản xuất hay mua ngoài (Make or Buy):** So sánh chi phí sản xuất có thể tránh được (+ chi phí cơ hội) với giá mua ngoài.
3. **Tiếp tục kinh doanh hay loại bỏ một bộ phận:** Chỉ loại bỏ nếu định phí tránh được > số dư đảm phí mất đi.
4. **Bán ngay hay tiếp tục chế biến:** Tiếp tục chế biến nếu **Doanh thu tăng thêm > Chi phí chế biến tăng thêm** (chi phí chung phân bổ trước điểm tách là chi phí chìm).
5. **Tối ưu hóa cơ cấu sản phẩm khi có nguồn lực giới hạn:** Ưu tiên sản phẩm có **Số dư đảm phí trên 1 đơn vị nguồn lực giới hạn** cao nhất."""
    }
]

BUILTIN_QUIZZES = [
    # Chuong 1
    {'chapter': 'Chương 1', 'difficulty': 'easy', 'topic': 'Khái niệm KTQT',
     'question': 'Đối tượng sử dụng chủ yếu báo cáo của Kế toán quản trị là ai?',
     'options': {'A': 'Cơ quan thuế và cơ quan thống kê', 'B': 'Các nhà quản trị nội bộ doanh nghiệp', 'C': 'Ngân hàng và chủ nợ bên ngoài', 'D': 'Nhà đầu tư trên thị trường chứng khoán'},
     'answer': 'B', 'explanation': 'Kế toán quản trị phục vụ nhu cầu lập kế hoạch, kiểm soát và ra quyết định của nhà quản trị bên trong doanh nghiệp.'},
    {'chapter': 'Chương 1', 'difficulty': 'easy', 'topic': 'So sánh KTTC & KTQT',
     'question': 'Đặc điểm nào sau đây thuộc về Kế toán quản trị thay vì Kế toán tài chính?',
     'options': {'A': 'Bắt buộc tuân thủ nghiêm ngặt chuẩn mực kế toán quốc gia', 'B': 'Chỉ phản ánh các sự kiện đã xảy ra trong quá khứ', 'C': 'Chú trọng tính kịp thời, linh hoạt và định hướng tương lai', 'D': 'Bắt buộc phải kiểm toán độc lập hàng năm'},
     'answer': 'C', 'explanation': 'KTQT linh hoạt, không bắt buộc theo mẫu pháp định, ưu tiên tính kịp thời và thông tin dự báo tương lai.'},
    {'chapter': 'Chương 1', 'difficulty': 'medium', 'topic': 'Chức năng quản trị',
     'question': 'Việc lập dự toán ngân sách năm tới phục vụ trực tiếp chức năng nào của nhà quản trị?',
     'options': {'A': 'Lập kế hoạch (Planning)', 'B': 'Kiểm toán báo cáo tài chính', 'C': 'Kê khai thuế thu nhập doanh nghiệp', 'D': 'Lưu trữ chứng từ lịch sử'},
     'answer': 'A', 'explanation': 'Dự toán ngân sách lượng hóa các mục tiêu trong tương lai, thuộc chức năng lập kế hoạch.'},
    {'chapter': 'Chương 1', 'difficulty': 'medium', 'topic': 'Phạm vi báo cáo',
     'question': 'Báo cáo Kế toán quản trị thường tập trung phân tích ở phạm vi nào?',
     'options': {'A': 'Chỉ tổng hợp toàn bộ doanh nghiệp', 'B': 'Chi tiết theo từng bộ phận, phân xưởng, dòng sản phẩm hoặc khu vực', 'C': 'Chỉ báo cáo số dư tiền mặt cuối năm', 'D': 'Chỉ báo cáo nghĩa vụ nộp ngân sách'},
     'answer': 'B', 'explanation': 'Nhà quản trị cần thông tin chi tiết theo từng phân đoạn để đánh giá hiệu quả và điều hành.'},
    {'chapter': 'Chương 1', 'difficulty': 'hard', 'topic': 'Đạo đức & Quản trị',
     'question': 'Khi có sự đánh đổi giữa "độ chính xác tuyệt đối nhưng chậm 2 tuần" và "ước tính hợp lý nhưng có ngay trong ngày" để chốt giá đấu thầu, Kế toán quản trị ưu tiên yếu tố nào?',
     'options': {'A': 'Độ chính xác tuyệt đối dù mất cơ hội đấu thầu', 'B': 'Tính kịp thời và thích hợp để hỗ trợ ra quyết định đúng lúc', 'C': 'Chờ kiểm toán viên xác nhận mới báo cáo', 'D': 'Không cung cấp bất kỳ số liệu nào'},
     'answer': 'B', 'explanation': 'KTQT đặt tính thích hợp và kịp thời lên hàng đầu khi hỗ trợ ra quyết định kinh doanh.'},

    # Chuong 2
    {'chapter': 'Chương 2', 'difficulty': 'easy', 'topic': 'Chi phí sản xuất',
     'question': 'Chi phí chuyển đổi (Conversion Cost) bao gồm hai khoản mục nào?',
     'options': {'A': 'NVL trực tiếp và Nhân công trực tiếp', 'B': 'Nhân công trực tiếp và Chi phí sản xuất chung', 'C': 'NVL trực tiếp và Chi phí bán hàng', 'D': 'Chi phí bán hàng và Chi phí QLDN'},
     'answer': 'B', 'explanation': 'Chi phí chuyển đổi = NCTT + SXC (chi phí để chuyển đổi NVL thành thành phẩm).'},
    {'chapter': 'Chương 2', 'difficulty': 'easy', 'topic': 'Ứng xử chi phí',
     'question': 'Trong phạm vi hoạt động phù hợp, khi sản lượng sản xuất tăng lên thì phát biểu nào sau đây đúng?',
     'options': {'A': 'Biến phí đơn vị tăng và tổng định phí tăng', 'B': 'Biến phí đơn vị không đổi và định phí đơn vị giảm', 'C': 'Tổng biến phí không đổi và định phí đơn vị tăng', 'D': 'Tổng định phí giảm và biến phí đơn vị giảm'},
     'answer': 'B', 'explanation': 'Biến phí đơn vị (v) không đổi; tổng định phí (FC) không đổi nên định phí trên 1 đơn vị (FC/Q) giảm khi Q tăng.'},
    {'chapter': 'Chương 2', 'difficulty': 'medium', 'topic': 'Phương pháp cực đại - cực tiểu',
     'question': 'Chi phí bảo trì ở mức cao nhất 2.000 giờ máy là 50 triệu đồng, ở mức thấp nhất 1.000 giờ máy là 32 triệu đồng. Theo phương pháp High-Low, biến phí mỗi giờ máy và định phí bảo trì lần lượt là:',
     'options': {'A': '18.000 đ/giờ và 14 triệu đồng', 'B': '25.000 đ/giờ và 0 đồng', 'C': '16.000 đ/giờ và 18 triệu đồng', 'D': '18.000 đ/giờ và 32 triệu đồng'},
     'answer': 'A', 'explanation': 'b = (50 - 32) / (2000 - 1000) = 0,018 triệu = 18.000 đ/giờ; a = 50 - 0,018×2000 = 14 triệu đồng.'},
    {'chapter': 'Chương 2', 'difficulty': 'medium', 'topic': 'Chi phí chìm',
     'question': 'Một máy móc đã mua cách đây 3 năm với nguyên giá 500 triệu đồng, giá trị còn lại 200 triệu đồng. Khi cân nhắc thay máy mới, giá trị 200 triệu đồng này được gọi là:',
     'options': {'A': 'Chi phí cơ hội', 'B': 'Chi phí chìm (Sunk Cost)', 'C': 'Biến phí tăng thêm', 'D': 'Chi phí thời kỳ'},
     'answer': 'B', 'explanation': 'Giá trị lịch sử đã chi không thể thay đổi bởi quyết định hiện tại là chi phí chìm.'},
    {'chapter': 'Chương 2', 'difficulty': 'hard', 'topic': 'Chi phí cơ hội',
     'question': 'Nếu doanh nghiệp dùng một nhà xưởng đang cho thuê với giá 40 triệu/tháng để mở dây chuyền sản xuất mới, khoản 40 triệu/tháng mất đi này được phân loại là gì?',
     'options': {'A': 'Chi phí chìm không cần quan tâm', 'B': 'Chi phí cơ hội (Opportunity Cost) – thông tin thích hợp cần tính vào phương án', 'C': 'Chi phí nguyên vật liệu trực tiếp', 'D': 'Định phí chung không tránh được'},
     'answer': 'B', 'explanation': 'Lợi ích bị bỏ qua khi chọn phương án này thay vì phương án tốt nhất kế tiếp là chi phí cơ hội.'},

    # Chuong 3
    {'chapter': 'Chương 3', 'difficulty': 'easy', 'topic': 'Số dư đảm phí',
     'question': 'Sản phẩm có giá bán 200.000 đ/sp, biến phí đơn vị 120.000 đ/sp. Tỷ lệ số dư đảm phí (CMR) là bao nhiêu?',
     'options': {'A': '60%', 'B': '40%', 'C': '80%', 'D': '25%'},
     'answer': 'B', 'explanation': 'cm = 200.000 - 120.000 = 80.000 đ; CMR = 80.000 / 200.000 = 40%.'},
    {'chapter': 'Chương 3', 'difficulty': 'easy', 'topic': 'Điểm hòa vốn',
     'question': 'Với định phí 400 triệu đồng, giá bán 100.000 đ/sp và biến phí 60.000 đ/sp, sản lượng hòa vốn là:',
     'options': {'A': '4.000 sản phẩm', 'B': '6.667 sản phẩm', 'C': '10.000 sản phẩm', 'D': '8.000 sản phẩm'},
     'answer': 'C', 'explanation': 'Q_hv = 400.000.000 / (100.000 - 60.000) = 10.000 sản phẩm.'},
    {'chapter': 'Chương 3', 'difficulty': 'medium', 'topic': 'Lợi nhuận mục tiêu',
     'question': 'Tiếp dữ liệu câu trên (FC = 400 triệu, cm = 40.000 đ/sp), để đạt lợi nhuận trước thuế 120 triệu đồng cần bán bao nhiêu sản phẩm?',
     'options': {'A': '12.000 sản phẩm', 'B': '13.000 sản phẩm', 'C': '15.000 sản phẩm', 'D': '11.000 sản phẩm'},
     'answer': 'B', 'explanation': 'Q_mt = (400 + 120) triệu / 0,04 triệu = 13.000 sản phẩm.'},
    {'chapter': 'Chương 3', 'difficulty': 'medium', 'topic': 'Đòn bẩy kinh doanh',
     'question': 'Một doanh nghiệp có tổng số dư đảm phí 600 triệu và lợi nhuận 150 triệu. Nếu doanh thu tăng 10% (kết cấu không đổi) thì lợi nhuận sẽ tăng bao nhiêu phần trăm?',
     'options': {'A': '10%', 'B': '25%', 'C': '40%', 'D': '60%'},
     'answer': 'C', 'explanation': 'DOL = CM / LN = 600 / 150 = 4. Doanh thu tăng 10% => Lợi nhuận tăng 4 × 10% = 40%.'},
    {'chapter': 'Chương 3', 'difficulty': 'hard', 'topic': 'Số dư an toàn',
     'question': 'Doanh thu thực tế 2.000 triệu, tỷ lệ số dư đảm phí 30%, định phí 450 triệu. Tỷ lệ số dư an toàn bằng bao nhiêu?',
     'options': {'A': '25%', 'B': '30%', 'C': '75%', 'D': '15%'},
     'answer': 'A', 'explanation': 'DT_hv = 450 / 0,3 = 1.500 triệu => DT_at = 2.000 - 1.500 = 500 triệu => Tỷ lệ an toàn = 500 / 2.000 = 25%.'},

    # Chuong 4
    {'chapter': 'Chương 4', 'difficulty': 'easy', 'topic': 'Trình tự dự toán',
     'question': 'Dự toán nào luôn là điểm khởi đầu để lập toàn bộ hệ thống dự toán tổng thể (Master Budget)?',
     'options': {'A': 'Dự toán tiền mặt', 'B': 'Dự toán tiêu thụ (bán hàng)', 'C': 'Dự toán chi phí quản lý', 'D': 'Dự toán bảng cân đối kế toán'},
     'answer': 'B', 'explanation': 'Mọi dự toán sản xuất, mua hàng, chi phí và dòng tiền đều phụ thuộc vào sản lượng & doanh thu dự kiến tiêu thụ.'},
    {'chapter': 'Chương 4', 'difficulty': 'easy', 'topic': 'Dự toán sản xuất',
     'question': 'Công thức tính sản lượng cần sản xuất trong kỳ là:',
     'options': {'A': 'SL tiêu thụ + Tồn đầu kỳ - Tồn cuối kỳ', 'B': 'SL tiêu thụ + Tồn cuối kỳ - Tồn đầu kỳ', 'C': 'SL tiêu thụ - Tồn cuối kỳ - Tồn đầu kỳ', 'D': 'Tồn đầu kỳ + Tồn cuối kỳ'},
     'answer': 'B', 'explanation': 'Nhu cầu sản xuất = Lượng bán dự kiến + Tồn kho mong muốn cuối kỳ - Tồn kho đầu kỳ.'},
    {'chapter': 'Chương 4', 'difficulty': 'medium', 'topic': 'Dự toán tiền mặt',
     'question': 'Khoản mục nào sau đây KHÔNG được tính vào dòng chi tiền trong Dự toán tiền mặt?',
     'options': {'A': 'Chi trả lương công nhân', 'B': 'Chi phí khấu hao tài sản cố định', 'C': 'Chi mua nguyên vật liệu trả ngay', 'D': 'Chi nộp thuế TNDN'},
     'answer': 'B', 'explanation': 'Khấu hao là chi phí không bằng tiền (non-cash expense) nên không xuất hiện trong dự toán chi tiền.'},
    {'chapter': 'Chương 4', 'difficulty': 'medium', 'topic': 'Tính sản lượng SX',
     'question': 'Quý 2 dự kiến bán 5.000 sp, tồn đầu kỳ 600 sp, tồn cuối kỳ mong muốn bằng 20% lượng bán trong quý. Sản lượng cần sản xuất ở Quý 2 là:',
     'options': {'A': '5.400 sản phẩm', 'B': '4.600 sản phẩm', 'C': '6.000 sản phẩm', 'D': '5.000 sản phẩm'},
     'answer': 'A', 'explanation': 'Tồn cuối kỳ = 20% × 5.000 = 1.000 sp => SL SX = 5.000 + 1.000 - 600 = 5.400 sp.'},
    {'chapter': 'Chương 4', 'difficulty': 'hard', 'topic': 'Dự toán linh hoạt',
     'question': 'Tại sao cần lập Dự toán linh hoạt (Flexible Budget) thay vì chỉ so sánh kết quả thực tế với Dự toán tĩnh ban đầu?',
     'options': {'A': 'Vì dự toán tĩnh không tính đến thuế', 'B': 'Vì khi sản lượng thực tế khác sản lượng kế hoạch, so sánh với dự toán tĩnh sẽ lẫn lộn giữa biến động do sản lượng và biến động do kiểm soát chi phí', 'C': 'Vì dự toán linh hoạt luôn cho lợi nhuận cao hơn', 'D': 'Vì dự toán tĩnh chỉ lập cho bộ phận bán hàng'},
     'answer': 'B', 'explanation': 'Dự toán linh hoạt quy đổi chi phí định mức về đúng mức hoạt động thực tế để tách bạch hiệu quả kiểm soát chi phí.'},

    # Chuong 5
    {'chapter': 'Chương 5', 'difficulty': 'easy', 'topic': 'Khái niệm biến động',
     'question': 'Trong phân tích chi phí tiêu chuẩn, biến động chi phí được gọi là Thuận lợi (F) khi nào?',
     'options': {'A': 'Chi phí thực tế lớn hơn chi phí tiêu chuẩn', 'B': 'Chi phí thực tế nhỏ hơn chi phí tiêu chuẩn', 'C': 'Doanh thu thực tế nhỏ hơn dự toán', 'D': 'Sản lượng thực tế bằng 0'},
     'answer': 'B', 'explanation': 'Chi phí thực tế thấp hơn tiêu chuẩn giúp tăng lợi nhuận => biến động thuận lợi (Favorable).'},
    {'chapter': 'Chương 5', 'difficulty': 'medium', 'topic': 'Biến động giá NVL',
     'question': 'Doanh nghiệp mua 2.000 kg NVL với giá thực tế 52.000 đ/kg (giá tiêu chuẩn 50.000 đ/kg). Biến động giá NVL là:',
     'options': {'A': '4.000.000 đ (F)', 'B': '4.000.000 đ (U)', 'C': '2.000.000 đ (U)', 'D': '104.000.000 đ (F)'},
     'answer': 'B', 'explanation': '(P1 - P0) × Q_mua = (52.000 - 50.000) × 2.000 = +4.000.000 đ (chi cao hơn chuẩn => Bất lợi U).'},
    {'chapter': 'Chương 5', 'difficulty': 'medium', 'topic': 'Trách nhiệm biến động',
     'question': 'Biến động lượng NVL trực tiếp thường thuộc trách nhiệm chính của bộ phận nào?',
     'options': {'A': 'Bộ phận quản lý sản xuất (phân xưởng)', 'B': 'Bộ phận kế toán tài chính', 'C': 'Bộ phận truyền thông', 'D': 'Ngân hàng cho vay'},
     'answer': 'A', 'explanation': 'Bộ phận sản xuất kiểm soát định mức tiêu hao NVL (trừ trường hợp mua NVL kém chất lượng từ bộ phận mua hàng).'},
    {'chapter': 'Chương 5', 'difficulty': 'hard', 'topic': 'Biến động hiệu suất NCTT',
     'question': 'Định mức 2 giờ công/sp với đơn giá chuẩn 40.000 đ/giờ. Thực tế sản xuất 500 sp hết 950 giờ công với đơn giá 42.000 đ/giờ. Biến động hiệu suất (thời gian) NCTT là:',
     'options': {'A': '2.000.000 đ (F)', 'B': '2.000.000 đ (U)', 'C': '1.900.000 đ (U)', 'D': '2.100.000 đ (F)'},
     'answer': 'A', 'explanation': 'H0 = 500 × 2 = 1.000 giờ; H1 = 950 giờ => (950 - 1.000) × 40.000 = -2.000.000 đ (tiết kiệm 50 giờ => Thuận lợi F).'},
    {'chapter': 'Chương 5', 'difficulty': 'hard', 'topic': 'Mối liên hệ biến động',
     'question': 'Nếu bộ phận mua hàng mua NVL giá rẻ hơn chuẩn nhưng chất lượng kém làm tăng phế phẩm khi sản xuất, hai biến động nào thường xảy ra đồng thời?',
     'options': {'A': 'Biến động giá thuận lợi (F) và biến động lượng bất lợi (U)', 'B': 'Cả biến động giá và biến động lượng đều thuận lợi (F)', 'C': 'Biến động giá bất lợi (U) và biến động lượng thuận lợi (F)', 'D': 'Không ảnh hưởng tới biến động nào'},
     'answer': 'A', 'explanation': 'Mua rẻ tạo biến động giá (F), nhưng chất lượng kém gây hao hụt lớn tạo biến động lượng (U).'},

    # Chuong 6
    {'chapter': 'Chương 6', 'difficulty': 'easy', 'topic': 'Thông tin thích hợp',
     'question': 'Một thông tin được coi là thích hợp cho việc ra quyết định ngắn hạn khi thỏa mãn hai điều kiện nào?',
     'options': {'A': 'Đã xảy ra trong quá khứ và giống nhau giữa các phương án', 'B': 'Liên quan tới tương lai và có sự khác biệt giữa các phương án', 'C': 'Có giá trị lớn hơn 1 tỷ đồng và đã ghi sổ KTTC', 'D': 'Chỉ bao gồm định phí chung của công ty'},
     'answer': 'B', 'explanation': 'Thông tin thích hợp phải là chi phí/doanh thu tương lai và khác biệt giữa các phương án.'},
    {'chapter': 'Chương 6', 'difficulty': 'medium', 'topic': 'Đơn hàng đặc biệt',
     'question': 'Công ty còn năng lực nhàn rỗi, sản phẩm có biến phí 70.000 đ/sp, định phí phân bổ 30.000 đ/sp, giá bán thường 120.000 đ/sp. Khách đặt đơn đặc biệt 1.000 sp với giá 85.000 đ/sp (không ảnh hưởng thị trường thường, không phát sinh thêm định phí). Quyết định đúng là:',
     'options': {'A': 'Từ chối vì giá 85.000 < giá thành toàn bộ 100.000', 'B': 'Chấp nhận vì làm tăng lợi nhuận thêm 15 triệu đồng', 'C': 'Từ chối vì thấp hơn giá bán thường', 'D': 'Chấp nhận nhưng bị lỗ 15 triệu đồng'},
     'answer': 'B', 'explanation': 'Định phí phân bổ không đổi là không thích hợp. Lợi nhuận tăng thêm = 1.000 × (85.000 - 70.000) = +15 triệu đồng.'},
    {'chapter': 'Chương 6', 'difficulty': 'medium', 'topic': 'Loại bỏ bộ phận',
     'question': 'Ngành hàng X có số dư đảm phí 120 triệu, định phí trực tiếp có thể tránh được 90 triệu và định phí chung phân bổ (không tránh được) 50 triệu (lỗ kế toán 20 triệu). Nếu đóng cửa ngành hàng X, lợi nhuận toàn công ty sẽ:',
     'options': {'A': 'Tăng thêm 20 triệu', 'B': 'Giảm đi 30 triệu', 'C': 'Tăng thêm 50 triệu', 'D': 'Không thay đổi'},
     'answer': 'B', 'explanation': 'Đóng cửa làm mất CM 120 triệu nhưng chỉ tiết kiệm được 90 triệu định phí tránh được => Lợi nhuận công ty giảm 30 triệu.'},
    {'chapter': 'Chương 6', 'difficulty': 'hard', 'topic': 'Nguồn lực giới hạn',
     'question': 'Sản phẩm A có cm = 60.000 đ (cần 3 giờ máy); Sản phẩm B có cm = 50.000 đ (cần 2 giờ máy). Khi số giờ máy bị giới hạn, nên ưu tiên sản xuất sản phẩm nào?',
     'options': {'A': 'Ưu tiên A vì cm đơn vị cao hơn (60.000 > 50.000)', 'B': 'Ưu tiên B vì số dư đảm phí trên 1 giờ máy cao hơn (25.000 > 20.000 đ/giờ)', 'C': 'Sản xuất tỷ lệ 50/50', 'D': 'Ngừng sản xuất cả hai'},
     'answer': 'B', 'explanation': 'CM/giờ máy của A = 60/3 = 20.000 đ/giờ; của B = 50/2 = 25.000 đ/giờ => Ưu tiên B.'},
    {'chapter': 'Chương 6', 'difficulty': 'hard', 'topic': 'Bán ngay hay chế biến tiếp',
     'question': 'Bán thành phẩm tại điểm tách có giá bán 100 triệu (chi phí chung phân bổ trước điểm tách 70 triệu). Nếu chế biến tiếp tốn thêm 25 triệu sẽ bán được 135 triệu. Quyết định tối ưu là:',
     'options': {'A': 'Bán ngay vì 135 - 70 - 25 = 40 < 100', 'B': 'Chế biến tiếp vì lợi nhuận tăng thêm 10 triệu đồng (135 - 100 - 25)', 'C': 'Không thể quyết định vì thiếu chi phí quản lý', 'D': 'Bán ngay để tránh chi phí 70 triệu'},
     'answer': 'B', 'explanation': '70 triệu là chi phí chìm. Doanh thu tăng thêm = 35 triệu > Chi phí chế biến tăng thêm 25 triệu => Lãi thêm 10 triệu.'}
]

ESSAYS = [
    {'id': 1, 'chapter': 'Chương 1', 'title': 'Câu 1 (2 điểm – Lý thuyết)', 'difficulty': 'easy', 'points': 2.0,
     'prompt': 'Phân biệt Kế toán tài chính và Kế toán quản trị trên 5 tiêu chí: đối tượng sử dụng, tính pháp lý, định hướng thời gian, phạm vi báo cáo và yêu cầu chất lượng thông tin.',
     'guide': 'Trình bày bảng so sánh đầy đủ 5 tiêu chí (KTTC: bên ngoài, bắt buộc VAS/IFRS, quá khứ, toàn DN, chính xác cao; KTQT: nội bộ, linh hoạt, tương lai, chi tiết bộ phận/SP, kịp thời & thích hợp).'},
    {'id': 2, 'chapter': 'Chương 2', 'title': 'Câu 2 (3 điểm – Tách chi phí hỗn hợp)', 'difficulty': 'medium', 'points': 3.0,
     'prompt': 'Chi phí điện năng của phân xưởng trong 4 tháng: Tháng 1 (1.200 giờ máy – 26 triệu), Tháng 2 (1.800 giờ – 35 triệu), Tháng 3 (1.500 giờ – 31 triệu), Tháng 4 (2.200 giờ – 41 triệu).\n1. Dùng phương pháp cực đại – cực tiểu (High-Low) lập phương trình chi phí điện năng.\n2. Dự báo chi phí điện năng nếu Tháng 5 chạy 2.000 giờ máy.',
     'guide': '1. Cực đại: (2.200 giờ; 41 tr), Cực tiểu: (1.200 giờ; 26 tr). Biến phí đơn vị b = (41 - 26)/(2.200 - 1.200) = 0,015 triệu = 15.000 đ/giờ. Định phí a = 41 - 0,015×2.200 = 8 triệu. Phương trình: Y = 8.000.000 + 15.000X.\n2. Với X = 2.000 giờ => Y = 8 + 0,015×2.000 = 38 triệu đồng.'},
    {'id': 3, 'chapter': 'Chương 3', 'title': 'Câu 3 (3 điểm – Phân tích CVP toàn diện)', 'difficulty': 'medium', 'points': 3.0,
     'prompt': 'Công ty Hoa Hồng bán 1 loại sản phẩm với giá 250.000 đ/sp, biến phí 150.000 đ/sp, định phí cả kỳ 800 triệu đồng. Sản lượng dự kiến tiêu thụ là 12.000 sản phẩm.\n1. Tính sản lượng và doanh thu hòa vốn.\n2. Tính lợi nhuận dự kiến, số dư an toàn và độ lớn đòn bẩy kinh doanh (DOL).\n3. Nếu giảm giá bán 10% và tăng chi phí quảng cáo thêm 100 triệu đồng khiến sản lượng tăng thêm 30%, công ty có nên thực hiện không?',
     'guide': '1. cm = 100.000 đ/sp, CMR = 40%. Q_hv = 800 tr / 0,1 tr = 8.000 sp; DT_hv = 2.000 triệu.\n2. LN = 12.000×0,1 - 800 = 400 triệu; DT_at = 3.000 - 2.000 = 1.000 triệu; DOL = 1.200 / 400 = 3.\n3. Phương án mới: p_mới = 225.000 => cm_mới = 75.000 đ; Q_mới = 15.600 sp; FC_mới = 900 triệu => LN_mới = 15.600×0,075 - 900 = 1.170 - 900 = 270 triệu < 400 triệu => KHÔNG nên thực hiện.'},
    {'id': 4, 'chapter': 'Chương 4', 'title': 'Câu 4 (3 điểm – Dự toán sản xuất & mua NVL)', 'difficulty': 'medium', 'points': 3.0,
     'prompt': 'Sản lượng bán dự kiến Quý 1 là 4.000 sp, Quý 2 là 5.000 sp. Tồn kho thành phẩm cuối mỗi quý bằng 10% sản lượng bán quý sau (tồn đầu Quý 1 là 300 sp). Mỗi sản phẩm cần 3 kg NVL.\nTính sản lượng cần sản xuất và lượng NVL cần cho sản xuất trong Quý 1.',
     'guide': 'Tồn cuối Quý 1 = 10% × 5.000 = 500 sp.\nSL cần SX Quý 1 = 4.000 + 500 - 300 = 4.200 sp.\nNhu cầu NVL cho SX Quý 1 = 4.200 × 3 = 12.600 kg.'},
    {'id': 5, 'chapter': 'Chương 5', 'title': 'Câu 5 (3 điểm – Phân tích biến động NVLTT & NCTT)', 'difficulty': 'hard', 'points': 3.0,
     'prompt': 'Định mức cho 1 sản phẩm: NVLTT 4 kg × 30.000 đ/kg; NCTT 2 giờ × 50.000 đ/giờ. Tháng 10 sản xuất thực tế 1.000 sản phẩm, đã mua và sử dụng 4.200 kg NVL với giá 29.000 đ/kg; dùng 1.900 giờ công với đơn giá 52.000 đ/giờ.\nTính và nhận xét 4 biến động: Giá NVL, Lượng NVL, Đơn giá NCTT và Hiệu suất NCTT.',
     'guide': '- Biến động giá NVL = (29.000 - 30.000) × 4.200 = -4.200.000 đ (F).\n- Biến động lượng NVL = (4.200 - 4.000) × 30.000 = +6.000.000 đ (U).\n- Biến động đơn giá NCTT = (52.000 - 50.000) × 1.900 = +3.800.000 đ (U).\n- Biến động hiệu suất NCTT = (1.900 - 2.000) × 50.000 = -5.000.000 đ (F).'},
    {'id': 6, 'chapter': 'Chương 6', 'title': 'Câu 6 (3 điểm – Quyết định Tự sản xuất hay Mua ngoài)', 'difficulty': 'hard', 'points': 3.0,
     'prompt': 'Để sản xuất 10.000 linh kiện/năm, chi phí đơn vị gồm: NVLTT 40.000 đ, NCTT 25.000 đ, SXC khả biến 15.000 đ, SXC cố định phân bổ 30.000 đ (trong đó 1/3 là lương quản đốc riêng có thể tránh được nếu mua ngoài, 2/3 là khấu hao chung không tránh được). Nhà cung cấp chào giá 95.000 đ/linh kiện. Nếu mua ngoài, mặt bằng trống có thể cho thuê thu 80 triệu/năm. Công ty nên tự sản xuất hay mua ngoài?',
     'guide': 'Chi phí tự SX thích hợp (tránh được) cho 10.000 linh kiện:\n- Biến phí: 10.000 × (40+25+15) = 800 triệu.\n- Định phí tránh được: 10.000 × 10 = 100 triệu.\n- Chi phí cơ hội (tiền thuê mất đi): 80 triệu.\n=> Tổng chi phí thích hợp nếu tự SX = 980 triệu.\nTổng chi phí mua ngoài = 10.000 × 95.000 = 950 triệu < 980 triệu.\n=> Nên MUA NGOÀI để tiết kiệm 30 triệu đồng/năm.'}
]

MOCK_EXAM = {
    'durationMinutes': 90,
    'mcqs': [
        {**BUILTIN_QUIZZES[i], 'id': idx + 1, 'points': round(4.0 / 12, 4)}
        for idx, i in enumerate([0, 1, 5, 6, 7, 10, 11, 13, 15, 20, 21, 26])
    ],
    'essays': [
        {'id': 1, 'title': 'Bài 1 (2,0 điểm – Phân tích CVP)', 'points': 2.0, 'prompt': ESSAYS[2]['prompt'], 'guide': ESSAYS[2]['guide']},
        {'id': 2, 'title': 'Bài 2 (2,0 điểm – Biến động chi phí tiêu chuẩn)', 'points': 2.0, 'prompt': ESSAYS[4]['prompt'], 'guide': ESSAYS[4]['guide']},
        {'id': 3, 'title': 'Bài 3 (2,0 điểm – Ra quyết định ngắn hạn)', 'points': 2.0, 'prompt': ESSAYS[5]['prompt'], 'guide': ESSAYS[5]['guide']}
    ]
}


def generate_sample_slides():
    """Creates 6 cute pink-themed interactive HTML lecture slides if slides/ has no HTML/PDF yet."""
    existing = [f for f in os.listdir(SLIDES_DIR) if f.lower().endswith(('.pdf', '.html', '.htm'))]
    if existing:
        return

    decks = [
        ('Chuong_01_Tong_Quan_Ke_Toan_Quan_Tri.html', 'Chương 1: Tổng quan về Kế toán quản trị', [
            ('Khái niệm Kế toán quản trị', ['Thu thập, xử lý, phân tích và cung cấp thông tin kinh tế - tài chính cho nhà quản trị nội bộ.', 'Phục vụ 4 chức năng: Lập kế hoạch, Tổ chức thực hiện, Kiểm soát và Ra quyết định.', 'Không bị ràng buộc cứng nhắc bởi chuẩn mực kế toán tài chính (VAS/IFRS).']),
            ('So sánh KTTC và KTQT', ['KTTC: hướng ra bên ngoài, báo cáo quá khứ, tuân thủ pháp lý, tổng hợp toàn doanh nghiệp.', 'KTQT: phục vụ nội bộ, hướng tới tương lai (dự toán), linh hoạt, chi tiết theo từng bộ phận/sản phẩm.', 'KTQT ưu tiên tính kịp thời và tính thích hợp cho quyết định kinh doanh.']),
            ('Vai trò trong doanh nghiệp hiện đại', ['Hỗ trợ xây dựng chiến lược giá, kiểm soát chi phí và đánh giá trách nhiệm các trung tâm.', 'Kết nối giữa dữ liệu tài chính và các chỉ tiêu phi tài chính (chất lượng, thời gian giao hàng).'])
        ]),
        ('Chuong_02_Phan_Loai_Chi_Phi.html', 'Chương 2: Phân loại chi phí & Ứng xử chi phí', [
            ('Chi phí sản xuất vs Ngoài sản xuất', ['Chi phí sản xuất (giá thành): NVL trực tiếp + Nhân công trực tiếp + Sản xuất chung.', 'Chi phí ban đầu (Prime Cost) = NVLTT + NCTT; Chi phí chuyển đổi = NCTT + SXC.', 'Chi phí thời kỳ: Chi phí bán hàng + Chi phí quản lý doanh nghiệp.']),
            ('Biến phí, Định phí & Chi phí hỗn hợp', ['Biến phí: tổng thay đổi tỷ lệ thuận sản lượng; biến phí đơn vị (v) không đổi.', 'Định phí: tổng không đổi trong phạm vi phù hợp; định phí đơn vị giảm khi sản lượng tăng.', 'Chi phí hỗn hợp Y = a + bX: tách bằng phương pháp Cực đại - Cực tiểu (High-Low).']),
            ('Chi phí phục vụ ra quyết định', ['Chi phí chênh lệch: phần chi phí khác biệt giữa hai phương án.', 'Chi phí cơ hội: lợi ích tiềm năng bị bỏ qua khi chọn phương án này thay phương án khác.', 'Chi phí chìm: chi phí đã phát sinh trong quá khứ, KHÔNG thích hợp khi ra quyết định.'])
        ]),
        ('Chuong_03_Phan_Tich_CVP.html', 'Chương 3: Phân tích Chi phí - Khối lượng - Lợi nhuận (CVP)', [
            ('Số dư đảm phí (Contribution Margin)', ['cm = p - v (Số dư đảm phí đơn vị).', 'CM = Q(p - v) = Doanh thu - Tổng biến phí.', 'CMR = (p - v) / p = CM / Doanh thu (Tỷ lệ số dư đảm phí).']),
            ('Điểm hòa vốn & Lợi nhuận mục tiêu', ['Sản lượng hòa vốn: Q_hv = FC / (p - v).', 'Doanh thu hòa vốn: DT_hv = FC / CMR.', 'Sản lượng mục tiêu: Q_mt = (FC + LN_mt) / (p - v).']),
            ('Số dư an toàn & Đòn bẩy kinh doanh', ['Số dư an toàn = Doanh thu dự kiến - Doanh thu hòa vốn.', 'Độ lớn đòn bẩy kinh doanh: DOL = CM / LN.', 'Khi doanh thu tăng x%, lợi nhuận tăng DOL × x% (định phí cao => DOL lớn => rủi ro và biên độ lợi nhuận đều lớn).'])
        ]),
        ('Chuong_04_Du_Toan_Ngan_Sach.html', 'Chương 4: Dự toán ngân sách (Master Budget)', [
            ('Trình tự lập dự toán tổng thể', ['1. Dự toán tiêu thụ (điểm xuất phát quan trọng nhất).', '2. Dự toán sản xuất: SL SX = SL bán + Tồn cuối kỳ - Tồn đầu kỳ.', '3. Dự toán NVLTT, NCTT, SXC, Chi phí bán hàng & QLDN.']),
            ('Dự toán tiền mặt (Cash Budget)', ['Gồm 4 phần: Thu tiền, Chi tiền, Thừa/Thiếu tiền và Hoạt động tài trợ (vay/trả nợ).', 'Lưu ý quan trọng: Khấu hao TSCĐ là chi phí không bằng tiền nên KHÔNG đưa vào dòng chi tiền.']),
            ('Dự toán tĩnh vs Dự toán linh hoạt', ['Dự toán tĩnh lập cho 1 mức hoạt động ban đầu duy nhất.', 'Dự toán linh hoạt điều chỉnh định mức chi phí theo sản lượng thực tế để đánh giá kiểm soát chi phí chính xác.'])
        ]),
        ('Chuong_05_Chi_Phi_Tieu_Chuan.html', 'Chương 5: Chi phí tiêu chuẩn & Phân tích biến động', [
            ('Nguyên tắc đánh giá biến động', ['Biến động thuận lợi (F): Chi phí thực tế < Chi phí tiêu chuẩn.', 'Biến động bất lợi (U): Chi phí thực tế > Chi phí tiêu chuẩn.']),
            ('Biến động NVL trực tiếp', ['Biến động giá NVL = (P1 - P0) × Q_mua (trách nhiệm bộ phận mua hàng).', 'Biến động lượng NVL = (Q1 - Q0) × P0 (trách nhiệm phân xưởng sản xuất).']),
            ('Biến động Nhân công trực tiếp', ['Biến động đơn giá NCTT = (R1 - R0) × H1.', 'Biến động hiệu suất NCTT = (H1 - H0) × R0.'])
        ]),
        ('Chuong_06_Ra_Quyet_Dinh_Ngan_Han.html', 'Chương 6: Thông tin thích hợp cho ra quyết định ngắn hạn', [
            ('Tiêu chuẩn thông tin thích hợp', ['Phải thỏa mãn đồng thời 2 điều kiện: (1) Xảy ra trong tương lai, (2) Có sự khác biệt giữa các phương án.', 'Loại bỏ chi phí chìm và định phí chung không đổi khỏi phép tính so sánh.']),
            ('Các quyết định ngắn hạn điển hình', ['Đơn hàng đặc biệt: Chấp nhận nếu Giá bán > Biến phí tăng thêm + Định phí tăng thêm (khi còn công suất dư).', 'Tự làm hay Mua ngoài: So sánh chi phí tránh được + chi phí cơ hội với giá mua ngoài.', 'Loại bỏ bộ phận: Chỉ bỏ nếu Định phí tránh được > Số dư đảm phí mất đi.']),
            ('Bán ngay hay chế biến tiếp & Nguồn lực giới hạn', ['Chế biến tiếp nếu Doanh thu tăng thêm > Chi phí chế biến tăng thêm.', 'Khi có nguồn lực giới hạn (giờ máy, giờ công): ưu tiên sản phẩm có CM trên 1 đơn vị nguồn lực giới hạn cao nhất.'])
        ])
    ]

    for fname, title, pages in decks:
        slides_json = json.dumps(pages, ensure_ascii=False)
        html = f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width,initial-scale=1" />
<title>{title}</title>
<style>
  * {{ box-sizing: border-box; }}
  body {{ margin:0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background:#fff1f5; color:#4a1530; display:flex; flex-direction:column; height:100vh; }}
  .bar {{ display:flex; justify-content:space-between; align-items:center; padding:12px 20px; background:#ec4899; color:#fff; }}
  .bar h1 {{ margin:0; font-size:16px; }}
  .stage {{ flex:1; display:flex; align-items:center; justify-content:center; padding:24px; }}
  .slide {{ width:100%; max-width:820px; min-height:380px; background:#fff; border:2px solid #fbcfe8; border-radius:20px; padding:34px 38px; box-shadow:0 12px 30px rgba(219,39,119,0.12); display:flex; flex-direction:column; justify-content:center; }}
  .slide-num {{ font-size:12px; font-weight:700; color:#db2777; text-transform:uppercase; letter-spacing:1px; margin-bottom:8px; }}
  .slide h2 {{ margin:0 0 18px; font-size:26px; color:#9d174d; }}
  .slide ul {{ margin:0; padding-left:22px; font-size:17px; line-height:1.75; }}
  .slide li {{ margin-bottom:10px; }}
  .controls {{ display:flex; justify-content:center; align-items:center; gap:14px; padding:14px; background:#fdf2f8; border-top:1.5px solid #fbcfe8; }}
  button {{ border:none; border-radius:999px; padding:9px 20px; font-weight:700; cursor:pointer; background:#ec4899; color:#fff; }}
  button:disabled {{ opacity:0.4; cursor:not-allowed; }}
  .pager {{ font-weight:700; color:#9d174d; min-width:72px; text-align:center; }}
</style>
</head>
<body>
  <div class="bar"><h1>{title}</h1><span id="topCounter">1 / {len(pages)}</span></div>
  <div class="stage">
    <div class="slide">
      <div class="slide-num" id="slideNum"></div>
      <h2 id="slideHeading"></h2>
      <ul id="slideBullets"></ul>
    </div>
  </div>
  <div class="controls">
    <button id="prevBtn">← Trang trước</button>
    <span class="pager" id="pager"></span>
    <button id="nextBtn">Trang sau →</button>
  </div>
<script>
  const pages = {slides_json};
  let cur = 0;
  function render() {{
    const [heading, bullets] = pages[cur];
    document.getElementById('slideNum').textContent = 'Slide ' + (cur + 1) + ' / ' + pages.length;
    document.getElementById('slideHeading').textContent = heading;
    document.getElementById('slideBullets').innerHTML = bullets.map(b => '<li>' + b + '</li>').join('');
    document.getElementById('pager').textContent = (cur + 1) + ' / ' + pages.length;
    document.getElementById('topCounter').textContent = (cur + 1) + ' / ' + pages.length;
    document.getElementById('prevBtn').disabled = cur === 0;
    document.getElementById('nextBtn').disabled = cur === pages.length - 1;
  }}
  document.getElementById('prevBtn').onclick = () => {{ if (cur > 0) {{ cur--; render(); }} }};
  document.getElementById('nextBtn').onclick = () => {{ if (cur < pages.length - 1) {{ cur++; render(); }} }};
  document.addEventListener('keydown', e => {{
    if (e.key === 'ArrowRight' && cur < pages.length - 1) {{ cur++; render(); }}
    if (e.key === 'ArrowLeft' && cur > 0) {{ cur--; render(); }}
  }});
  render();
</script>
</body>
</html>"""
        with open(os.path.join(SLIDES_DIR, fname), 'w', encoding='utf-8') as f:
            f.write(html)


def _slugify_ascii(name):
    import unicodedata
    s = unicodedata.normalize('NFKD', name).encode('ascii', 'ignore').decode('ascii')
    s = re.sub(r'[^a-zA-Z0-9]+', '_', s).strip('_').lower()
    return s or 'slide'


def scan_slides():
    import shutil
    import subprocess
    items = []
    web_slides_dir = os.path.join(WEB_DIR, 'slides')
    if os.path.islink(web_slides_dir):
        os.unlink(web_slides_dir)
    os.makedirs(web_slides_dir, exist_ok=True)
    thumbs_dir = os.path.join(WEB_DIR, 'slide_thumbs')
    os.makedirs(thumbs_dir, exist_ok=True)

    # Clean stale copied slides in web/slides so deploy folder stays tidy
    allowed = ('.pdf', '.html', '.htm', '.png', '.jpg', '.jpeg', '.webp')
    valid_web_files = set()

    for fname in sorted(os.listdir(SLIDES_DIR)):
        if not fname.lower().endswith(allowed):
            continue
        full = os.path.join(SLIDES_DIR, fname)
        if not os.path.isfile(full):
            continue
        size = os.path.getsize(full)
        size_label = f'{size/1024/1024:.1f} MB' if size >= 1024 * 1024 else f'{max(1, size//1024)} KB'
        ext = os.path.splitext(fname)[1].lstrip('.').lower()
        base_name = os.path.splitext(fname)[0]
        nice_title = re.sub(r'^\d+[_\s-]+', '', base_name).replace('_', ' ').strip() or base_name

        # Copy to web/slides/ using ASCII-safe filename for 100% Vercel/Netlify/GitHub Pages compatibility
        safe_stem = _slugify_ascii(base_name)
        safe_fname = f'{safe_stem}.{ext}'
        dst = os.path.join(web_slides_dir, safe_fname)
        valid_web_files.add(safe_fname)
        if not os.path.exists(dst) or os.path.getmtime(full) > os.path.getmtime(dst) or os.path.getsize(full) != os.path.getsize(dst):
            shutil.copy2(full, dst)

        preview_headings = []
        preview_bullets = []
        page_count = None
        thumb_url = None

        if ext in ('html', 'htm'):
            html_txt = open(full, encoding='utf-8', errors='ignore').read()
            mt = re.search(r'<title>(.*?)</title>', html_txt, re.I | re.S)
            if mt:
                nice_title = mt.group(1).strip()
            mp = re.search(r'const\s+pages\s*=\s*(\[[\s\S]*?\]);', html_txt)
            if mp:
                try:
                    pages = json.loads(mp.group(1))
                    page_count = len(pages)
                    preview_headings = [p[0] for p in pages[:3]]
                    if pages and len(pages[0]) > 1:
                        preview_bullets = pages[0][1][:2]
                except Exception:
                    pass
        elif ext == 'pdf':
            thumb_base = os.path.join(thumbs_dir, safe_stem)
            thumb_png = thumb_base + '.png'
            try:
                info = subprocess.check_output(['pdfinfo', full], text=True, stderr=subprocess.DEVNULL)
                for l in info.splitlines():
                    if l.startswith('Pages:'):
                        page_count = int(l.split(':', 1)[1].strip())
            except Exception:
                pass
            if not os.path.exists(thumb_png) or os.path.getmtime(full) > os.path.getmtime(thumb_png):
                try:
                    subprocess.run(
                        ['pdftoppm', '-png', '-f', '1', '-l', '1', '-singlefile', '-scale-to', '480', full, thumb_base],
                        check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
                    )
                except Exception:
                    pass
            if os.path.exists(thumb_png):
                thumb_url = 'slide_thumbs/' + quote(safe_stem + '.png')
        elif ext in ('png', 'jpg', 'jpeg', 'webp'):
            thumb_url = 'slides/' + quote(safe_fname)
            page_count = 1

        items.append({
            'file': fname,
            'safeFile': safe_fname,
            'title': nice_title,
            'ext': ext,
            'sizeLabel': size_label,
            'pageCount': page_count,
            'previewHeadings': preview_headings,
            'previewBullets': preview_bullets,
            'thumbUrl': thumb_url,
            'url': 'slides/' + quote(safe_fname)
        })

    for old_f in os.listdir(web_slides_dir):
        if old_f not in valid_web_files:
            try:
                os.remove(os.path.join(web_slides_dir, old_f))
            except OSError:
                pass

    return items


def parse_cauhoi_folder(folder):
    if not os.path.isdir(folder):
        return [], []
    questions = []
    sets_meta = []
    qid = 1
    for fname in sorted(os.listdir(folder)):
        if not fname.endswith('.txt'):
            continue
        text = open(os.path.join(folder, fname), encoding='utf-8').read()
        m_num = re.search(r'(?:Bai|Chuong)[_\s]*0*(\d+)', fname, re.I)
        ch_num = int(m_num.group(1)) if m_num else 0
        chapter_label = f'Chương {ch_num}' if ch_num else os.path.splitext(fname)[0]

        # Extract nice chapter title from top lines
        chapter_title = os.path.splitext(fname)[0].replace('_', ' ')
        for line in text.splitlines()[:8]:
            mt = re.search(r'(?:CHƯƠNG|BÀI)\s*\d+\s*[:–-]\s*(.+)', line.strip(), re.I)
            if mt:
                chapter_title = mt.group(1).strip()
                break

        # Split question part and answer part (supports === or --- separators)
        ans_split = re.search(
            r'(?:^|\n)[=-]{10,}\n(?:PHẦN\s*\d+\s*:\s*)?BẢNG ĐÁP ÁN[^\n]*\n[=-]{10,}',
            text,
            re.I
        )
        if not ans_split:
            ans_split = re.search(r'(?:^|\n)(?:PHẦN\s*\d+\s*:\s*)?BẢNG ĐÁP ÁN[^\n]*', text, re.I)
        q_text = text[:ans_split.start()] if ans_split else text
        a_text = text[ans_split.end():] if ans_split else ''

        ans_map = {}
        for m in re.finditer(r'^Câu\s+0*(\d+)\s*\[[^\]]*\]\s*:\s*Đáp án\s+([A-D])\s*[—–-]\s*(.+)$', a_text, re.M):
            ans_map[int(m.group(1))] = (m.group(2).strip(), m.group(3).strip())
        for m in re.finditer(r'^Câu\s+0*(\d+)\s*:\s*([A-D])\s*\|\s*Giải thích\s*:\s*(.+)$', a_text, re.M):
            ans_map[int(m.group(1))] = (m.group(2).strip(), m.group(3).strip())
        for m in re.finditer(r'^Câu\s+0*(\d+)\s*:\s*([A-D])\s*\n\s*->\s*Giải thích\s*:\s*(.+)$', a_text, re.M):
            ans_map[int(m.group(1))] = (m.group(2).strip(), m.group(3).strip())

        # Track section-level difficulty markers (e.g. PHẦN 1: MỨC ĐỘ DỄ / TRUNG BÌNH / KHÓ)
        section_diffs = []
        for sm in re.finditer(r'PHẦN[^\n]*MỨC ĐỘ\s*[:\s]*([^\n(]+)', q_text, re.I):
            sd_txt = sm.group(1).lower()
            sd = 'hard' if 'khó' in sd_txt else ('medium' if 'trung bình' in sd_txt else 'easy')
            section_diffs.append((sm.start(), sd))

        def get_section_diff(pos):
            cur = 'easy'
            for sp, sd in section_diffs:
                if sp <= pos:
                    cur = sd
                else:
                    break
            return cur

        file_count = 0
        q_starts = list(re.finditer(r'(?m)^Câu\s+0*(\d+)\s*(?:\[([^\]]+)\]\s*:|:\s*(?:\[([^\]]+)\]\s*)?)', q_text))
        for i_q, mq in enumerate(q_starts):
            num = int(mq.group(1))
            tag_before = (mq.group(2) or '').strip()
            tag_after = (mq.group(3) or '').strip()
            tag = tag_before or tag_after
            end_blk = q_starts[i_q + 1].start() if i_q + 1 < len(q_starts) else len(q_text)
            rest = q_text[mq.end():end_blk].strip()

            tl = tag.lower()
            if 'khó' in tl:
                diff = 'hard'
            elif 'trung bình' in tl:
                diff = 'medium'
            elif 'dễ' in tl:
                diff = 'easy'
            else:
                diff = get_section_diff(mq.start())

            topic = tag.split('-', 1)[1].strip() if '-' in tag else (tag if tag_after else '')
            opt_matches = list(re.finditer(r'^\s*([A-D])\.\s+(.*)$', rest, re.M))
            if len(opt_matches) < 4:
                continue
            stem = rest[:opt_matches[0].start()].strip()
            options = {}
            for idx_m, om in enumerate(opt_matches[:4]):
                end_pos = opt_matches[idx_m + 1].start() if idx_m + 1 < len(opt_matches) else len(rest)
                opt_val = rest[om.start(2):end_pos].strip()
                opt_val = re.sub(r'\n\s*[-=#]{10,}[\s\S]*$', '', opt_val).strip()
                options[om.group(1)] = opt_val
            ans, exp = ans_map.get(num, ('', ''))
            if len(options) == 4 and ans in 'ABCD':
                questions.append({
                    'id': f'ch_{qid}',
                    'source': 'cauhoi',
                    'chapter': chapter_label,
                    'topic': topic,
                    'difficulty': diff,
                    'question': stem,
                    'options': options,
                    'answer': ans,
                    'explanation': exp
                })
                qid += 1
                file_count += 1
        sets_meta.append({'file': fname, 'chapter': chapter_label, 'title': chapter_title, 'count': file_count})
    return questions, sets_meta


def main():
    generate_sample_slides()
    slides = scan_slides()
    cauhoi_qs, cauhoi_sets = parse_cauhoi_folder(CAUHOI_DIR)
    builtin_qs = [{**q, 'id': f'bi_{i+1}', 'source': 'builtin'} for i, q in enumerate(BUILTIN_QUIZZES)]

    data = {
        'slides': slides,
        'cauhoiSets': cauhoi_sets,
        'quizzes': cauhoi_qs + builtin_qs,
        'essays': ESSAYS,
        'mockExam': MOCK_EXAM,
        'outline': OUTLINE
    }

    with open(os.path.join(WEB_DIR, 'data.js'), 'w', encoding='utf-8') as f:
        f.write('window.KTQT_DATA = ' + json.dumps(data, ensure_ascii=False) + ';\n')

    print(f'[KTQT build_data] Slides: {len(slides)} file | Quizzes: {len(data["quizzes"])} câu | Essays: {len(ESSAYS)} câu')


if __name__ == '__main__':
    main()
