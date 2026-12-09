using System.ComponentModel.DataAnnotations;

namespace Student_Management_System.ViewModels
{
    // Các trường chỉ đọc dùng để hiển thị; khi lưu chỉ nhận SoDT, Email.
    public class HoSoViewModel
    {
        [Display(Name = "Mã sinh viên")]
        public int StudentId { get; set; }

        [Display(Name = "Họ tên")]
        public string TenSV { get; set; }

        [Display(Name = "Khoa")]
        public string Khoa { get; set; }

        [Display(Name = "Giới tính")]
        public string Gender { get; set; }

        [Display(Name = "Số điện thoại")]
        [RegularExpression(@"^[0-9]{9,15}$", ErrorMessage = "Số điện thoại chỉ gồm 9–15 chữ số.")]
        public string SoDT { get; set; }

        [Display(Name = "Email")]
        [EmailAddress(ErrorMessage = "Email không đúng định dạng.")]
        [StringLength(100, ErrorMessage = "Email tối đa 100 ký tự.")]
        public string Email { get; set; }
    }
}
