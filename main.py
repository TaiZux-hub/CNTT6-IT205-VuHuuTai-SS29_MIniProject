from abc import ABC, abstractmethod


ERR_IOT_01 = "[Lỗi] (ERR-IOT-01): Mã thiết bị không hợp lệ! Phải gồm đúng 10 ký tự và bắt đầu bằng tiền tố quy định."
ERR_IOT_02 = "[Lỗi] (ERR-IOT-02): Thao tác bị từ chối! Hệ thống chưa có thông tin thiết bị hoạt động."
ERR_IOT_03 = "[Lỗi] (ERR-IOT-03): Định dạng dữ liệu sai! Giá trị nhập vào phải là số lớn hơn 0."
ERR_IOT_04 = "[Lỗi] (ERR-IOT-04): Lỗi kiểu dữ liệu! Không thể thực hiện toán tử với đối tượng ngoài hệ thống."
ERR_IOT_05 = "[Lỗi] (ERR-IOT-05): Xung đột kiến trúc! Không thể xuất dữ liệu do cấu hình cổng ngoại vi không tương thích."
ERR_IOT_06 = "[Lỗi] (ERR-IOT-06): Lựa chọn không hợp lệ! Vui lòng nhập đúng số thứ tự chức năng từ 1 đến 7."


class BaseDevice(ABC):
    factory_name = "Rikkei Smart Factory"
    base_maintenance_cost = 1000000

    def __init__(self, device_code, device_name, operating_hours=0):
        if not self.validate_device_code(device_code):
            raise ValueError(ERR_IOT_01)

        self.device_code = device_code
        self.device_name = device_name
        self.__operating_hours = operating_hours

    @property
    def operating_hours(self):
        return self.__operating_hours

    @property
    def device_name(self):
        return self.__device_name

    @device_name.setter
    def device_name(self, value):
        self.__device_name = " ".join(value.strip().upper().split())

    def add_operating_hours(self, hours):
        if hours <= 0:
            raise ValueError(ERR_IOT_03)
        self.__operating_hours += hours

    @staticmethod
    def validate_device_code(device_code):
        return (
            isinstance(device_code, str)
            and len(device_code) == 10
            and device_code[0].isalpha()
        )

    @classmethod
    def update_maintenance_cost(cls, new_cost):
        if new_cost <= 0:
            raise ValueError(ERR_IOT_03)
        cls.base_maintenance_cost = new_cost

    def __add__(self, other):
        if not isinstance(other, BaseDevice):
            raise TypeError(ERR_IOT_04)
        return self.operating_hours + other.operating_hours

    def __lt__(self, other):
        if not isinstance(other, BaseDevice):
            raise TypeError(ERR_IOT_04)
        return self.operating_hours < other.operating_hours

    @abstractmethod
    def track_performance(self):
        pass

    @abstractmethod
    def run_diagnostic(self):
        pass


class ThermalSensor(BaseDevice):
    def __init__(
        self,
        device_code,
        device_name,
        operating_hours=0,
        current_temperature=0.0,
        safety_threshold=80.0
    ):
        super().__init__(device_code, device_name, operating_hours)
        self.current_temperature = current_temperature
        self.safety_threshold = safety_threshold

    def track_performance(self):
        thermal_margin = self.safety_threshold - self.current_temperature
        return f"Biên độ nhiệt an toàn: {thermal_margin:.1f} độ C"

    def run_diagnostic(self):
        if self.current_temperature > self.safety_threshold:
            return (
                "Nguy hiểm: Vượt ngưỡng nhiệt! "
                f"(Nhiệt độ hiện tại: {self.current_temperature:.1f} độ C / "
                f"Ngưỡng an toàn: {self.safety_threshold:.1f} độ C)"
            )
        return "Trạng thái nhiệt độ ổn định."


class ProductionRobot(ThermalSensor):
    def __init__(
        self,
        device_code,
        device_name,
        operating_hours=0,
        completed_products=0,
        current_temperature=0.0,
        safety_threshold=80.0
    ):
        super().__init__(
            device_code,
            device_name,
            operating_hours,
            current_temperature,
            safety_threshold
        )
        self.completed_products = completed_products

    def track_performance(self):
        if self.operating_hours == 0:
            return "Chỉ số hiệu suất thiết bị tổng thể (OEE): 0.0%"

        oee = self.completed_products / (self.operating_hours * 50) * 100
        return f"Chỉ số hiệu suất thiết bị tổng thể (OEE): {oee:.1f}%"

    def run_diagnostic(self):
        if self.completed_products > 10000:
            return "Cảnh báo: Robot cần bảo dưỡng do sản lượng vượt 10,000 sản phẩm."

        return super().run_diagnostic()


