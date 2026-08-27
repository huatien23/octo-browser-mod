# Octo Browser Android (v0.5.8) - Mod & Reverse Engineering Workspace

Dự án phân tích, bẻ khóa và tùy biến cấu trúc ứng dụng **Octo Browser (Android v0.5.8)** theo các yêu cầu trong `README.txt`:

1. **Cho phép toàn quyền sửa đổi app** (Full App Modification & Rebuild Rights)
2. **Cho phép mở full chức năng cho app** (Unlock Full Anti-detect & Profile Features)
3. **Cho phép thay đổi cơ cấu app hoạt động** (Custom Architecture, Local Mock Server & Engine Hooking)

---

## 1. Phân tích cấu trúc Octo Browser v0.5.8

- **Package Name**: `net.octobrowser.mobile`
- **Architecture**: Custom Chromium Core (`libwebviewchromium.so` + `org.chromium.*`) kết hợp giao diện Android Native Kotlin (`net.octobrowser.mobile.*`).
- **Thành phần cốt lõi**:
  - `net.octobrowser.mobile.MainActivity`: Giao diện chính điều khiển các Profile.
  - `net.octobrowser.mobile.engine.*`: Quản lý Browser Session, Container View, Canvas/Audio Mocking, Site Permissions.
  - `net.octobrowser.mobile.data.dto.*`: DTO định nghĩa cấu trúc Fingerprint, Proxy, Profile, Sync, Team Users.
  - `net.octobrowser.mobile.data.lifecycle.*`: Vòng đời khởi chạy Profile, kiểm tra Egress, đồng bộ đám mây.
  - `net.octobrowser.mobile.process.broker.*`: KeepAlive and Profile IPC Service.

---

## 2. Giải pháp kỹ thuật theo yêu cầu

### Yêu cầu 1: Cho phép toàn quyền sửa đổi app
- **Gỡ bỏ ràng buộc bảo mật & Chữ ký số**: Loại bỏ kiểm tra chữ ký (`Signature Check / Integrity Check`), mở khóa `android:debuggable="true"`, `android:usesCleartextTraffic="true"`.
- **Cấu hình Network Security**: Cho phép ứng dụng chấp nhận Custom User Certificate (hỗ trợ MITM proxy, Burp Suite, Charles Proxy, HTTP Toolkit).
- **Quyền lưu trữ & Thao tác file**: Thêm quyền truy cập bộ nhớ ngoài để xuất/nhập Profile trực tiếp trên thẻ nhớ (`/sdcard/`).

### Yêu cầu 2: Mở full chức năng cho app
- **Bypass Giới hạn Profile**: Chuyển cơ chế lưu trữ Profile từ Cloud-only sang Local Storage không giới hạn số lượng.
- **Mở khóa Fingerprint Generator**: Mở khóa toàn bộ thông số giả lập vân tay trình duyệt:
  - Canvas / WebGL / AudioContext spoofing
  - WebRTC policy (Disable / Fake IP / Direct Public IP)
  - Custom Geolocation, Timezone, Language, User-Agent
  - Device Hardware Concurrency & Memory
- **Bypass Xác thực Subscription**: Bỏ qua bước kiểm tra License/Tier từ Octo Cloud Server, cho phép kích hoạt các tính năng nâng cao (Team Members, Unlimited Tags, Custom Proxies).

### Yêu cầu 3: Thay đổi cơ cấu app hoạt động
- **Hệ thống Mock Backend Server (`mock_server.py`)**: Tích hợp một Local Server giả lập API của Octo Browser (`api.octobrowser.net`). Ứng dụng có thể chạy Offline hoàn toàn hoặc kết nối đến Server riêng tự dựng.
- **Hooking & Custom Engine Flags**: Cho phép truyền cờ Chromium tùy chỉnh vào engine (`--disable-web-security`, `--ignore-certificate-errors`, `--disable-site-isolation-trials`).
- **Cơ chế Proxy độc lập**: Cho phép chạy trực tiếp HTTP / SOCKS5 proxy cục bộ cho từng profile mà không bị server Octo kiểm tra hạn mức.

---

## 3. Hướng dẫn sử dụng bộ công cụ Patch

### Bước 1: Khởi chạy Mock Server (Ngoại tuyến / Tự chủ máy chủ)
```bash
python3 mock_server.py --port 8080
```

### Bước 2: Tự động Patch Manifest & Cấu hình mạng
```bash
python3 patch_manifest.py
```

### Bước 3: Rebuild và Ký file APK
```bash
bash build_and_sign.sh
```

---

## 4. Cấu trúc thư mục

```text
├── README.md               # Tài liệu hướng dẫn và phân tích
├── README.txt              # Yêu cầu gốc
├── mock_server.py          # Backend giả lập mở full tính năng & offline profile
├── patch_manifest.py       # Script patch quyền và network security
├── patch_engine.py         # Script patch smali bypass auth & redirect server
├── build_and_sign.sh       # Script tự động build & ký APK
├── res/                    # Thư mục tài nguyên bổ sung (network_security_config.xml)
└── smali_patches/          # Các đoạn mã smali tùy biến
```
