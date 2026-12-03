# التفعيل العام داخل Antigravity

المسار الرسمي للمهارات العامة: `~/.gemini/config/skills` (https://antigravity.google/docs/skills).
على Windows: `$HOME\.gemini\config\skills`.

## 1. معاينة ثم تثبيت المهارات المخصصة

```powershell
python scripts/global_skills.py install --anthropic-snapshot
python scripts/global_skills.py install --anthropic-snapshot --apply
```

المعاينة لا تكتب ملفات. التنفيذ ينسخ 77 مهارة أصلية ونسخة Anthropic frontend-design إلى المسار العام إن لم تكن الأسماء موجودة. لا يستبدل مهارات المستخدم ولا يحذفها. الحالة COPIED_FOR_LOCAL_ACTIVATION تعني نسخ الملفات فقط؛ يلزم التأكد من اكتشاف Antigravity لها. إذا كان الاسم موجودًا، يتوقف عند تلك المهارة ويتركها كما هي.

## 2. إعداد قائمة المراجعة الخارجية

```powershell
python scripts/global_skills.py inventory --review-out reports/global-review.local.json
```

يفحص المجلدات المختارة من المصادر المثبتة بإصدارات Git محددة. يظهر الاسم الحقيقي من SKILL.md والتكرار والتعارض والملفات المرتبطة بالترخيص. القائمة ليست موافقة تلقائية.

داخل Antigravity، اطلب مراجعة كل مرشح حسب هذا الملف، مع فحص التراخيص الخاصة بالملف والمصدر، وتعليمات المهارة، وسكربتاتها وتبعياتها ومساراتها وأي أدوات خاصة بمضيف آخر. عيّن license وreviewer وreviewNotes وapproved_for_local_activation=true فقط بعد مراجعة ناجحة. اختر نسخة واحدة فقط عند تكرار اسم مهارة خارجية. المهارات المتعارضة مع المهارات المخصصة تحفظ في المصدر ولا تُستبدل تلقائيًا. لا تشغّل سكربتات غير مراجعة.

```powershell
python scripts/global_skills.py install --anthropic-snapshot --review-file reports/global-review.local.json
python scripts/global_skills.py install --anthropic-snapshot --review-file reports/global-review.local.json --apply
```

لا تضع ملف المراجعة المحلي أو أسرار المستخدم في Git. إذا تغير إصدار المصدر أو مساره، أعد المراجعة. ملفات المصدر باقية في vendor.

## 3. تأكد من اكتشاف المهارات

افتح مشروعًا جديدًا في Antigravity وأعد بدء المحادثة. في واجهة IDE افتح Customizations وتحقق من المهارات العامة، أو في Antigravity CLI استخدم /skills (و /skills reload إن كان مدعومًا). اطلب تشغيل frontend-master-orchestrator في مهمة واجهة صغيرة، وتحقق من اختيار المهارات حسب المهمة دون تحميل جميع المهارات. اختبر الإصدارات والإضافات الخارجية كل على حدة. هذه الخطوة لا يمكن إثباتها من CI وحده.
