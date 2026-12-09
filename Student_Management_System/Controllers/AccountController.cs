using System.Security.Claims;
using System.Web;
using System.Web.Mvc;
using Microsoft.Owin.Security;
using Student_Management_System.Models;
using Student_Management_System.Services;
using Student_Management_System.ViewModels;

namespace Student_Management_System.Controllers
{
    public class AccountController : Controller
    {
        private readonly AuthService _service = new AuthService();

        [AllowAnonymous]
        public ActionResult Login(string returnUrl)
        {
            if (Request.IsAuthenticated)
            {
                return RedirectToHome(User.IsInRole(TaiKhoan.RoleAdmin));
            }
            return View(new LoginViewModel { ReturnUrl = returnUrl });
        }

        [HttpPost, AllowAnonymous, ValidateAntiForgeryToken]
        public ActionResult Login(LoginViewModel model)
        {
            if (!ModelState.IsValid)
            {
                return View(model);
            }

            var identity = _service.Login(model.Username, model.Password);
            if (identity == null)
            {
                ModelState.AddModelError("", "Tên đăng nhập hoặc mật khẩu không đúng.");
                return View(model);
            }

            Authentication.SignIn(new AuthenticationProperties { IsPersistent = false }, identity);

            if (Url.IsLocalUrl(model.ReturnUrl))
            {
                return Redirect(model.ReturnUrl);
            }
            return RedirectToHome(identity.HasClaim(ClaimTypes.Role, TaiKhoan.RoleAdmin));
        }

        [HttpPost, Authorize, ValidateAntiForgeryToken]
        public ActionResult Logout()
        {
            Authentication.SignOut(Startup.AuthenticationType);
            TempData["Success"] = "Bạn đã đăng xuất.";
            return RedirectToAction("Login");
        }

        private IAuthenticationManager Authentication
        {
            get { return HttpContext.GetOwinContext().Authentication; }
        }

        private ActionResult RedirectToHome(bool isAdmin)
        {
            return isAdmin ? RedirectToAction("Index", "AdminSinhVien") : RedirectToAction("Index", "DangKy");
        }
    }
}
