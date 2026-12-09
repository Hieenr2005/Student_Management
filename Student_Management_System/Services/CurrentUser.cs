using System.Security.Claims;
using System.Web;

namespace Student_Management_System.Services
{
    // StudentId của sinh viên đang đăng nhập, luôn đọc từ claim (không lấy từ form hay query string).
    // Chỉ gọi trong action có [Authorize(Roles = "SinhVien")], nơi claim này luôn có.
    public static class CurrentUser
    {
        public static int StudentId()
        {
            var identity = (ClaimsIdentity)HttpContext.Current.User.Identity;
            return int.Parse(identity.FindFirst("StudentId").Value);
        }
    }
}
