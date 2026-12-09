using System.Collections.Generic;
using System.ComponentModel.DataAnnotations;

namespace Student_Management_System.ViewModels
{
    public class SinhVienListViewModel
    {
        public string Keyword { get; set; }
        public List<SinhVienItem> SinhViens { get; set; }
    }

    public class SinhVienItem
    {
        public int StudentId { get; set; }
        public string TenSV { get; set; }
        public string Khoa { get; set; }
        public string Gender { get; set; }
        public string SoDT { get; set; }
        public string Email { get; set; }
    }

    // Dùng cho form Sửa; form Thêm dùng SinhVienCreateViewModel (thêm mật khẩu).
    public class SinhVienFormViewModel
    {
        [Display(Name = "Mã sinh viên")]
        [Required(ErrorMessage = "Vui lòng nhập mã sinh viên.")]
        [Range(1, int.MaxValue, ErrorMessage = "Mã sinh viên phải là số nguyên dương.")]
        public int? StudentId { get; set; }

        [Display(Name = "Họ tên")]
        [Required(ErrorMessage = "Vui lòng nhập họ tên.")]
        [StringLength(100, ErrorMessage = "Họ tên tối đa 100 ký tự.")]
        public string TenSV { get; set; }

        [Display(Name = "Khoa")]
        [StringLength(10, ErrorMessage = "Khoa tối đa 10 ký tự.")]
        public string Khoa { get; set; }

        [Display(Name = "Giới tính")]
        [StringLength(10, ErrorMessage = "Giới tính tối đa 10 ký tự.")]
        public string Gender { get; set; }

        [Display(Name = "Số điện thoại")]
        [RegularExpression(@"^[0-9]{9,15}$", ErrorMessage = "Số điện thoại chỉ gồm 9–15 chữ số.")]
        public string SoDT { get; set; }

        [Display(Name = "Email")]
        [EmailAddress(ErrorMessage = "Email không đúng định dạng.")]
        [StringLength(100, ErrorMessage = "Email tối đa 100 ký tự.")]
        public string Email { get; set; }
    }

    public class SinhVienCreateViewModel : SinhVienFormViewModel
    {
        [Display(Name = "Mật khẩu ban đầu")]
        [Required(ErrorMessage = "Vui lòng nhập mật khẩu.")]
        [StringLength(100, MinimumLength = 6, ErrorMessage = "Mật khẩu tối thiểu 6 ký tự.")]
        [DataType(DataType.Password)]
        public string MatKhau { get; set; }
    }
}
