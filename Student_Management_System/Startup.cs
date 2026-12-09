using System;
using Microsoft.Owin;
using Microsoft.Owin.Security.Cookies;
using Owin;

[assembly: OwinStartup(typeof(Student_Management_System.Startup))]

namespace Student_Management_System
{
    public class Startup
    {
        public const string AuthenticationType = "ApplicationCookie";

        public void Configuration(IAppBuilder app)
        {
            app.UseCookieAuthentication(new CookieAuthenticationOptions
            {
                AuthenticationType = AuthenticationType,
                LoginPath = new PathString("/Account/Login"),
                CookieName = "QLSV.Auth",
                CookieHttpOnly = true,
                ExpireTimeSpan = TimeSpan.FromHours(8),
                SlidingExpiration = true
            });
        }
    }
}