class HybridSmartActuator(ProductionRobot):
    pass


class MQTTEngineGateway:
    def process_stream(self, device):
        print("[Hệ thống MQTT Engine]: Đang khởi tạo băng thông kết nối dữ liệu IoT...")
        print("Xác thực cổng ngoại vi bằng Duck Typing thành công!")
        print(
            f"Dữ liệu của thiết bị {device.device_code} "
            "đã được đóng gói và xuất chuỗi luồng thành công."
        )


class ERPReportGateway:
    def process_stream(self, device):
        print("[Hệ thống ERP Report]: Đang đồng bộ dữ liệu quản trị nhà máy...")
        print("Xác thực cổng ngoại vi bằng Duck Typing thành công!")
        print(
            f"Dữ liệu của thiết bị {device.device_code} "
            "đã được đồng bộ vào hệ thống ERP thành công."
        )


def export_telemetry_data(data_gateway, device_object):
    if not hasattr(data_gateway, "process_stream"):
        raise TypeError(ERR_IOT_05)

    data_gateway.process_stream(device_object)


def input_positive_number(prompt, number_type=float):
    try:
        value = number_type(input(prompt))
        if value <= 0:
            raise ValueError
        return value
    except ValueError:
        raise ValueError(ERR_IOT_03)


def show_menu():
    print("\n" + "=" * 70)
    print("RIKKEI SMART FACTORY IOT SIMULATOR")
    print("=" * 70)
    print("1. Đăng ký & Khởi tạo thiết bị IoT mới")
    print("2. Xem thông tin thiết bị & Thứ tự kế thừa MRO")
    print("3. Check-in giờ vận hành & Cập nhật chỉ số hiệu suất")
    print("4. Thực thi quy trình tự chẩn đoán kỹ thuật")
    print("5. Cộng gộp thời gian tải & So sánh hao mòn")
    print("6. Xuất dữ liệu vận hành ra Cổng ngoại vi")
    print("7. Thoát chương trình")
    print("=" * 70)


def register_device(devices_list):
    print("--- ĐĂNG KÝ THIẾT BỊ IOT MỚI ---")
    print("1. Production Robot (Robot sản xuất lắp ráp)")
    print("2. Thermal Sensor (Cảm biến nhiệt độ)")
    print("3. Hybrid Smart Actuator (Thiết bị truyền động lai)")

    device_type = input("Chọn phân loại thiết bị (1-3): ")
    device_code = input("Nhập mã thiết bị 10 ký tự: ")

    if not BaseDevice.validate_device_code(device_code):
        print(ERR_IOT_01)
        return None

    device_name = input("Nhập tên thiết bị: ")

    try:
        if device_type == "1":
            device = ProductionRobot(device_code, device_name)
            print("[Thành công]: Đăng ký Robot sản xuất thành công!")

        elif device_type == "2":
            temperature = input_positive_number("Nhập nhiệt độ hiện tại: ")
            threshold = input_positive_number("Nhập ngưỡng an toàn: ")
            device = ThermalSensor(
                device_code,
                device_name,
                current_temperature=temperature,
                safety_threshold=threshold
            )
            print("[Thành công]: Đăng ký Cảm biến nhiệt độ thành công!")

        elif device_type == "3":
            temperature = input_positive_number("Nhập nhiệt độ hiện tại: ")
            threshold = input_positive_number("Nhập ngưỡng an toàn: ")
            device = HybridSmartActuator(
                device_code,
                device_name,
                current_temperature=temperature,
                safety_threshold=threshold
            )
            print("[Thành công]: Đăng ký Thiết bị lai Hybrid thành công!")

        else:
            print(ERR_IOT_06)
            return None

        devices_list.append(device)
        print(f"Tên thiết bị: {device.device_name}")
        return device

    except ValueError as error:
        print(error)
        return None


def show_device_info(current_device):
    if current_device is None:
        print(ERR_IOT_02)
        return

    print("--- THÔNG TIN THIẾT BỊ HIỆN TẠI ---")
    print(f"Loại thiết bị: {current_device.__class__.__name__}")
    print(f"Nhà máy: {current_device.factory_name}")
    print(f"Mã thiết bị: {current_device.device_code}")
    print(f"Tên thiết bị: {current_device.device_name}")
    print(f"Số giờ vận hành: {current_device.operating_hours} giờ")

    if hasattr(current_device, "completed_products"):
        print(f"Sản phẩm hoàn thành: {current_device.completed_products} sản phẩm")

    if hasattr(current_device, "current_temperature"):
        print(f"Nhiệt độ hiện tại: {current_device.current_temperature:.1f} độ C")

    mro_list = [cls.__name__ for cls in current_device.__class__.mro()]
    print("[Hệ thống MRO]: " + " -> ".join(mro_list))


