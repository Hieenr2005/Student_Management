using System;
using System.Configuration;
using System.Data.SqlClient;
using System.IO;
using Microsoft.VisualStudio.TestTools.UnitTesting;

[assembly: DoNotParallelize]

namespace Student_Management_System.Tests
{
    // Quản lý CSDL thử: tạo một lần cho cả lượt chạy, nạp lại dữ liệu mẫu trước mỗi ca.
    [TestClass]
    public static class TestDatabase
    {
        private static string ConnectionString
        {
            get { return ConfigurationManager.ConnectionStrings["AppDbContext"].ConnectionString; }
        }

        private static string Name
        {
            get
            {
                var name = new SqlConnectionStringBuilder(ConnectionString).InitialCatalog;
                // Chốt an toàn: không bao giờ xóa dữ liệu của CSDL thật.
                if (!name.EndsWith("_Test", StringComparison.Ordinal))
                {
                    throw new InvalidOperationException("CSDL thử phải có tên kết thúc bằng _Test.");
                }
                return name;
            }
        }

        [AssemblyInitialize]
        public static void Create(TestContext context)
        {
            Drop();
            ExecuteOnMaster("CREATE DATABASE [" + Name + "]");
            Execute(Script("01_schema.sql"));
        }

        [AssemblyCleanup]
        public static void Drop()
        {
            SqlConnection.ClearAllPools();
            ExecuteOnMaster("IF DB_ID('" + Name + "') IS NOT NULL BEGIN "
                            + "ALTER DATABASE [" + Name + "] SET SINGLE_USER WITH ROLLBACK IMMEDIATE; "
                            + "DROP DATABASE [" + Name + "]; END");
        }

        public static void Reset()
        {
            Execute("DROP TRIGGER IF EXISTS trg_TestLoiDK; DROP TRIGGER IF EXISTS trg_TestLoiTK;");
            Execute("DELETE FROM DangKyHocPhan; DELETE FROM TaiKhoan; DELETE FROM SinhVien; "
                    + "DELETE FROM LopHocPhan; DELETE FROM GiangVien;");
            Execute(Script("02_seed.sql"));
        }

        public static void Execute(string sql)
        {
            Run(ConnectionString, sql);
        }

        public static int Count(string tableAndFilter)
        {
            using (var connection = new SqlConnection(ConnectionString))
            using (var command = new SqlCommand("SELECT COUNT(*) FROM " + tableAndFilter, connection))
            {
                connection.Open();
                return (int)command.ExecuteScalar();
            }
        }

        private static void ExecuteOnMaster(string sql)
        {
            var builder = new SqlConnectionStringBuilder(ConnectionString) { InitialCatalog = "master" };
            Run(builder.ConnectionString, sql);
        }

        private static void Run(string connectionString, string sql)
        {
            using (var connection = new SqlConnection(connectionString))
            using (var command = new SqlCommand(sql, connection))
            {
                connection.Open();
                command.ExecuteNonQuery();
            }
        }

        private static string Script(string file)
        {
            return File.ReadAllText(Path.Combine(AppDomain.CurrentDomain.BaseDirectory, "Database", file));
        }
    }
}
