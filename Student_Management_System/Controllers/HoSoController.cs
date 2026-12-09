using System.Web;
using System.Web.Mvc;
using Student_Management_System.Models;
using Student_Management_System.Services;
using Student_Management_System.ViewModels;

namespace Student_Management_System.Controllers
{
    [Authorize(Roles = TaiKhoan.RoleSinhVien)]
    public class HoSoController : Controller
    {
        private readonly HoSoService _service = new HoSoService();

        public ActionResult Index()
        {
            var model = _service.GetHoSo(CurrentUser.StudentId());
            if (model == null)
            {
                return TaiKhoanKhongTonTai();
            }
            return View(model);
        }

        public ActionResult Edit()
        {
            var model = _service.GetHoSo(CurrentUser.StudentId());
            if (model == null)
            {
                return TaiKhoanKhongTonTai();
            }
            return View(model);
        }

        [HttpPost, ValidateAntiForgeryToken]
        public ActionResult Edit([Bind(Include = "SoDT,Email")] HoSoViewModel model)
        {
            var hoSo = _service.GetHoSo(CurrentUser.StudentId());
            if (hoSo == null)
            {
                return TaiKhoanKhongTonTai();
            }

            if (!ModelState.IsValid)
            {
                model.StudentId = hoSo.StudentId;
                model.TenSV = hoSo.TenSV;
                model.Khoa = hoSo.Khoa;
                model.Gender = hoSo.Gender;
                return View(model);
            }

            var result = _service.UpdateLienHe(hoSo.StudentId, model.SoDT, model.Email);
            TempData[result.Success ? "Success" : "Error"] = result.Message;
            return RedirectToAction("Index");
        }

        // Sinh viên đã bị Admin xóa trong lúc đang đăng nhập.
        private ActionResult TaiKhoanKhongTonTai()
        {
            HttpContext.GetOwinContext().Authentication.SignOut(Startup.AuthenticationType);
            TempData["Error"] = "Tài khoản không còn tồn tại.";
            return RedirectToAction("Login", "Account");
        }
    }
}
