using System.Web.Mvc;
using Student_Management_System.ViewModels;

namespace Student_Management_System.Controllers
{
    public class AccountController : Controller
    {
        public ActionResult Login(string returnUrl)
        {
            return View(new LoginViewModel { ReturnUrl = returnUrl });
        }

        [HttpPost, ValidateAntiForgeryToken]
        public ActionResult Login(LoginViewModel model)
        {
            if (!ModelState.IsValid)
            {
                return View(model);
            }

            // TODO-BACKEND: kiểm tra tài khoản, tạo cookie đăng nhập
            if (model.Username == "admin")
            {
                return RedirectToAction("Index", "AdminSinhVien");
            }
            return RedirectToAction("Index", "DangKy");
        }

        [HttpPost, ValidateAntiForgeryToken]
        public ActionResult Logout()
        {
            // TODO-BACKEND: xóa cookie đăng nhập
            TempData["Success"] = "Bạn đã đăng xuất.";
            return RedirectToAction("Login");
        }
    }
}
