using System;

namespace Student_Management_System.Models
{
    public class DangKyHocPhan
    {
        public int StudentId { get; set; }
        public int ClassId { get; set; }
        public DateTime? NgayDangKy { get; set; }

        public SinhVien SinhVien { get; set; }
        public LopHocPhan LopHocPhan { get; set; }
    }
}
