using System;
using System.Collections.Generic;

namespace Student_Management_System.ViewModels
{
    public class LopSinhVienViewModel
    {
        public int ClassId { get; set; }
        public string TenMon { get; set; }
        public string TenGV { get; set; }
        public int SiSoToiDa { get; set; }
        public int SoDaDangKy { get; set; }
        public List<SinhVienTrongLopItem> SinhViens { get; set; }
    }

    public class SinhVienTrongLopItem
    {
        public int StudentId { get; set; }
        public string TenSV { get; set; }
        public string Khoa { get; set; }
        public string Email { get; set; }
        public DateTime? NgayDangKy { get; set; }
    }
}
