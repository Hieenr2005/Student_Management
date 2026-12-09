namespace Student_Management_System.Models
{
    public class TaiKhoan
    {
        public const string RoleAdmin = "Admin";
        public const string RoleSinhVien = "SinhVien";

        public string Username { get; set; }
        public string MatKhau { get; set; }
        public string VaiTro { get; set; }
        public int? StudentId { get; set; }
    }
}
