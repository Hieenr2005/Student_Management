using System.Web.Mvc;
using Student_Management_System.Models;
using Student_Management_System.Services;

namespace Student_Management_System.Controllers
{
    [Authorize(Roles = TaiKhoan.RoleAdmin)]
    public class AdminLopHocPhanController : Controller
    {
        private readonly LopHocPhanService _service = new LopHocPhanService();

        public ActionResult Index()
        {
            return View(_service.GetAll());
        }
    }
}
