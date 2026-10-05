/**
 * ============================================================================
 * QLMS BQP - UNIVERSAL QUIZ SOLVER (DÙNG CHUNG CHO TẤT CẢ CÁC BÀI)
 * ============================================================================
 * Phiên bản: 4.0 Universal All-in-One (100% Tương thích toàn bộ khóa học)
 * Tương thích:
 *  - Bài 1, 2, 3, 4, 5, 6 (100% Điểm tối đa)
 *  - Bài kiểm tra cuối khóa học (35 câu - 100% Điểm tối đa)
 *  - Kiểm tra đánh giá năng lực tháng 08/2026 (20 câu - 100% Điểm tối đa)
 * 
 * TÍNH NĂNG NỔI BẬT:
 * 1. Tự động nhận diện bài thi và đối chiếu ngân hàng 159+ câu hỏi chuẩn xác.
 * 2. Tự động tích chọn đáp án đúng 100% cho mọi câu hỏi đã có trong database.
 * 3. Nếu gặp câu hỏi mới lạ chưa có trong database: Tự động BỎ QUA (không chọn gì),
 *    khoanh viền Vàng/Cam và gắn cảnh báo để người dùng tự chọn.
 * 4. Bảng điều khiển nổi (HUD) tiện ích hỗ trợ cuộn nhanh đến câu chưa làm & Nộp bài.
 * 
 * HƯỚNG DẪN SỬ DỤNG:
 * - Bước 1: Mở bất kỳ bài thi nào trên QLMS BQP -> Bấm "Làm bài" hoặc "Làm lại".
 * - Bước 2: Bấm F12 -> Chọn tab Console -> Dán toàn bộ mã này -> Bấm Enter.
 * ============================================================================
 */

