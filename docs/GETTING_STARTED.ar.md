# البدء السريع

1. استنسخ المشروع مع المستودعات الفرعية.
2. نفذ `python scripts/bootstrap.py --upstream --libraries` لتنزيل المصادر والحزم في بيئاتها المنفصلة.
3. نفذ `python scripts/bootstrap.py --target /path/to/your-project` لنقل 77 مهارة أصلية ومهارة Anthropic الأصلية إلى مشروعك دون استبدال الملفات الموجودة.
4. شغّل `python scripts/activate_vendor.py list` لمراجعة المهارات الخارجية المتاحة، ثم ثبت ما تمت مراجعة ترخيصه وتعليماته وفق docs/UPSTREAM_REVIEW.md.
5. ابدأ المحادثة داخل Antigravity بطلب استخدام frontend-master-orchestrator. لا تطلب تحميل جميع المهارات في السياق دفعة واحدة.
6. راجع `config/mcp/antigravity.example.json` وفعّل فقط الخوادم التي تحتاجها بعد ضبط إصداراتها والمصادقة المحلية.
7. اعرض الواجهات التجريبية باستخدام `python scripts/toolkit.py serve` أو شغّل تطبيق React مستقل من `packages/ui` بعد التثبيت.

التحقق من GitHub Actions يثبت نتائج الاختبارات المحددة، وليس اعتمادًا شاملًا لجودة التصميم أو إمكانية الوصول أو جاهزية الإنتاج.
