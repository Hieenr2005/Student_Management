using System.Web.Mvc;
using Student_Management_System.Mock;

namespace Student_Management_System.Controllers
{
    public class AdminLopHocPhanController : Controller
    {
        public ActionResult Index()
        {
            return View(MockData.Lops()); // TODO-BACKEND
        }
    }
}