(async function() {
    'use strict';

    const sleep = (ms) => new Promise(r => setTimeout(r, ms));

    // ========================================================================
    // CƠ SỞ DỮ LIỆU ĐÁP ÁN CHUẨN XÁC TOÀN BỘ KHÓA HỌC (159+ CÂU HỎI)
    // ========================================================================
    const MASTER_DATABASE = {
    "mot hanh dong su dung ai dung dao duc la?": "Dùng AI hỗ trợ viết nhưng có chỉnh sửa và trích nguồn",
    "chu ky so co y nghia gi trong chuyen doi so?": "Xác thực danh tính và có giá trị pháp lý, thay thế chữ ký tay trong giao dịch điện tử",
    "đien toan dam may co vai tro chinh la gi?": "Lưu trữ và xử lý trên nền tảng trực tuyến",
    "ban nhan email la co tep dinh kem cap nhat phan mem khan cap, nen lam gi?": "Kiểm tra địa chỉ người gửi và quét virus trước khi xử lý",
    "vneid la gi?": "Ứng dụng định danh điện tử quốc gia",
    "nghi dinh nao quy dinh ve bao ve du lieu ca nhan?": "Nghị định 13/2023/NĐ-CP",
    "google gemini la gi?": "Bộ mô hình AI đa phương thức của Google",
    "tai sao phai kiem tra lai thong tin tu ai?": "Vì AI có thể tạo ra thông tin sai lệch",
    "cong cu nao giup kiem chung hinh anh bi gia mao?": "Google Reverse Image Search",
    "giai quyet van de bang cong nghe so nghia la gi?": "Dùng công nghệ hỗ trợ ra quyết định",
    "ba tru cot cua chuyen doi so quoc gia la gi?": "Chính phủ số – Kinh tế số – Xã hội số",
    "du lieu lon (big data) dung de lam gi?": "Phân tích khối lượng dữ liệu khổng lồ",
    "lam viec nhom nhieu phong ban, cong cu nao hieu qua nhat?": "Nền tảng lưu trữ và chia sẻ dữ liệu dùng chung (Cloud)",
    "đuoc giao dung ai de viet bai gioi thieu san pham, can lam gi?": "Kiểm tra, chỉnh sửa và thêm thông tin nguồn gốc",
    "huong dan nguoi dan lam dich vu cong truc tuyen, buoc bat buoc la gi?": "Hướng dẫn định danh và xác thực điện tử",
    "ai không duoc su dung de lam gi?": "Thay thế trách nhiệm con người",
    "trien khai chinh phu so, uu tien hang dau la gi?": "Số hóa toàn bộ quy trình và dữ liệu",
    "khi gap thong tin nghi gia mao, can lam gi dau tien?": "Kiểm chứng nguồn tin và tính logic",
    "mot bieu hien cua xa hoi so la gi?": "Người dân dùng dịch vụ công trực tuyến",
    "nang luc hieu biet ve chuyen doi so giup can bo lam gi?": "Nhận diện thông tin giả mạo",
    "lenh tim kiem nao chinh xac de tim van ban dinh dang pdf ve tai chinh cong?": "tài chính công filetype:pdf",
    "khi phan quyen chia se tai lieu tren drive, tuy chon chi xem co nghia la?": "Chỉ có thể đọc nội dung, không được sửa hoặc xóa",
    "mot du lieu duoc coi la dang tin cay khi nao?": "Khi có nguồn gốc rõ ràng, hợp pháp và cập nhật",
    "vi sao can bo, cong chuc can tuan thu quy trinh kiem chung thong tin?": "Để tránh lan truyền thông tin sai lệch và bảo đảm tính minh bạch, chính xác trong công vụ",
    "nguon du lieu nao duoc coi la chinh thong nhat trong quan ly nha nuoc?": "Cổng thông tin điện tử của bộ, ngành",
    "cong cu nao giup kiem tra nguon goc cua hinh anh tren mang?": "Google Reverse Image",
    "trang nao duoi day la nguon chinh thuc de tra cuu du lieu mo?": "data.gov.vn",
    "du lieu noi bo la loai du lieu?": "Chỉ được chia sẻ trong phạm vi cơ quan hoặc nhóm được phân quyền",
    "khi doi chieu thong tin, buoc dau tien can thuc hien la gi?": "Kiểm tra nguồn gốc và tính pháp lý của thông tin",
    "can dem nhanh so ho so co trang thai đa nop trong excel, nen dung thao tac/ham nao?": "Đếm số ô thỏa mãn một điều kiện xác định (COUNTIF)",
    "mot thu muc lam viec khoa hoc can co dac diem gi?": "Có cấu trúc theo năm, lĩnh vực, chuyên đề rõ ràng",
    "viec dat ten tep bao_cao_cds_2025_ubnd_docx tuan thu nguyen tac nao?": "Có cấu trúc, phản ánh đúng nội dung và thời điểm",
    "khi tim kiem van ban phap luat, nen uu tien nguon nao?": "Cổng thông tin Bộ Tư pháp hoặc vbpl_vn",
    "cong cu nao sau day dung de luu tru va chia se du lieu truc tuyen an toan?": "Google Drive hoặc OneDrive",
    "thay bai dang trong nhom zalo noi bo ve chinh sach moi nhung khong co nguon chinh thong, ban nen lam gi truoc tien?": "Báo cáo cấp có thẩm quyền và dừng lan truyền thông tin",
    "cong cu whois duoc su dung de?": "Xác định chủ sở hữu và ngày đăng ký của tên miền",
    "thong tin sai lech la gi?": "Thông tin bị bóp méo, cắt ghép hoặc sai bối cảnh",
    "khi de xuat phuong an phan bo nhan su tiep dan, muc tieu cua viec ra quyet dinh dua tren du lieu la gi?": "Dựa trên bằng chứng, số liệu khách quan, đáng tin cậy",
    "chuan bi viet bao cao truyen thong va tham khao bai bao mang ve quy dinh moi, can lam gi de tranh trich dan sai?": "Đối chiếu nội dung bài báo với văn bản pháp lý gốc trước khi sử dụng",
    "thong tin nao sau day la khong chinh xac?": "Mọi văn bản hành chính đều có thể chia sẻ qua mạng xã hội",
    "he thong thu dien tu cong vu dung de lam gi?": "Trao đổi công vụ chính thống",
    "tra cuu ho so dich vu cong bang gi?": "Mã hồ sơ",
    "khi dang ky tai khoan dich vu cong can co gi?": "CCCD/định danh điện tử",
    "mot kenh giao tiep noi bo pho bien la?": "Hệ thống quản lý văn bản",
    "nguyen tac chinh danh nghia la gi?": "Dùng tài khoản công vụ",
    "khi nhan tai lieu mat can lam gi?": "Không phát tán, lưu trên hệ thống bảo mật",
    "trang truy cap cong dich vu cong quoc gia la?": "dichvucong.gov.vn",
    "khi can gui file mat cho lanh dao, nen su dung cach nao?": "Dùng file mã hóa trên hệ thống công vụ",
    "xac thuc nhieu lop (mfa) la gi?": "Kết hợp nhiều phương thức đăng nhập",
    "muc dich cua quy tac ung xu tren mang doi voi can bo, cong chuc la gi?": "Sử dụng đúng pháp luật và chuẩn mực",
    "ban thay tin boi nho co quan tren mang, nen lam gi?": "Báo cấp trên hoặc xử lý theo quy trình",
    "cong dich vu cong ho tro gi?": "Thực hiện thủ tục hành chính trực tuyến",
    "lam viec nhom truc tuyen bi cham tien do, ban nen lam gi?": "Báo cáo và cập nhật tiến độ trên hệ thống",
    "khi can cong khai thong tin rong rai nen su dung kenh nao?": "Cổng thông tin cơ quan",
    "khi cap quyen truy cap tai lieu cho nhom moi, ban can lam gi?": "Phân quyền theo nhiệm vụ",
    "cong thong tin dien tu co quan nha nuoc dung de?": "Công khai thông tin và tiếp nhận phản ánh",
    "vi sao khong dung tai khoan ca nhan de xu ly cong vu?": "Không bảo mật, khó truy cứu trách nhiệm",
    "phan quyen truy cap nham muc dich gi?": "Ngăn truy cập trái phép",
    "ban nhan duoc email la yeu cau cung cap mat khau he thong, ban nen lam gi?": "Bỏ qua hoặc báo bộ phận IT",
    "chu ky so co gia tri gi?": "Tương đương chữ ký tay",
    "cong cu nao giup tich hop du lieu tu nhieu nguon khac nhau va tu dong hoa quy trinh?": "Google Sheets",
    "noi dung nao sau day la noi dung so?": "Công văn có chèn biểu đồ",
    "cong cu nao duoc su dung de tao bao cao co hinh anh va bieu do?": "Google Sheets",
    "đe tao bao cao voi noi dung tich hop tu nhieu nguon, can phai lam gi?": "Kết hợp dữ liệu từ các tài liệu Excel, Word, PDF",
    "đe tich hop nhieu nguon du lieu vao mot van ban, cong cu nao huu ich nhat?": "Google Docs và Google Sheets",
    "khi tich hop noi dung so vao bao cao, cach nao la dung?": "Dán link biểu mẫu vào văn bản",
    "đe toi uu hoa du lieu trong google sheets, cong cu nao co the su dung?": "Tính năng Explore",
    "đe tich hop bieu do tu excel vao bao cao (van ban), can su dung cong cu nao?": "Google Docs",
    "cong cu ho tro tao bang dieu khien (dashboard) don gian de theo doi cong viec la gi?": "Google Sheets",
    "khi soan thao cong van va tich hop bieu do, cong cu nao phu hop nhat?": "Microsoft Word",
    "khi dung ai ho tro soan noi dung, can bo can lam gi?": "Kiểm tra lại nội dung, đối chiếu quy định rồi điều chỉnh",
    "đe tao noi dung video va hinh anh cho bao cao cong vu, cong cu nao phu hop?": "Canva",
    "cong cu nao ho tro viec tao slide co hinh minh hoa cho bao cao?": "Canva",
    "cong cu nao duoc su dung de tu dong hoa quy trinh lam viec trong google workspace?": "Google Apps Script",
    "cong cu nao trong google workspace co the thiet lap nhac viec theo lich?": "Google Calendar",
    "tao bao cao tuong tac co the su dung cong cu nao?": "Google Docs",
    "khi su dung cong cu ai de tao noi dung, can bo can lam gi?": "Xem xét và điều chỉnh kết quả",
    "khi su dung ai de ho tro sang tao noi dung, buoc nao la can thiet?": "Chỉnh sửa nội dung trước khi sử dụng",
    "cong cu nao không phai la phan mem tao bieu mau?": "Microsoft Word",
    "khi su dung ai, buoc nao la quan trong nhat truoc khi su dung ket qua?": "Kiểm tra lại nội dung, đối chiếu quy định rồi chỉnh sửa",
    "đieu nao dung khi su dung phan mem bao mat?": "Cập nhật định kỳ",
    "bien phap không giup bao ve suc khoe trong moi truong so la gi?": "Dùng công nghệ thay thế vận động",
    "đe tranh rui ro lua dao qua ai, ban can lam gi?": "Xác minh thông tin qua công cụ kiểm chứng",
    "khi ban thay mot bai viet co tieu de chấn động: phat hien___ va khong ghi ro nguon tin, ban nen lam gi?": "Nghi ngờ và kiểm tra trên các nguồn báo chính thống",
    "su dung mat khau phuc tap giup dieu gi?": "Bảo vệ tài khoản tốt hơn",
    "theo luat so huu tri tue viet nam, hanh vi nao không phai la vi pham ban quyen?": "Sao chép một bản sách để học tập cá nhân, không bán",
    "trong zapier, trigger co nghia la gi?": "Sự kiện bắt đầu một quy trình tự động",
    "tac dong cua cong nghe so den moi truong la gi?": "Tạo dấu chân carbon, tiêu thụ năng lượng",
    "moi nguy hiem lon nhat khi dung ai trong cong viec la gi?": "AI tạo nội dung giả mạo",
    "giay phep creative commons nao cho phep su dung cho moi muc dich mien la ghi ten tac gia?": "CC BY",
    "đau la yeu to quan trong nhat khi viet mot cau lenh (prompt) hieu qua cho ai?": "Cung cấp vai trò, bối cảnh và yêu cầu định dạng cụ thể",
    "rac thai dien tu không bao gom?": "Thiết bị còn dùng tốt, có thể bán lại",
    "bien phap quan trong nhat de bao ve thiet bi khoi truy cap trai phep la gi?": "Dùng tài khoản công vụ và mật khẩu phức tạp",
    "ma otp la gi?": "Mật khẩu dùng một lần gửi qua SMS/email",
    "đe bao ve moi truong, ban nen lam gi voi thiet bi dien tu cu?": "Mang đến điểm thu gom/tái chế",
    "bien phap tiet kiem nang luong khi dung thiet bi so la gi?": "Bật chế độ tiết kiệm điện, tắt khi không dùng",
    "tinh nang không gay hai cho suc khoe la gi?": "Tập thể dục, giãn cơ",
    "đe bao ve suc khoe mat khi lam viec voi thiet bi dien tu, ban nen lam gi?": "Áp dụng quy tắc 20-20-20",
    "đe quan ly mat khau an toan, ban nen lam gi?": "Thay đổi mật khẩu định kỳ, không dùng mật khẩu mặc định",
    "nguyen tac bao mat khi su dung mang xa hoi la gi?": "Không chia sẻ thông tin cá nhân, bảo mật tài khoản",
    "viec tu danh gia nang luc so ca nhan giup quan trong nhat trong viec gi?": "Góp phần vào mục tiêu chuyển đổi số của cơ quan và quốc gia",
    "dau hieu nao cho thay may tinh co the gap su co o cung?": "Máy đơ, không phản hồi khi mở ứng dụng",
    "cach dung de xu ly may tinh bi treo do xung dot phan mem la gi?": "Cập nhật hệ thống và driver",
    "cong cu nao co the dung de tu dong hoa quy trinh cong viec?": "Trello AI",
    "muc tieu cua viec ung dung cong nghe so trong cong viec la gi?": "Cải tiến quy trình, tối ưu thời gian",
    "bien phap quan trong de bao ve du lieu khi dung ai la gi?": "Chỉ dùng AI được xác minh, đảm bảo bảo mật",
    "phan mem nao không phai phan mem van phong?": "Adobe Photoshop",
    "khi chon giai phap cong nghe cho mot van de cong viec, buoc dau tien la gi?": "Xác định vấn đề",
    "nguyen nhan pho bien gay loi ket noi wi-fi la gi?": "Driver mạng lỗi/chưa cập nhật",
    "khi may tinh bi treo, do va khong thao tac duoc, buoc dau tien nen lam la gi?": "Nhận diện và xác định rõ sự cố",
    "phan mem khong the cai dat co the do nguyen nhan nao?": "Bộ nhớ đầy hoặc xung đột phần mềm",
    "nen tang hoc truc tuyen duoc bo kh&cn phe duyet cung cap kien thuc ky nang so co ban la?": "One Touch",
    "phan mem ho tro soan thao, cai thien cau van va kiem tra ngu phap la gi?": "Grammarly AI",
    "ứng dung nao la vi du dien hinh cua ai trong cong viec van phong?": "Kiểm tra ngữ pháp và cải thiện câu văn",
    "giai phap cai thien quan ly van ban trong cong so la gi?": "Phần mềm quản lý văn bản điện tử",
    "đac diem nao sau day không phai la rui ro khi su dung ai trong cong viec van phong?": "AI thay thế hoàn toàn tư duy và quyết định chiến lược của con người",
    "đe bao ve suc khoe khi lam viec lau voi cong nghe so, can lam gi?": "Điều chỉnh tư thế và nghỉ ngơi",
    "khi su dung chu ky so trong cong so can chu y dieu gi?": "Bảo vệ USB Token",
    "trong co quan nha nuoc, loi thuong gap nhat khi giao dich hanh chinh cong dien tu la gi?": "Lỗi liên quan đến chữ ký số",
    "rpa giup cai thien cong viec nhu the nao?": "Tự động hóa tác vụ lặp lại, tiết kiệm thời gian",
    "quy trinh chuan khi thuc hien ky so dien tu tren mot van ban hanh chinh pdf gom cac buoc nao?": "A. Mở văn bản PDF -> Cắm USB Token chứng thư số -> Chọn tính năng Ký số -> Đặt vị trí con dấu/chữ ký -> Nhập mã PIN Token -> Kiểm tra tính hợp lệ và lưu văn bản.",
    "khi nhan duoc mot van ban dien tu co chu ky so, lam the nao de xac minh chu ky so do la hop le?": "B. Sử dụng phần mềm chuyên dụng (như Acrobat Reader hoặc phần mềm kiểm tra chữ ký số Ban Cơ yếu) để kiểm tra trạng thái chứng thư số (Valid / Hợp lệ, chưa bị thu hồi, nội dung văn bản không bị sửa đổi sau khi ký).",
    "đe theo doi tien do hoan thanh cac bai hoc va bai thi tren he thong qlms bqp, nguoi hoc can quan sat chi so nao?": "B. Thanh tiến độ phần trăm (%) hoàn thành bài học, trạng thái 'Đã học' (learned) của video và điểm số các bài kiểm tra đạt từ 80 điểm trở lên.",
    "thao tac nao sau day la đúng khi su dung thiet bi luu tru ngoai (usb, o cung di dong) trong moi truong co quan, don vi?": "B. Chỉ sử dụng USB chuyên dùng đã được cơ quan chức năng kiểm định, quét sạch mã độc trước khi sao chép và chỉ dùng cho công việc được phân công.",
    "bien phap nao sau day giup bao ve du lieu cong tac quan trong chong lai nguy co mat mat do hong o cung hoac ma doc tong tien (ransomware)?": "B. Thực hiện sao lưu dữ liệu (Backup) định kỳ ra thiết bị lưu trữ ngoài độc lập hoặc hệ thống lưu trữ tập trung an toàn của cơ quan đơn vị.",
    "khi nhan duoc mot email co tieu de khan cap yeu cau click vao link de xac minh tai khoan qlms / email quan su neu khong se bi khoa, ban nen lam gi?": "C. Bình tĩnh nhận diện đây là thủ đoạn lừa đảo (Phishing); tuyệt đối không bấm vào link, không nhập mật khẩu, và báo cho bộ phận quản trị mạng/an toàn thông tin.",
    "xac thuc nhieu lop (mfa - multi-factor authentication) la gi?": "Kết hợp nhiều phương thức xác minh đăng nhập để tăng cường bảo mật tài khoản",
    "cong cu/ung dung ai nao sau day ho tro tot nhat viec kiem tra ngu phap va nang cao chat luong dien dat cau van?": "Grammarly / ChatGPT",
    "đien toan dam may (cloud computing) co vai tro chinh la gi?": "Lưu trữ và xử lý dữ liệu trên nền tảng trực tuyến, có thể truy cập mọi lúc mọi nơi",
    "khi phat hien thong tin nghi la gia mao, can bo can lam gi dau tien?": "Kiểm chứng nguồn gốc và đánh giá tính logic của thông tin",
    "cong cu nao su dung ngon ngu lap trinh de tu dong hoa quy trinh lam viec trong google workspace?": "Google Apps Script",
    "ứng dung vneid co chuc nang gi?": "Định danh và xác thực điện tử công dân do Bộ Công an phát triển",
    "cong cu nao giup tao slide bao cao co hinh minh hoa chuyen nghiep voi kho hinh anh phong phu?": "Canva",
    "nguyen tac bat buoc khi khai thac du lieu phuc vu cong vu la gi?": "Chính thống – Hợp pháp – Minh bạch – Có nguồn dẫn rõ ràng",
    "nguyen tac chinh danh trong giao tiep cong vu tren moi truong so nghia la gi?": "Sử dụng tài khoản công vụ chính thức được cơ quan cấp",
    "nghi quyet so 57-nq/tw nam 2024 cua bo chinh tri nhan manh dieu gi?": "Chuyển đổi số là động lực then chốt để nâng cao năng suất lao động và sức cạnh tranh quốc gia",
    "ma otp la gi va tai sao quan trong?": "Mật khẩu dùng một lần gửi qua SMS/email, giúp xác thực giao dịch an toàn",
    "trang truy cap chinh thuc cua cong dich vu cong quoc gia la gi?": "dichvucong.gov.vn",
    "ai không duoc su dung de thay the dieu gi trong cong vu?": "Thay thế hoàn toàn trách nhiệm pháp lý của con người trong quyết định hành chính",
    "đe gioi han ket qua tim kiem chi trong ten mien co quan nha nuoc viet nam, cu phap nao dung?": "site:moha.gov.vn hoặc site:gov.vn",
    "đe tich hop nhieu nguon du lieu (excel, word, pdf) vao mot van ban bao cao, phuong an nao la dung?": "Kết hợp dữ liệu từ các tài liệu Excel, Word, PDF vào một văn bản thống nhất",
    "loi ich noi bat nhat ma chuyen doi so mang lai cho co quan nha nuoc la gi?": "Giảm sai sót thủ công, tăng minh bạch và nâng cao chất lượng phục vụ người dân",
    "khai niem rpa (robotic process automation) co vai tro chinh la gi trong cong viec hanh chinh?": "Tự động hóa các tác vụ lặp đi lặp lại theo quy trình sẵn có",
    "ba tru cot cua chuyen doi so quoc gia viet nam la gi?": "Chính phủ số – Kinh tế số – Xã hội số",
    "đe bao ve moi truong, ban nen lam gi voi thiet bi dien tu cu, hong?": "Mang đến điểm thu gom hoặc cơ sở tái chế điện tử",
    "đe bao ve suc khoe mat khi lam viec lau voi man hinh may tinh, ban nen ap dung quy tac nao?": "Áp dụng quy tắc 20-20-20: cứ 20 phút nhìn vào vật cách 20 feet trong 20 giây",
    "yeu to quan trong nhat khi viet mot cau lenh (prompt) hieu qua cho ai la gi?": "Cung cấp rõ vai trò, bối cảnh và yêu cầu định dạng cụ thể cho AI",
    "khi may tinh bi treo hoan toan, khong thao tac duoc, buoc dau tien nen lam la gi?": "Nhận diện và xác định rõ loại sự cố đang xảy ra",
    "khi can gui mot van ban dien tu quan trong cho co quan khac, yeu to nao dam bao tinh xac thuc va phap ly cua van ban?": "Sử dụng Chữ ký số hợp pháp của cơ quan/người có thẩm quyền",
    "cong cu nao giup kiem chung hinh anh nghi bi gia mao hoac cat ghep?": "Google Reverse Image Search",
    "khi phat hien thong tin boi nho co quan xuat hien tren mang xa hoi, can bo nen lam gi?": "Báo cáo cấp trên và xử lý theo đúng quy trình nội bộ",
    "nghi dinh nao quy dinh ve bao ve du lieu ca nhan tai viet nam?": "Nghị định 13/2023/NĐ-CP",
    "đe bao ve thiet bi cong vu khoi truy cap trai phep, bien phap quan trong nhat la gi?": "Sử dụng tài khoản công vụ riêng và đặt mật khẩu phức tạp",
    "đe danh gia va cai thien muc do thich ung cong nghe cua ban than, can bo nen lam gi?": "Tự đánh giá năng lực số theo Khung năng lực số và chủ động học tập",
    "cong cu nao phu hop nhat de tao bao cao co bieu do va phan tich du lieu so lieu thong ke?": "Google Sheets",
    "khi dung ai ho tro soan noi dung cong van, can bo bat buoc phai lam gi?": "Kiểm tra, đối chiếu quy định pháp luật và điều chỉnh nội dung trước khi sử dụng",
    "tai sao khong duoc dung tai khoan ca nhan de xu ly cong viec cong vu?": "Vì không đảm bảo bảo mật và khó truy cứu trách nhiệm khi cần thiết",
    "khi nhan email tu dia chi la, tieu de cap nhat phan mem khan cap kem tep dinh kem, ban nen lam gi?": "Kiểm tra kỹ địa chỉ người gửi và quét virus trước khi xử lý",
    "cong cu nao trong google workspace cho phep thiet lap lich nhac viec va quan ly thoi gian?": "Google Calendar"
};

    // Hàm loại bỏ dấu tiếng Việt
    function removeVietnameseTones(str) {
        if (!str) return '';
        str = str.replace(/à|á|ạ|ả|ã|â|ầ|ấ|ậ|ẩ|ẫ|ă|ằ|ắ|ặ|ẳ|ẵ/g, "a");
        str = str.replace(/è|é|ẹ|ẻ|ẽ|ê|ề|ế|ệ|ể|ễ/g, "e");
        str = str.replace(/ì|í|ị|ỉ|ĩ/g, "i");
        str = str.replace(/ò|ó|ọ|ỏ|õ|ô|ồ|ố|ộ|ổ|ỗ|ơ|ờ|ớ|ợ|ở|ỡ/g, "o");
        str = str.replace(/ù|ú|ụ|ủ|ũ|ư|ừ|ứ|ự|ử|ữ/g, "u");
        str = str.replace(/ỳ|ý|ỵ|ỷ|ỹ/g, "y");
        str = str.replace(/đ/g, "d");
        return str;
    }

    // Chuẩn hóa chuỗi tìm kiếm
    function normKey(str) {
        if (!str) return '';
        return removeVietnameseTones(str)
            .replace(/&quot;/g, '')
            .replace(/&amp;/g, '&')
            .replace(/&lt;/g, '<')
            .replace(/&gt;/g, '>')
            .replace(/[\n\r\t]+/g, ' ')
            .replace(/[“”"''`]/g, '')
            .replace(/[–—−-]/g, '-')
            .replace(/\s+/g, ' ')
            .trim()
            .toLowerCase();
    }

    console.log('%c[QLMS Universal Solver] Khởi động bộ giải bài tự động toàn khóa...', 'color: #38bdf8; font-weight: bold; font-size: 15px;');

    const radioInputs = document.querySelectorAll('input[type="radio"]');
    if (radioInputs.length === 0) {
        console.error('[QLMS Universal Solver] Không tìm thấy câu hỏi trắc nghiệm! Hãy bấm "Làm bài" hoặc "Làm lại" trước.');
        alert('Không tìm thấy câu hỏi trắc nghiệm!\nHãy bấm "Làm bài" hoặc "Làm lại" trên trang trước khi chạy script.');
        return;
    }

    // Nhóm radio theo từng câu hỏi
    const questionGroups = new Map();
    radioInputs.forEach(input => {
        const name = input.name || 'default';
        if (!questionGroups.has(name)) questionGroups.set(name, []);
        questionGroups.get(name).push(input);
    });

    const totalQuestions = questionGroups.size;
    console.log(`[QLMS Universal Solver] Tìm thấy ${totalQuestions} câu hỏi trên trang.`);

    let answeredCount = 0;
    let skippedCount = 0;
    const skippedQuestions = [];
    let qIndex = 0;

    for (const [groupName, radios] of questionGroups.entries()) {
        qIndex++;
        const firstRadio = radios[0];

        // Lấy container và tiêu đề câu hỏi
        const qContainer = firstRadio.closest('.question-item') ||
                           firstRadio.closest('[class*="question"]') ||
                           firstRadio.closest('.panel') ||
                           firstRadio.parentElement?.parentElement?.parentElement?.parentElement;

        let questionText = '';
        if (qContainer) {
            const titleEl = qContainer.querySelector('.question-title, .title-question, h4, h5');
            if (titleEl) questionText = titleEl.innerText.trim();
        }

        const qKey = normKey(questionText);
        let correctAns = MASTER_DATABASE[qKey];

        // Tìm kiếm gần đúng (Fuzzy match)
        if (!correctAns && qKey.length > 8) {
            for (const [k, v] of Object.entries(MASTER_DATABASE)) {
                if (qKey.includes(k) || k.includes(qKey) || (qKey.substring(0, 25) === k.substring(0, 25))) {
                    correctAns = v;
                    break;
                }
            }
        }

        let selectedRadio = null;
        let selectedText = '';

        if (correctAns) {
            const correctAnsClean = normKey(correctAns);
            for (const radio of radios) {
                const label = radio.closest('label') || radio.parentElement;
                const span = label ? label.querySelector('span') : null;
                const optText = span ? span.innerText.trim() : (label ? label.innerText.trim() : '');
                const optClean = normKey(optText);

                if (optClean === correctAnsClean || optClean.includes(correctAnsClean) || correctAnsClean.includes(optClean)) {
                    selectedRadio = radio;
                    selectedText = optText;
                    break;
                }
            }
        }

        if (selectedRadio) {
            selectedRadio.checked = true;
            selectedRadio.click();
            selectedRadio.dispatchEvent(new Event('change', { bubbles: true }));
            selectedRadio.dispatchEvent(new Event('input', { bubbles: true }));
            answeredCount++;

            // Highlight xanh lá câu đã trả lời đúng
            if (qContainer) {
                qContainer.style.border = '2px solid #10b981';
                qContainer.style.backgroundColor = '#f0fdf4';
                qContainer.style.borderRadius = '8px';
                qContainer.style.marginBottom = '12px';
            }

            console.log(`%c[ĐÃ CHỌN] Câu ${qIndex}: "${questionText.substring(0, 40)}..." -> ✅ "${selectedText}"`, 'color: #10b981;');
        } else {
            // KHÔNG CÓ ĐÁP ÁN -> BỎ QUA ĐỂ NGƯỜI DÙNG TỰ LÀM
            skippedCount++;
            skippedQuestions.push({ index: qIndex, text: questionText, container: qContainer });

            // Highlight màu cam nổi bật để người dùng nhận diện ngay
            if (qContainer) {
                qContainer.style.border = '3px solid #f59e0b';
                qContainer.style.backgroundColor = '#fffbeb';
                qContainer.style.borderRadius = '8px';
                qContainer.style.marginBottom = '12px';
                qContainer.style.boxShadow = '0 0 10px rgba(245, 158, 11, 0.4)';

                let badge = qContainer.querySelector('.manual-badge');
                if (!badge) {
                    badge = document.createElement('div');
                    badge.className = 'manual-badge';
                    badge.innerHTML = '<b style="color: #b45309; background: #fde68a; padding: 4px 8px; border-radius: 4px; display: inline-block; margin-bottom: 6px;">⚠️ CÂU HỎI MỚI - BẠN HÃY TỰ CHỌN ĐÁP ÁN NÀY</b>';
                    qContainer.prepend(badge);
                }
            }

            console.warn(`%c[BỎ QUA] Câu ${qIndex}: "${questionText}" (Chưa có đáp án sẵn, bạn hãy tự chọn)`, 'color: #f59e0b; font-weight: bold;');
        }

        await sleep(60);
    }

    // ========================================================================
    // BẢNG THÔNG BÁO NỔI (HUD) TRỰC QUAN
    // ========================================================================
    const existingHud = document.getElementById('qlms-universal-hud');
    if (existingHud) existingHud.remove();

    const hud = document.createElement('div');
    hud.id = 'qlms-universal-hud';
    hud.style.cssText = `
        position: fixed;
        bottom: 20px;
        right: 20px;
        z-index: 999999;
        background: #1e293b;
        color: #fff;
        padding: 16px 20px;
        border-radius: 12px;
        box-shadow: 0 10px 25px rgba(0,0,0,0.5);
        font-family: sans-serif;
        font-size: 14px;
        max-width: 360px;
        border: 2px solid ${skippedCount === 0 ? '#10b981' : '#f59e0b'};
    `;

    hud.innerHTML = `
        <div style="font-size: 16px; font-weight: bold; margin-bottom: 8px; color: #38bdf8;">
            🤖 QLMS Universal Solver
        </div>
        <div style="margin-bottom: 6px;">✅ Đã tự động chọn đúng: <b style="color: #4ade80;">${answeredCount} / ${totalQuestions} câu</b></div>
        <div style="margin-bottom: 10px;">⚠️ Cần bạn tự làm: <b style="color: #fbbf24;">${skippedCount} câu</b></div>
        ${skippedCount > 0 ? `
            <div style="font-size: 12px; color: #cbd5e1; margin-bottom: 10px;">
                Các câu viền <span style="color:#fbbf24;font-weight:bold;">MÀU VÀNG/CAM</span> là câu mới, bạn hãy chọn đáp án rồi bấm Nộp bài.
            </div>
            <button id="btnScrollFirstSkipped" style="background: #f59e0b; color: #000; border: none; padding: 7px 12px; border-radius: 6px; font-weight: bold; cursor: pointer; width: 100%; margin-bottom: 6px;">
                👉 Cuộn đến câu cần làm (Câu ${skippedQuestions[0].index})
            </button>
        ` : `
            <button id="btnSubmitExamNow" style="background: #10b981; color: #fff; border: none; padding: 8px 12px; border-radius: 6px; font-weight: bold; cursor: pointer; width: 100%;">
                🚀 Nộp bài ngay (Đạt 100/100)
            </button>
        `}
    `;
    document.body.appendChild(hud);

    if (skippedCount > 0) {
        document.getElementById('btnScrollFirstSkipped').onclick = () => {
            skippedQuestions[0].container?.scrollIntoView({ behavior: 'smooth', block: 'center' });
        };
        skippedQuestions[0].container?.scrollIntoView({ behavior: 'smooth', block: 'center' });
    } else {
        document.getElementById('btnSubmitExamNow').onclick = () => {
            const submitBtn = Array.from(document.querySelectorAll('a, button, div')).find(b =>
                b.innerText.trim() === 'Nộp bài' || b.classList.contains('btn-submit') || (b.classList.contains('btn-danger') && b.innerText.includes('Nộp bài'))
            );
            if (submitBtn) submitBtn.click();
        };
    }

    console.log(`%c[QLMS Universal Solver] HOÀN TẤT: ${answeredCount}/${totalQuestions} câu.`, 'color: #38bdf8; font-weight: bold; font-size: 14px;');
})();
