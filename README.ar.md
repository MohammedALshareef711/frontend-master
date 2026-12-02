# frontend-master

منظومة مهارات هندسة الواجهات، تضم 77 مهارة أصلية وفهرس 64 مصدرًا وواجهات تجريبية محلية. ابدأ بملف AGENTS.md ومهارة frontend-master-orchestrator.

## التشغيل
- `python scripts/toolkit.py validate`
- `python scripts/toolkit.py serve` ثم افتح http://127.0.0.1:8765/showcases/
- `python scripts/toolkit.py install-into-project /path/to/project` لنقل المهارات دون استبدال الملفات الموجودة.
- `python scripts/toolkit.py fetch-all` لتنزيل المصادر الخارجية في مجلد مراجعة محلي، وليس تثبيتها تلقائيًا.

النسخة الحالية ليست منتجًا جاهزًا للإنتاج. لم تُثبت الأدوات الخارجية بعد. لا تضع بيانات اعتماد في المستودع العام.
