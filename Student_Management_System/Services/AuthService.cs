using System.Data.Entity;
using System.Linq;
using System.Security.Claims;
using Student_Management_System.Data;

namespace Student_Management_System.Services
{
    public class AuthService
    {
        // Trả về identity để đăng nhập, hoặc null nếu sai tên đăng nhập / mật khẩu.
        public ClaimsIdentity Login(string username, string password)
        {
            username = (username ?? "").Trim();
            using (var db = new AppDbContext())
            {
                var taiKhoan = db.TaiKhoans.AsNoTracking().FirstOrDefault(x => x.Username == username);
                if (taiKhoan == null || !PasswordHasher.Verify(password, taiKhoan.MatKhau))
                {
                    return null;
                }

                var identity = new ClaimsIdentity(Startup.AuthenticationType, ClaimTypes.Name, ClaimTypes.Role);
                identity.AddClaim(new Claim(ClaimTypes.Name, taiKhoan.Username));
                identity.AddClaim(new Claim(ClaimTypes.Role, taiKhoan.VaiTro));
                if (taiKhoan.StudentId.HasValue)
                {
                    identity.AddClaim(new Claim("StudentId", taiKhoan.StudentId.Value.ToString()));
                }
                return identity;
            }
        }
    }
}
