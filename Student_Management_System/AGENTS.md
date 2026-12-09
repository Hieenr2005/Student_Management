# Quy ước dự án Quản lý Sinh viên

Các agent áp dụng quy ước dưới đây khi thêm hoặc chỉnh sửa mã nguồn trong dự án ASP.NET MVC 5 (.NET Framework 4.7.2, C# 7.3, Entity Framework 6, SQL Server).

- Solution: `Student_Management_System.sln`.
- Project web: thư mục `Student_Management_System/`, namespace gốc `Student_Management_System`. Mọi đường dẫn trong tài liệu này tính từ thư mục project, nơi đặt `AGENTS.md`, `Plan.md`, `CONTRIBUTE.md` và `progress/`. Thư mục gốc solution (gốc repo) chỉ chứa `Student_Management_System.sln`, `README.md` và `.gitignore`.
- Project dùng định dạng `.csproj` kiểu cũ: mỗi file mới (`.cs`, `.cshtml`, `.sql`, `.md`) phải được khai báo trong `Student_Management_System.csproj` (`<Compile Include=...>` hoặc `<Content Include=...>`), nếu không Visual Studio sẽ không build hoặc không publish file đó.

## Thứ tự làm việc

Ba agent **A**, **B**, **C** làm song song theo các phase dưới đây. Phân chia use case, việc cụ thể của từng agent trong mỗi phase và cách ghi tiến trình nằm trong `Plan.md`; đọc file đó trước khi bắt đầu.

| Phase | Việc | Đầu ra |
| --- | --- | --- |
| P0 Nền | Cài thư viện, layout, CSDL, entity, `AppDbContext`, file rỗng và dữ liệu giả | Project build được, chạy được trên seed |
| P1 Workflow | Mỗi use case gồm tác nhân, luồng chính và luồng ngoại lệ | `docs/01-workflows/<Agent>.md` |
| P2 Đặc tả giao diện | Mỗi màn hình gồm URL, use case liên quan, thành phần, hành động và thông báo | `docs/02-ui-spec/<Agent>.md` |
| P3 Giao diện | View và ViewModel theo đặc tả. Controller tạm trả dữ liệu giả từ `Mock/MockData.cs`, đánh dấu bằng `// TODO-BACKEND` | Bấm qua được mọi màn hình |
| P4 API | Liệt kê method, URL, action, vai trò, input, output và lỗi | `docs/04-api/<Agent>.md` |
| P5 Backend | Viết Service, xác thực, rồi thay toàn bộ dữ liệu giả | Hết `// TODO-BACKEND` |
| P6 Ghép và test | Bỏ giá trị mặc định của `CurrentUser`, xóa `Mock/`, chạy thử mọi use case | Mọi UC chạy đúng, README |

Không cần chờ người dùng duyệt giữa các phase. Chỉ sang phase sau khi cả 3 file `progress/P<n>/A.md`, `B.md`, `C.md` của phase hiện tại có `Trạng thái: Done`.

Mỗi agent chỉ sửa file thuộc phần mình. File dùng chung chỉ người tạo ra nó được sửa; agent khác cần sửa thì ghi yêu cầu vào mục "Cần từ agent khác" trong file tiến trình.

Không thêm chức năng, bảng hay thư viện ngoài phạm vi khi chưa hỏi người dùng.

## Phạm vi

- **Admin**: đăng nhập, đăng xuất; xem, tìm kiếm, thêm, sửa, xóa sinh viên; xem lớp học phần; xem sinh viên của từng lớp.
- **SinhVien**: đăng nhập, đăng xuất; xem và sửa hồ sơ (chỉ `SoDT`, `Email`); xem lớp đang mở; đăng ký và hủy đăng ký lớp; xem các lớp đã đăng ký.

Giảng viên chỉ là dữ liệu, không đăng nhập. Dữ liệu `GiangVien` và `LopHocPhan` được nạp bằng script seed.

## Thư viện

Đã cài sẵn (xem `packages.config`): `Microsoft.AspNet.Mvc` 5.2.9, `bootstrap` 5.2.3, `jQuery` 3.7.0, `jQuery.Validation`, `Microsoft.jQuery.Unobtrusive.Validation`, `Microsoft.AspNet.Web.Optimization`.

Agent A cài thêm ở P0, không cần hỏi lại:

- `EntityFramework` 6.x.
- `Microsoft.Owin.Host.SystemWeb` và `Microsoft.Owin.Security.Cookies` cho đăng nhập OWIN Cookie.

Mọi thư viện khác phải hỏi người dùng trước.

## Cấu trúc thư mục

```text
(thư mục gốc solution = gốc repo)
├── .gitignore
├── README.md
├── Student_Management_System.sln
└── Student_Management_System/        (project web)
    ├── AGENTS.md
    ├── CLAUDE.md
    ├── CONTRIBUTE.md
    ├── Plan.md
    ├── progress/
    │   ├── STATUS.md
    │   └── P0/ … P6/                 A.md, B.md, C.md
    ├── Database/
    │   ├── 01_schema.sql
    │   └── 02_seed.sql
    ├── docs/
    │   ├── 01-workflows/             A.md, B.md, C.md
    │   ├── 02-ui-spec/               A.md, B.md, C.md
    │   └── 04-api/                   A.md, B.md, C.md
    ├── App_Start/
    ├── Startup.cs
    ├── Controllers/
    │   ├── AccountController.cs
    │   ├── AdminSinhVienController.cs
    │   ├── AdminLopHocPhanController.cs
    │   ├── AdminLopSinhVienController.cs
    │   ├── HoSoController.cs
    │   └── DangKyController.cs
    ├── Data/
    │   └── AppDbContext.cs
    ├── Models/
    │   ├── SinhVien.cs
    │   ├── GiangVien.cs
    │   ├── LopHocPhan.cs
    │   ├── DangKyHocPhan.cs
    │   └── TaiKhoan.cs
    ├── ViewModels/
    ├── Services/
    │   ├── AuthService.cs
    │   ├── PasswordHasher.cs
    │   ├── HoSoService.cs
    │   ├── SinhVienService.cs
    │   ├── LopHocPhanService.cs
    │   ├── DangKyService.cs
    │   ├── ServiceResult.cs
    │   └── CurrentUser.cs
    ├── Mock/
    │   └── MockData.cs               (xóa ở P6)
    ├── Views/
    │   ├── Shared/
    │   │   ├── _Layout.cshtml
    │   │   ├── _LayoutAdmin.cshtml
    │   │   ├── _LayoutSinhVien.cshtml
    │   │   └── _Alert.cshtml
    │   ├── Account/
    │   ├── AdminSinhVien/
    │   ├── AdminLopHocPhan/
    │   ├── AdminLopSinhVien/
    │   ├── HoSo/
    │   └── DangKy/
    └── Content/
        └── Site.css
```

Namespace theo thư mục: `Student_Management_System.Models`, `Student_Management_System.ViewModels`, `Student_Management_System.Services`, `Student_Management_System.Data`, `Student_Management_System.Mock`, `Student_Management_System.Controllers`.

Các file mẫu của template (`HomeController`, `Views/Home/*`) chỉ được sửa hoặc xóa khi người dùng đồng ý.

## Cơ sở dữ liệu

- `Database/01_schema.sql` là nguồn chuẩn, gồm 5 bảng: `GiangVien`, `SinhVien`, `LopHocPhan`, `DangKyHocPhan` và `TaiKhoan`. Bảng `DangKyHocPhan` dùng khóa chính ghép `(StudentId, ClassId)`.
- EF6 map vào CSDL có sẵn bằng Fluent API trong `AppDbContext`. Không dùng migrations, tắt initializer bằng `Database.SetInitializer<AppDbContext>(null);`.
- Chuỗi kết nối đặt trong `Web.config`, tên `AppDbContext`.
- Không tự ý đổi bảng hoặc cột.

## Controller, Service và ViewModel

- Controller chỉ nhận input, gọi Service rồi trả về View hoặc Redirect. Truy vấn EF đặt trong `Services/`.
- Service trả kết quả thao tác qua `ServiceResult` (`Success`, `Message`).
- View chỉ nhận ViewModel, không nhận Entity. Action cũng nhận ViewModel làm tham số, không nhận Entity.
- Mọi thao tác thay đổi dữ liệu dùng POST, có `[ValidateAntiForgeryToken]` và đi theo mẫu Post–Redirect–Get. Thông báo kết quả qua `TempData["Success"]` hoặc `TempData["Error"]`.
- Validation dùng DataAnnotations trên ViewModel và kiểm tra `ModelState.IsValid` ở server.

Ví dụ `Controllers/DangKyController.cs`.

```csharp
[Authorize(Roles = "SinhVien")]
public class DangKyController : Controller
{
    private readonly DangKyService _service = new DangKyService();

    public ActionResult Index()
    {
        return View(_service.GetLopDangMo(CurrentUser.StudentId()));
    }

    [HttpPost, ValidateAntiForgeryToken]
    public ActionResult Register(int classId)
    {
        var result = _service.Register(CurrentUser.StudentId(), classId);
        TempData[result.Success ? "Success" : "Error"] = result.Message;
        return RedirectToAction("Index");
    }
}
```

## Layout

- `_Layout.cshtml` chứa phần khung chung: `<head>`, Bootstrap, jQuery và `@RenderBody()`.
- `_LayoutAdmin.cshtml` và `_LayoutSinhVien.cshtml` kế thừa `_Layout`, thêm menu riêng của từng vai trò. Mỗi View khai báo layout tương ứng bằng `Layout = "~/Views/Shared/_LayoutAdmin.cshtml";`.
- `_Alert.cshtml` hiển thị `TempData`. Layout gọi partial này ngay trên `@RenderBody()`.

## Xác thực và quy tắc nghiệp vụ

- Đăng nhập bằng OWIN Cookie, cấu hình trong `Startup.cs`. Claims gồm `Name`, `Role` và `StudentId`.
- Mật khẩu băm PBKDF2 (`Rfc2898DeriveBytes`, SHA256, có salt) qua `PasswordHasher`. Không lưu mật khẩu dạng chữ; `// TODO-HASH` chỉ được phép tạm thời trong P5 và phải hết trước P6.
- `StudentId` của sinh viên luôn lấy qua `CurrentUser.StudentId()` (đọc claim `StudentId`), không lấy từ form hoặc query string. Giá trị mặc định khi chưa đăng nhập (trả về 1) chỉ dùng tới hết P5 và bị bỏ ở P6.
- Khi đăng ký lớp, kiểm tra sĩ số và INSERT trong cùng một transaction `Serializable`. Báo lỗi nếu lớp đã đầy hoặc sinh viên đã đăng ký lớp đó.
- Admin thêm sinh viên thì tạo `SinhVien` và `TaiKhoan` trong cùng một transaction.
- Văn bản hiển thị viết tiếng Việt có dấu. Tên class, biến và method viết tiếng Anh.
