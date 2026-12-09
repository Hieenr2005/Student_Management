namespace Student_Management_System.Models
{
    public class LopHocPhan
    {
        public int ClassId { get; set; }
        public string TenMon { get; set; }
        public byte SoTinChi { get; set; }
        public string ThoiGianHoc { get; set; }
        public int SiSoToiDa { get; set; }
        public int? GiangVienId { get; set; }

        public GiangVien GiangVien { get; set; }
    }
}
