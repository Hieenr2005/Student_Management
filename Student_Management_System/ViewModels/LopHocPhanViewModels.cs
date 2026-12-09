using System;
using System.Collections.Generic;
using System.Linq;

namespace Student_Management_System.ViewModels
{
    // Một dòng lớp học phần, dùng cho Danh sách lớp (Admin) và Lớp đang mở (Sinh viên).
    public class LopHocPhanItem
    {
        public int ClassId { get; set; }
        public string TenMon { get; set; }
        public int SoTinChi { get; set; }
        public string ThoiGianHoc { get; set; }
        public string TenGV { get; set; }
        public int SiSoToiDa { get; set; }
        public int SoDaDangKy { get; set; }
        public bool DaDangKy { get; set; }

        public bool DaDay
        {
            get { return SoDaDangKy >= SiSoToiDa; }
        }
    }

    public class LopDaDangKyViewModel
    {
        public List<LopDaDangKyItem> Lops { get; set; }

        public int TongTinChi
        {
            get { return Lops.Sum(x => x.SoTinChi); }
        }
    }

    public class LopDaDangKyItem
    {
        public int ClassId { get; set; }
        public string TenMon { get; set; }
        public int SoTinChi { get; set; }
        public string ThoiGianHoc { get; set; }
        public string TenGV { get; set; }
        public DateTime? NgayDangKy { get; set; }
    }
}
