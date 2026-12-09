namespace Student_Management_System.Services
{
    // Kết quả của một thao tác thay đổi dữ liệu; Message hiển thị qua TempData.
    public class ServiceResult
    {
        public bool Success { get; private set; }
        public string Message { get; private set; }

        public static ServiceResult Ok(string message)
        {
            return new ServiceResult { Success = true, Message = message };
        }

        public static ServiceResult Fail(string message)
        {
            return new ServiceResult { Success = false, Message = message };
        }
    }
}
