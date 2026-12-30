# شد داخلي الاطياف — Android APK project

يحتوي هذا المجلد على ملفات التطبيق وملف GitHub Actions لبناء APK.

## المحتويات
- `main.py`: كود التطبيق الأصلي، دون تعديل.
- `icon.png`: أيقونة التطبيق الأصلية.
- `buildozer.spec`: إعدادات Buildozer مع إعدادات Android محددة.
- `shadd_altayaf_apk_project.zip`: أرشيف المشروع الأصلي الذي يفكّه Workflow تلقائياً.
- `.github/workflows/build-apk.yml`: استخراج الأرشيف وبناء APK ورفع الناتج.

## الاستخدام
ارفع محتويات هذا المجلد إلى جذر مستودع GitHub مع الحفاظ على المجلد المخفي `.github`، ثم افتح تبويب Actions وشغّل `Extract ZIP and Build APK` أو ادفع تحديثاً إلى `main` أو `master`.

عند النجاح، حمّل APK من Artifacts باسم `shadd-altayaf-apk`. عند الفشل، حمّل سجل البناء باسم `buildozer-error-log`.

ملاحظة: تم الإبقاء على `main.py` و`icon.png` كما هما في الأرشيف الأصلي. لم يتم التحقق من نجاح بناء APK على runner فعلي؛ قد تظهر متطلبات إضافية بحسب توافق مكتبات المشروع مع Android.
