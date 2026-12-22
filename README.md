<div align="center">

# ProxyNet

**v1.2.4** · Windows 10 & 11 (64-bit) · Powered by `sing-box`

<p>
  <a href="#persian"><b>فارسی (Persian)</b></a>
  &nbsp;·&nbsp;
  <a href="#english"><b>English</b></a>
  &nbsp;·&nbsp;
  <a href="#chinese"><b>简体中文 (Chinese)</b></a>
</p>

<p>
  <img src="https://img.shields.io/badge/Version-1.2.4-0ea5e9?style=for-the-badge" alt="Version" />
  <img src="https://img.shields.io/badge/Platform-Windows%2010%20%7C%2011%20(x64)-2563eb?style=for-the-badge" alt="Platform" />
  <img src="https://img.shields.io/badge/Core-sing--box%20v1.10.7-10b981?style=for-the-badge" alt="Core" />
</p>

</div>

---

<a id="persian"></a>

<div dir="rtl">

## راهنمای فارسی

**ProxyNet** یک نرم‌افزار دسکتاپ سبک و ساده برای مدیریت پروکسی و تونل کل سیستم در **ویندوز ۱۰ و ۱۱ (۶۴ بیتی)** است که بر پایه هسته **sing-box** ساخته شده و بدون نیاز به تنظیمات پیچیده یا دستورات PowerShell، ترافیک اینترنت شما را از طریق پروکسی دلخواه‌تان پایدار نگه می‌دارد.

### قابلیت‌های کلیدی

- **پروکسی دستی (`HTTP/HTTPS` و `SOCKS5`):** قابل تنظیم برای هر سرور محلی یا راه دور (مثلاً `HTTP://192.168.1.102:8080`).
- **اتصال مجدد خودکار و نامحدود + Traffic Watchdog:** علاوه بر بررسی زنده بودن هسته و باز بودن پورت پروکسی، عبور واقعی ترافیک اینترنت را از داخل پروکسی بررسی می‌کند و در صورت قطع اتصال یا توقف ترافیک، به‌صورت نامحدود تا برقراری مجدد تلاش می‌کند.
- **بی‌نیاز از PowerShell (تنظیم خودکار فایروال):** استفاده از `stack: gvisor` به‌عنوان حالت پیش‌فرض (رفع مشکل مسدود شدن TCP روی پروفایل Public ویندوز) به همراه ثبت خودکار و مخفی قانون فایروال (`profile=any`) هنگام نصب و پیش از هر اتصال.
- **خودترمیمی ۵ مرحله‌ای:** در صورت تداخل درایور مجازی `WinTUN` یا نبود دسترسی ادمین، به‌طور خودکار بین حالت‌های `TUN (gvisor)`، `TUN (mixed)`، حالت ایمن و **System Proxy ویندوز** جابه‌جا می‌شود.
- **خروج تمیز و انتظار واقعی برای TUN:** ارسال سیگنال خروج تمیز (`CTRL_C_EVENT`) برای بسته شدن صحیح کارت شبکه `WinTUN` و جلوگیری از باقی ماندن آداپتورهای معیوب.
- **اجرا هنگام شروع با ویندوز و اتصال خودکار پس از اجرا:** ثبت استاندارد از طریق Windows Task Scheduler (`/RL HIGHEST`) بدون خطای UAC.
- **کنترل از نوار کنار ساعت (System Tray):** قطع و وصل سریع، مشاهده وضعیت لحظه‌ای، به‌روزرسانی IP و کشور، فعال/غیرفعال کردن `Kill Switch` و استارتاپ.
- **تشخیص خودکار کشور و پرچم رنگی (SVG):** نمایش آی‌پی عمومی، نام فارسی کشور، شهر و پینگ بلافاصله پس از اتصال.
- **مسیریابی هوشمند و امنیت:** بایپس برنامه‌های دلخواه، دور زدن سایت‌ها و آی‌پی‌های ایران (`GeoIP/GeoSite`)، مسدودساز تبلیغات (`AdBlock`)، جلوگیری از نشت DNS، **Kill Switch** و هشدار تداخل VPNهای فعال.
- **تب عیب‌یابی خودکار:** بررسی یک‌کلیک سلامت فایل‌ها، فایروال، دسترسی ادمین و کپی گزارش خطا.

### نصب و اجرا

از بخش **Releases** همین مخزن دانلود کنید:

1. **نسخه نصبی (پیشنهادی):** `ProxyNet-Setup-v1.2.4-Win64.exe`
2. **نسخه پرتابل (بدون نصب):** `ProxyNet-Portable-v1.2.4-Win64.zip`

</div>

---

<a id="english"></a>

## English

**ProxyNet** is a lightweight, clean desktop proxy and system-wide tunnel manager for **Windows 10 & 11 (64-bit)** powered by **sing-box**. It works out of the box without manual PowerShell commands or extra bundled VPN plugins.

### Key Features

- **Manual Proxy (`HTTP/HTTPS` & `SOCKS5`):** Configurable for any local or remote proxy server (e.g., `HTTP://192.168.1.102:8080`).
- **Unlimited Auto-Reconnect & Traffic Watchdog:** Monitors core health, upstream port reachability, and real end-to-end internet connectivity through the proxy, retrying indefinitely until restored or manually cancelled.
- **Zero-PowerShell Experience:** Uses `stack: gvisor` by default to prevent Windows Public-profile firewall TCP drops, and automatically registers an inbound Windows Firewall rule (`profile=any`) during installation and before each connection.
- **5-Stage Auto-Healing Fallback:** Switches automatically between `TUN (gvisor)`, `TUN (mixed)`, safe TUN mode, and **Windows System Proxy** if `WinTUN` encounters a conflict or admin rights are unavailable.
- **Clean Exit & True TUN Readiness:** Gracefully shuts down `sing-box` with `CTRL_C_EVENT` so `WinTUN` closes cleanly without orphaned adapters.
- **Run on Windows Startup & Auto-Connect on Launch:** Registered via Windows Task Scheduler (`/RL HIGHEST`, UAC-safe).
- **System Tray Controls:** Quick connect/disconnect, live status, IP/country refresh, `Kill Switch` toggle, and startup toggle.
- **Automatic GeoIP & SVG Flags:** Displays public IP, country, city, and latency after connecting, with embedded SVG flags for Windows 10.
- **Smart Routing & Security:** Per-app bypass, Iran `GeoIP/GeoSite` bypass, AdBlock, DNS leak protection, **Kill Switch**, and conflicting VPN detection.

### Download & Installation

Download from the **Releases** section:

1. **Installer (Recommended):** `ProxyNet-Setup-v1.2.4-Win64.exe`
2. **Portable:** `ProxyNet-Portable-v1.2.4-Win64.zip`

---

<a id="chinese"></a>

## 简体中文

**ProxyNet** 是一款专为 **Windows 10 和 11（64 位）** 打造的轻量级桌面代理与全局隧道管理工具，基于 **sing-box** 内核构建，精简稳定、无多余插件，无需手动输入 PowerShell 命令即可使用。

### 核心功能

- **手动代理（`HTTP/HTTPS` 与 `SOCKS5`）：** 支持任意本地或远程代理服务器（例如 `HTTP://192.168.1.102:8080`）。
- **无限自动重连与真实流量监控（Traffic Watchdog）：** 同时检测内核存活、上游端口与真实网络连通性，断线或无流量时自动无限次重试。
- **免 PowerShell 配置：** 默认使用 `stack: gvisor`，并在安装时及每次连接前自动静默添加 Windows 防火墙放行规则（`profile=any`）。
- **5 级自动自愈回退：** 自动在 `TUN (gvisor)`、`TUN (mixed)`、安全模式与 **Windows 系统代理** 之间切换。
- **优雅退出与真实就绪检测：** 通过 `CTRL_C_EVENT` 优雅关闭 `sing-box`，避免残留异常虚拟网卡。
- **开机自启与启动后自动连接：** 通过 Windows 任务计划程序（`/RL HIGHEST`）安全注册。
- **系统托盘快捷控制与自动 GeoIP/SVG 国旗：** 支持托盘快速控制、自动显示出口 IP/国家与 SVG 国旗。
- **智能分流与安全保护：** 应用绕过、伊朗分流、广告拦截、防 DNS 泄漏、**Kill Switch** 与冲突 VPN 检测。

### 下载与安装

请前往本仓库 **Releases** 页面下载：

1. **安装版（推荐）：** `ProxyNet-Setup-v1.2.4-Win64.exe`
2. **便携版（免安装）：** `ProxyNet-Portable-v1.2.4-Win64.zip`

---

<div align="center">
  <sub>Built with <a href="https://github.com/SagerNet/sing-box">sing-box</a> and <a href="https://www.wintun.net/">WinTUN</a>.</sub>
</div>