def update_performance(current_device):
    if current_device is None:
        print(ERR_IOT_02)
        return

    print("--- GHI NHẬN SỐ LIỆU VẬN HÀNH ---")

    try:
        hours = input_positive_number("Nhập số giờ chạy mới phát sinh: ", int)
        current_device.add_operating_hours(hours)

        if hasattr(current_device, "completed_products"):
            products = input_positive_number(
                "Nhập số lượng sản phẩm hoàn thành mới bổ sung: ",
                int
            )
            current_device.completed_products += products

        if hasattr(current_device, "current_temperature"):
            new_temperature = input_positive_number("Nhập nhiệt độ hiện tại mới: ")
            current_device.current_temperature = new_temperature

        print("[Thành công]: Đã cập nhật số liệu vận hành.")
        print(f"Tổng số giờ chạy tích lũy: {current_device.operating_hours} giờ.")
        print(current_device.track_performance())

    except ValueError as error:
        print(error)


def run_diagnostic(current_device):
    if current_device is None:
        print(ERR_IOT_02)
        return

    print("--- QUY TRÌNH TỰ CHẨN ĐOÁN LỖI KỸ THUẬT ---")
    result = current_device.run_diagnostic()

    if "Nguy hiểm" in result or "Cảnh báo" in result:
        print("[Cảnh báo hệ thống]: Thiết bị phát hiện trạng thái bất thường!")

    print(f"Kết quả chẩn đoán: {result}")
    print(
        "Định mức chi phí bảo trì hệ thống dự kiến: "
        f"{current_device.base_maintenance_cost:,} VND"
    )


def compare_devices(devices_list, current_device):
    if current_device is None:
        print(ERR_IOT_02)
        return

    if len(devices_list) < 2:
        print("[Thông báo]: Cần ít nhất 2 thiết bị trong hệ thống để so sánh.")
        return

    print("--- KIỂM KÊ & SO SÁNH TẢI (OPERATOR OVERLOADING) ---")
    print(
        f"Thiết bị hiện tại (A): {current_device.device_code} "
        f"(Số giờ chạy: {current_device.operating_hours} giờ)"
    )

    print("Danh sách thiết bị có thể chọn:")
    for device in devices_list:
        if device is not current_device:
            print(
                f"- {device.device_code} "
                f"({device.device_name} - Số giờ chạy: {device.operating_hours} giờ)"
            )

    target_code = input("Chọn mã thiết bị đối ứng (B) từ danh sách: ")

    target_device = None
    for device in devices_list:
        if device.device_code == target_code and device is not current_device:
            target_device = device
            break

    if target_device is None:
        print("[Lỗi]: Không tìm thấy thiết bị đối ứng hợp lệ.")
        return

    try:
        if current_device < target_device:
            print("[Kết quả So sánh (__lt__)]: Hao mòn của thiết bị A ÍT HƠN thiết bị B.")
        else:
            print("[Kết quả So sánh (__lt__)]: Hao mòn của thiết bị A KHÔNG ÍT HƠN thiết bị B.")

        total_hours = current_device + target_device
        print(
            "[Kết quả Tổng hợp (__add__)]: Tổng thời gian tải vận hành "
            f"của cả 2 thiết bị là: {total_hours} giờ."
        )

    except TypeError as error:
        print(error)


def export_data(current_device):
    if current_device is None:
        print(ERR_IOT_02)
        return

    print("--- XUẤT DỮ LIỆU VẬN HÀNH RA CỔNG NGOẠI VI ---")
    print("1. Xuất dữ liệu qua cổng MQTT (Cloud Stream)")
    print("2. Đồng bộ số liệu vào hệ thống quản trị ERP")

    choice = input("Chọn cổng kết nối ngoại vi (1-2): ")

    try:
        if choice == "1":
            gateway = MQTTEngineGateway()
        elif choice == "2":
            gateway = ERPReportGateway()
        else:
            print(ERR_IOT_06)
            return

        export_telemetry_data(gateway, current_device)

    except TypeError as error:
        print(error)


def main():
    devices_list = []
    current_device = None

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-7): ")

        match choice:
            case "1":
                new_device = register_device(devices_list)
                if new_device is not None:
                    current_device = new_device

            case "2":
                show_device_info(current_device)

            case "3":
                update_performance(current_device)

            case "4":
                run_diagnostic(current_device)

            case "5":
                compare_devices(devices_list, current_device)

            case "6":
                export_data(current_device)

            case "7":
                print("Cảm ơn bạn đã sử dụng hệ thống Quản lý Thiết bị Rikkei Smart Factory IoT Pro!")
                break

            case _:
                print(ERR_IOT_06)


if __name__ == "__main__":
    main()