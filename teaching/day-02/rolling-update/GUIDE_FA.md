# راهنمای مدرس — J2-PM-02 (S128–S139)
[DRAFT] ۱۴:۱۰ تا ۱۵:۱۰؛ ۱۵ نظری + ۴۵ عملی. J2-13/14/15. VM اختصاصی و ایزوله، CloudShop یک Catalogue و سه Commandes v1.0 و دو ClusterIP، Fluentd حفظ شده اگر سالم باشد، tunnel A بسته. هیچ اجرای VM در طراحی.

## S128 — ۵ دقیقه
منبع واقعی orders_logic.py: برای VERSION=1.1 فقط عبارت « — Merci pour votre commande» اضافه می‌شود؛ P01 دو عدد، ۵۰۰۰ centimes، همان JSON و API. version از فایل VERSION ساخته‌شده با ARG APP_VERSION در Dockerfile است، نه env زمان اجرا. Catalogue 1.0 بدون تغییر. CS-05a/b تاریخی Docker نسخه داخلی و POST200/5000/1.1/message و UI را ثابت کرد؛ نه Rolling Update K8s. سؤال هدف تغییر: Deployment Commandes و image کانتینر commandes، نه Service/Pod/RS تحت مدیریت.

## S129 — ۵ دقیقه
RollingUpdate کنترلر Deployment به‌تدریج RS قدیم/جدید را scale می‌کند. مقادیر default 25%: maxSurge گرد بالا ۱، maxUnavailable گرد پایین ۰ برای ۳ replica. در حالت معمول ۳ available هدف و تا ۴ Pod غیر terminating، Podهای terminating می‌توانند مصرف را بیشتر کنند. readiness /health فقط سلامت محدود است. maxUnavailable=0 تضمین zero downtime نیست؛ ظرفیت، scheduling، endpoint updates، رفتار برنامه و شبکه اثر دارند. Recreate در برابر RollingUpdate، توضیح کوتاه. طرح وسط نمونه است نه ترتیب قطعی یا traffic weighting.

## S130 — ۵ دقیقه
revision در اثر تغییر Pod template، نه scale ساده. RS historyLimit سابقه را محدود می‌کند. نسخه 1.0 الزاماً revision=1 نیست. rollback template قبلی را به spec برمی‌گرداند و rollout جدید ایجاد می‌کند؛ RS قدیمی ممکن است reuse شود ولی Pod UID قبلی برنمی‌گردد؛ revision ممکن است افزایش یابد. داده، ConfigMap خارجی، Service یا cluster restore نمی‌شود. به سازگاری migration/API و cache توجه بده. در این lab داده دائمی نداریم.

## S131 — ۵ دقیقه
B در rolling-update، kubeconfig اختصاصی. check.sh start: guard DaaS/config، snapshot، نبود سه کنترلر/label موقت و listener18083، هر دو tag در ctr سه node/amd64، state 1.0. state از snapshot قبلی با تغییر EXPECTED_IMAGES فقط در حافظه استفاده می‌کند، نه فایل اصلی. exact 4 Pod، strategy default، template image Never و revision فعال، /info مستقیم هر Pod و سفارش P01×2 از Catalogue با HTTP/message/version/instance. STATE و REVISION را ذخیره کن. وضعیت Fluentd و UID قبلی را بررسی دستی؛ بدون تغییر. اگر logging فقط مشکل دارد، نتیجه جدا و تصمیم صریح مدرس برای ادامه محدود؛ اگر CloudShop/guard نامعتبر است STOP.

## S132 — ۵ دقیقه
get deploy/rs و rollout history؛ annotation deployment.kubernetes.io/revision مقدار واقعی. read -r REV در B، عدد واقعی، مقایسه history --revision و UID RS فعال؛ read فقط متغیر shell، -r escape را تفسیر نمی‌کند. IMAGE=docker.io/library/cloudshop-commandes:1.1 متغیر shell، هیچ تغییر API. B را نگه دار. قبل از update هیچ apply YAML اولیه (replicas 1).

## S133 — ۵ دقیقه
C جدا، export kubeconfig، cd. LOGDIR با mktemp -d در HOME خصوصی و set -o pipefail؛ tee هم نمایش هم ذخیره، exit pipeline اگر script شکست بخورد. ۹۰ ثانیه نمونه‌گیری sequential در Catalogue از API local که به Service Commandes می‌رود؛ pause .5s بعد از هر درخواست، timeout socket 3s، بدون retry. utc start/end, duration_ms, status, version, instance, error. داده فقط ساختگی. مهم: شروع واقعی C در انتهای اسلاید و بلافاصله قبل set image؛ تا اولین پاسخ معتبر 1.0 صبر، سپس B فوراً. اگر C تمام شد یا baseline خطا دارد، mutation نکن. B/C کنار هم، یک جریان فقط.

