using System.Security.Claims;
using System.Web;

namespace Student_Management_System.Services
{
    // StudentId của sinh viên đang đăng nhập, luôn đọc từ claim.
    public static class CurrentUser
    {
        public static int StudentId()
        {
            var identity = HttpContext.Current.User.Identity as ClaimsIdentity;
            var claim = identity == null ? null : identity.FindFirst("StudentId");
            if (claim == null)
            {
                return 2210001; // TODO-P6: bỏ giá trị mặc định khi đã có đăng nhập
            }
            return int.Parse(claim.Value);
        }
    }
}
