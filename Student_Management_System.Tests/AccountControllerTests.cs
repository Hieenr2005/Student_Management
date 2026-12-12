using System.Collections;
using System.Collections.Generic;
using System.Security.Claims;
using System.Web;
using System.Web.Mvc;
using System.Web.Routing;
using Microsoft.Owin.Security;
using Microsoft.VisualStudio.TestTools.UnitTesting;
using Student_Management_System.Controllers;
using Student_Management_System.ViewModels;

namespace Student_Management_System.Tests
{
    // AccountController.Login (POST), V(G) = 4. Gọi thẳng action với HttpContext giả.
    [TestClass]
    public class AccountControllerTests
    {
        private const string WrongLogin = "Tên đăng nhập hoặc mật khẩu không đúng.";

        public TestContext TestContext { get; set; }

        private sealed class FakeRequest : HttpRequestBase
        {
        }

        private sealed class FakeHttpContext : HttpContextBase
        {
            private readonly IDictionary _items = new Hashtable();
            private readonly HttpRequestBase _request = new FakeRequest();

            // OWIN lấy môi trường của request từ Items["owin.Environment"].
            public readonly Dictionary<string, object> Owin = new Dictionary<string, object>();

            public FakeHttpContext()
            {
                _items["owin.Environment"] = Owin;
            }

            public override IDictionary Items { get { return _items; } }
            public override HttpRequestBase Request { get { return _request; } }
        }

        private FakeHttpContext _http;
        private AccountController _controller;

        [TestInitialize]
        public void Setup()
        {
            TestDatabase.Reset();
            _http = new FakeHttpContext();
            var requestContext = new RequestContext(_http, new RouteData());
            _controller = new AccountController();
            _controller.ControllerContext = new ControllerContext(requestContext, _controller);
            _controller.Url = new UrlHelper(requestContext);
        }

        private ActionResult Login(string testCase, string username, string password, string returnUrl)
        {
            var result = _controller.Login(new LoginViewModel { Username = username, Password = password, ReturnUrl = returnUrl });
            TestContext.WriteLine("ACTUAL|{0}|{1}", testCase, Describe(result));
            return result;
        }

        private string Describe(ActionResult result)
        {
            var redirect = result as RedirectResult;
            if (redirect != null)
            {
                return "Redirect " + redirect.Url;
            }
            var route = result as RedirectToRouteResult;
            if (route != null)
            {
                return "Redirect to " + route.RouteValues["controller"] + "/" + route.RouteValues["action"];
            }
            var errors = _controller.ModelState[""];
            var message = errors == null ? "" : ", “" + errors.Errors[0].ErrorMessage + "”";
            return "Login view" + message + (SignedIn() == null ? ", not signed in" : "");
        }

        private ClaimsPrincipal SignedIn()
        {
            var manager = new Microsoft.Owin.OwinContext(_http.Owin).Authentication;
            AuthenticationResponseGrant grant = manager.AuthenticationResponseGrant;
            return grant == null ? null : grant.Principal;
        }

        private static void AssertRoute(ActionResult result, string controller, string action)
        {
            var route = (RedirectToRouteResult)result;
            Assert.AreEqual(controller, route.RouteValues["controller"]);
            Assert.AreEqual(action, route.RouteValues["action"]);
        }

        [TestMethod]
        public void TC26_ModelKhongHopLe()
        {
            _controller.ModelState.AddModelError("Username", "Vui lòng nhập tên đăng nhập.");

            var result = Login("TC26", "", "admin123", null);

            Assert.IsInstanceOfType(result, typeof(ViewResult));
            Assert.IsNull(SignedIn());
        }

        [TestMethod]
        public void TC27_SaiMatKhau()
        {
            var result = Login("TC27", "admin", "sai-mat-khau", null);

            Assert.IsInstanceOfType(result, typeof(ViewResult));
            Assert.AreEqual(WrongLogin, _controller.ModelState[""].Errors[0].ErrorMessage);
            Assert.IsNull(SignedIn());
        }

        [TestMethod]
        public void TC28_CoReturnUrlNoiBo()
        {
            var result = Login("TC28", "admin", "admin123", "/AdminLopHocPhan");

            Assert.AreEqual("/AdminLopHocPhan", ((RedirectResult)result).Url);
            Assert.IsNotNull(SignedIn());
        }

        [TestMethod]
        public void TC29_AdminKhongReturnUrl()
        {
            AssertRoute(Login("TC29", "admin", "admin123", null), "AdminSinhVien", "Index");
        }

        [TestMethod]
        public void TC30_SinhVienKhongReturnUrl()
        {
            AssertRoute(Login("TC30", "2210001", "123456", null), "DangKy", "Index");
        }

        [TestMethod]
        public void TC31_ReturnUrlBenNgoai()
        {
            // Không được chuyển hướng ra trang ngoài hệ thống.
            AssertRoute(Login("TC31", "admin", "admin123", "https://example.com/"), "AdminSinhVien", "Index");
        }
    }
}