## S134 — ۵ دقیقه
date -u +%FT%TZ زمان قبل/بعد؛ kubectl set image deploy/commandes commandes="$IMAGE" -n cloudshop فقط image همان container؛ guard را تازه بررسی، هیچ GitOps/actor همزمان. get rs/pods، rollout status --timeout=120s. اگر mix خیلی سریع بود، عدم مشاهده ثبت شود. فاصله تاریخ‌ها شامل فرمان‌های مشاهده و انتظار، downtime نیست. timeout خطا: stop، حفظ outputs، inspect events؛ rollback فقط پس از diagnosis. 

## S135 — ۵ دقیقه
state 1.1: سه Pod version1.1 و یک Catalogue1.0، HTTP200/5000/message جدید و instance در list، state اول و آخر همان کنترل. UID Deployment Commandes همان، generation تغییر، RS فعال تغییر template و شاید reuse، Podهای Commandes جدید؛ Catalogue UID/generation/Pod و دو Service UID/IP ثابت انتظار. دستی compare. C TRAFFIC_END و code، تعداد/versions/errors؛ اگر صفر error فقط نمونه‌های مشاهده‌شده، نه تضمین uptime. اگر پنجره همه transition را نپوشاند، coverage partial و زمان را ثبت کن. 

## S136 — ۵ دقیقه
check.sh logs 1.1 پس از state پایدار، 10s انتظار tail، Pod Commandes واقعی، GET404 عمدی marker یکتا، poll receiver 60s، تطبیق source_path با UID و CRI stdout F و JSON app version1.1/path/status/component/instance. فقط یک رویداد جدید، نه تست دو نود یا تضمین جمع‌آوری پیوسته. 404 عمدی را با error sample سفارش اشتباه نگیر. اگر log غایب، diagnostic، ثبت جدا و اجازه صریح مدرس برای برگشت کنترل‌شده؛ نه rerun blind.

## S137 — ۵ دقیقه
echo/printf REV، history --revision، bash check.sh undo "$REV" فقط کنترل خواندنی/سفارش ساختگی است نه undo. state 1.1 + RS مالک Deployment با annotation revision یکتا، image1.0، template در غیر image یکسان (hash خودکار حذف برای مقایسه)، replicas0. UNDO_TARGET UID را با RS اولیه مقایسه دستی؛ اگر mismatch STOP. کنترل اتمیک نیست، actor concurrent ممنوع. در پایان اسلاید C دوباره traffic.sh با فایل دیگر، اولین نمونه 1.1 سپس B. 

## S138 — ۵ دقیقه
date، rollout undo deploy/commandes --to-revision="$REV" -n cloudshop، get/status/history. template نسخه 1.0 برمی‌گردد، UID Deployment و Service ثابت انتظار، RS ممکن reuse، Pod جدید؛ revision جدید ممکن است. هیچ undo بدون تعیین revision یا delete. C پایان و خطاها حفظ؛ اگر timeout یا error، اصلاح بدون شواهد انجام نده.

## S139 — ۵ دقیقه
state 1.0 + guard configuration و اگر logging سالم logs 1.0. compare baseline و final: ۱/۳، دو ClusterIP، default Catalogue، POST200/5000/message original، ورژن 1.0، identity. بررسی دو جریان و coverage؛ گزارش state، contract، sampling و logs مستقل. Fluentd و RS history حفظ، هیچ reset. برای blue/green/canary base سالم. در صورت کمبود زمان یا log failure، ثبت PARTIAL و diagnostic؛ rollback امن ممکن است بیش از زمان بگیرد، زمان را در تمرین واقعی اصلاح کن.

## طرح جایگزین
اگر cache/guard/strategy نامعتبر یا target revision نامطمئن، هیچ mutation. مطالعه YAML و code و history در مقصد تاییدشده، شواهد Docker با برچسب. اگر update ناقص، روی Deployment واقعی و RS شناخته‌شده diagnosis (describe, logs, events, image)؛ فقط مدرس بعد از بررسی UID/template قبلی و اجازه می‌تواند undo مشخص یا set image1.0 را به عنوان recovery محدود انجام دهد؛ نه اجرای کور guard nominal که state1.1 را لازم دارد. اگر identity یا template نامعلوم هیچ تغییر. بعد از هر recovery state1.0 و guard و business، باقی‌مانده خطا ثبت. هیچ تغییر firewall, taint, policy, namespace، image cache یا داده. ۴۵ دقیقه عملی شامل دو پنجره و waits و logs نیازمند اندازه‌گیری؛ قالب رسمی، اجرای DaaS و oral باز.

[C04c] اگر mktemp خطا داد، توقف؛ tee نباید به مسیر ناخواسته /update.log بنویسد. پیش از شروع C مقصد و UID و state در B بررسی شود، بعد از شروع نمونه‌گیری زمان صرف گارد طولانی نکن. ۹۰ ثانیه نمونه‌گیری و timeout rollout ۱۲۰ ثانیه یک بازه کامل را تضمین نمی‌کنند. بازه زمانی و خطا و پایان نمونه‌ها را جدا ثبت کن. نبود ساختار Fluentd مانع gate روز سوم است؛ حتی rollback صحیح این شرط را حل نمی‌کند.
