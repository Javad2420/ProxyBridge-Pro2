# مستند انتقال پروژه ProxyNet (نسخه v1.2.4 — نسخه ساده و پایدار)

- **نسخه فعلی:** `v1.2.4` (بازگشت از `v1.3.0`؛ تمام پلاگین‌های Cloudflare/WARP/Gool/MASQUE/Tor/Psiphon حذف شدند)
- **پلتفرم هدف:** ویندوز ۱۰ و ۱۱ (۶۴ بیتی)
- **پروکسی پیش‌فرض:** `HTTP://192.168.1.102:8080`
- **آیکون:** حفظ `assets/icon.ico` اصلی نسخه ۱

## تغییرات کلیدی در v1.2.4 (نسبت به v1.2.3)
1. محدود کردن قانون `process_name` به `inbound: ["tun-in"]` تا تست‌های `Traffic Watchdog` و `detect_exit_geoip` از داخل `mixed-in` دقیقاً از مسیر `outbound/proxy` عبور کنند (نه `direct`).
2. حذف `chrome.exe` از لیست پیش‌فرض `bypass_apps` (فقط `IDMan.exe` باقی ماند).
3. افزودن `"disable_color": true` به تنظیمات لاگ `sing-box` برای حذف کدهای رنگی `[36m`.
4. فیلتر کردن کلیدهای ناشناخته در `_load_settings()` برای پاک ماندن `settings.json` در صورت نصب روی `v1.3.0`.
5. افزودن `[InstallDelete]` در `installer/setup.iss` برای حذف خودکار پوشه جامانده `plugins` نسخه `v1.3.0`.
