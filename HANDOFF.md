# مستند انتقال پروژه ProxyNet (نسخه v1.2.5 — نسخه ساده و پایدار)

- **نسخه فعلی:** `v1.2.5` (بازگشت از `v1.3.0`؛ تمام پلاگین‌های Cloudflare/WARP/Gool/MASQUE/Tor/Psiphon حذف شدند)
- **پلتفرم هدف:** ویندوز ۱۰ و ۱۱ (۶۴ بیتی)
- **پروکسی پیش‌فرض:** `HTTP://192.168.1.102:8080`
- **آیکون:** حفظ `assets/icon.ico` اصلی نسخه ۱

## تغییرات کلیدی در v1.2.5 (نسبت به v1.2.4)
1. **رفع خطای مرگبار کانفیگ در `sing-box v1.10.7` (`log.disable_color`):** فیلد `disable_color` در فایل JSON نسخه `1.10.7` پشتیبانی نمی‌شد و باعث شکست `sing-box check` در تمام ۵ حالت می‌شد. این فیلد حذف شد و کدهای رنگی ANSI به‌جای آن در پایتون پاکسازی می‌شوند؛ همچنین اعتبارسنجی واقعی با `sing-box.exe check -c` به `scripts/smoke_test.py` (و CI گیت‌هاب) اضافه شد.
2. **رفع باگ بحرانی Kill Switch:** در فایروال ویندوز قانون `action=block` همیشه بر `action=allow` اولویت دارد و قبلاً هنگام اتصال، تمام برنامه‌ها و حتی `sing-box.exe` را مسدود می‌کرد. اکنون Kill Switch فقط هنگام افت ناگهانی (`reconnecting`) و صرفاً روی IPهای عمومی (با استثنای LAN، Loopback و IP پروکسی مبدأ) اعمال و بلافاصله پس از اتصال برداشته می‌شود.
3. **رفع مشکل مسمومیت DNS در ایران و عبور نکردن ترافیک برنامه‌ها:** فعال‌سازی `strict_route: true` و `sniff_override_destination: true` روی `tun-in` (با فال‌بک امن `strict_route: false` در حالت ایمن)، پاکسازی خودکار کش DNS ویندوز (`ipconfig /flushdns`) پس از اتصال، و هدایت آی‌پی‌های مسموم `10.10.34.34–36` به `proxy` پیش از قانون `ip_is_private`.
4. **مهاجرت خودکار `settings.json` (`config_schema: 2`):** حذف خودکار `chrome.exe` جامانده در `bypass_apps` از نسخه‌های قدیمی.
5. **اصلاح نصاب ۶۴بیتی (`installer/setup.iss`):** افزودن `ArchitecturesAllowed=x64compatible` و `ArchitecturesInstallIn64BitMode=x64compatible` برای نصب در `C:\Program Files\ProxyNet` و جایگزینی کامل نسخه‌های قدیمی (`1.1.0`) بدون ایجاد کپی تکراری در `Program Files (x86)`.
6. **تشخیص تداخل با `ProxyBridge`** (`proxybridge.exe` / `proxybridgesvc.exe`) در لیست VPNهای متداخل.

## تغییرات کلیدی در v1.2.4 (نسبت به v1.2.3)
1. محدود کردن قانون `process_name` به `inbound: ["tun-in"]` تا تست‌های `Traffic Watchdog` و `detect_exit_geoip` از داخل `mixed-in` دقیقاً از مسیر `outbound/proxy` عبور کنند (نه `direct`).
2. حذف `chrome.exe` از لیست پیش‌فرض `bypass_apps` (فقط `IDMan.exe` باقی ماند).
3. افزودن `"disable_color": true` به تنظیمات لاگ `sing-box` برای حذف کدهای رنگی `[36m`.
4. فیلتر کردن کلیدهای ناشناخته در `_load_settings()` برای پاک ماندن `settings.json` در صورت نصب روی `v1.3.0`.
5. افزودن `[InstallDelete]` در `installer/setup.iss` برای حذف خودکار پوشه جامانده `plugins` نسخه `v1.3.0`.
