```markdown
# PDF Scanned-Book Explanations (Automated) + واجهة HTML

هذا المشروع الآن يتضمّن:
- آلية GitHub Actions لتحليل ملفات PDF المَصوّرة واستخراج شروحات سطرًا بسطر تحفظ تحت /explanations/<pdf_name>/page_<n>.txt
- واجهة ويب بسيطة تعتمد على Flask لعرض ملفات PDF المصوّرة مع الشروحات المصاحبة لكل صفحة.

ما يوفِّره التطبيق:
- استعراض ملفات PDF الموجودة في مجلد المستودع.
- عرض صفحة PDF باستخدام PDF.js (عميل-side).
- تحميل وعرض شرح الصفحة من ملف explanations/<pdf_name>/page_<n>.txt أسفل المشاهد.
- إن لم توجد شروحات لصفحة ما، يظهر تحذير مناسب.

تشغيل محلي سريع (مناسب للاختبار أو الاستضافة البسيطة):
1. أنشئ بيئة Python وركّب المتطلبات:
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
2. تشغيل التطبيق:
   python3 web/app.py
3. افتح المتصفح: http://127.0.0.1:5000

ملاحظات للنشر على GitHub:
- يمكنك تشغيل الـ workflow كما في .github/workflows/ocr-explain.yml لإنتاج ملفات explanations عند إضافة/تعديل PDF.
- الواجهة بصيغة Flask تُوفّر صفحة ثابتة وتعرض ملفات من المستودع نفسه؛ إن رغبت نشرًا ثابتًا (GitHub Pages) يمكن تحويل الواجهة إلى صفحات ثابتة تعتمد على ملفات JSON لتشكيل قائمة الكتب والشروحات.

تنبيهات:
- تأكد من أن ملفات explanations موجودة ومرئية من التطبيق (المجلد ضمن نفس المستودع).
- لو أردت، أستطيع تعديل الواجهة للعمل كصفحة مستقلة بدون Flask (static-only) لكي تستضيفها على GitHub Pages.
```