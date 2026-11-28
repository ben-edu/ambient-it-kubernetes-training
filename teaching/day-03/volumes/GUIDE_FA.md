# راهنمای مدرس — J3-AM-02 (S166–S175)
[DRAFT] ۹:۱۵ تا ۱۰:۰۵؛ ۱۵ نظری/۳۵ عملی. J3-01. مبنا: gate واقعی J3-AM-01، SESSION GitOps قبلی، صفر PV/PVC و local-path آماده؛ CloudShop پایه، Argo/GitOps و Fluentd مطابق وضعیت قبلی، tunnel بسته. تغییر روی VM انجام نشده.
## S166 — ۵ دقیقه
Pod→PVC درخواست با class/capacity/accessMode→PV آبجکت نماینده storage→storage واقعی. PVC و Pod namespaced و PV cluster-wide. volumeMount مسیر قابل دسترس container، binding ارتباط claim و PV. مثال 1Gi (GiB نه GB). بپرس ساخت PVC یعنی دیسک آماده؟ نه.
## S167 — ۵ دقیقه
Static PV از قبل آماده؛ dynamic provisioner بر اساس SC. local-path و WaitForFirstConsumer یعنی binding/provisioning تا اولین Pod مصرف‌کننده به تعویق می‌افتد تا توپولوژی در انتخاب node لحاظ شود. Pending قبل Pod در همین سناریو عادی، بعد Pod در صورت طولانی شدن بررسی events/placement/provisioner. nodeName تعیین نکن. 
## S168 — ۵ دقیقه
RWO read-write از یک node، نه الزام یک Pod؛ Recreate نیز تضمین مطلق single-writer نیست. local-path وابسته به node، همه سه node منطقی روی یک VM، نه HA یا replication. 1Gi درخواست و PV capacity نه quota یا reservation تضمینی. Delete خطر حذف PV/data پس از حذف PVC؛ Retain مدیریت دستی، هیچ‌کدام backup نیست. فقط یک Pod تست را حذف می‌کنیم. ADV01 historical با StatefulSet، این تجربه جدید با Deployment و بدون Service.
## S169 — ۵ دقیقه
B، SESSION واقعی قبلی، VSESSION با mktemp جدا، cat pvc.yaml. claim gate J3-AM-01/J2 و cache tag amd64 روی ۳ node، collision و zero volumes، تأیید CREER VOLUMES، kubectl create namespace cloudshop-volumes و create -f pvc.yaml، UID ذخیره فوری. poll20s indicative Pending/no PV. اگر زمان کم شد یا gate KO، STOP، نه اجرای دوباره، نه baseline جدید. 
## S170 — ۵ دقیقه
manifest Deployment volumes 1، Recreate، label اختصاصی، image Catalogue1.0 Never تنها runtime Python sleep86400، بدون HTTP/Service؛ user/group/fsGroup10001، token false، no escalation/drop ALL، readiness test -w دو مسیر، limits پیشنهادی نه اندازه‌گیری. volumes و mounts را بخوان: PVC data-volumes→/data و emptyDir→/temporaire. deploy با تأیید CREER POD VOLUMES فقط Deployment ایجاد می‌کند؛ owner chain معمول.
## S171 — ۵ دقیقه
bound poll120s indicative؛ PVC/PV Bound، claimRef UID/name/ns، class/RWO/1Gi/Delete/local/affinity، ۱ Pod Ready owner RS، mount و image، یک PV/PVC، no Service. BOUND_BEFORE قبل از write، UID ns/claim/pv/dep/rs، node، affinity، نسل و restart. get PVC/PV/pod و تفسیر واقعی. امکان permissions/helper image/timeout؛ diagnostic بدون chmod یا pull کور.
## S172 — ۵ دقیقه
write UUID unique را در session ذخیره می‌کند، پیش از نوشتن state برابر before، test ! -e برای جلوگیری از overwrite، printf > فایل در هر mount، cat خواندن هر دو و FILES_WRITE. written.json پس از اثبات. توضیح exec/--/sh -ec و redirection داخل container؛ دانشجو Python code نمی‌نویسد. عدم تکرار write اگر ناقص. 
## S173 — ۵ دقیقه
replace فقط پس از اثبات write، reread دو فایل، state برابر، تأیید SUPPRIMER + نام دقیق Pod، base و target دوباره، ثبت delete-attempt قبل delete pod نام واقعی با timeout90s؛ درخواست API15s و timeout subprocess100s جدا. check/delete اتمیک نیست، VM اختصاصی بدون actor دیگر. هیچ force/second attempt/delete PVC. زمان delete برابر downtime نیست.
## S174 — ۵ دقیقه
verify منتظر Pod جدید و stable؛ نام و UID جدید، same claim/PV name+UID، namespace/dep/rs/generation/node/affinity. فایل /data marker همان و /temporaire marker absent با read-only exec؛ نه بازنویسی. compare قبل/بعد، PERSISTENCE_FILES_MATCH فقط با شاهد کامل، BOUND_AFTER. اگر node عوض شد یا داده نیست، STOP و ثبت partial/failed؛ نه ادعای HA. 
## S175 — ۵ دقیقه
final gate J2 (فقط ساختار، نه HTTP تازه)، بررسی state/file، J3_AM02_OBJECTS_FILES_MATCH. Deployment/Pod/PVC/PV و session را حفظ کن؛ هیچ cleanup داده. در J3-AM-03 namespace جدا cloudshop-storage، guard باید اجازه همان PVC/PV شناخته‌شده را بدهد، نه دوباره شرط zero volumes. اطلاعات واقعی زمان و فضای دیسک را از TP ثبت کن. 
## Plan B
اگر PVC قبل مصرف‌کننده Pending است عادی؛ پس از Pod بررسی describe PVC/Pod, events، provisioner logs؛ اگر مشکل fsGroup یا helper image، حل هدفمند در PREP/rehearsal و ثبت، نه chmod عمومی/pull بدون بررسی. اگر create/write/delete ناقص، حالت واقعی و UID/session را حفظ کن، نه retry/reset یا delete namespace. اگر verify mismatch، شواهد را نگه دار، هیچ write اصلاحی. وضعیت پایه تغییر کرد یا زمان ۳۵ دقیقه کافی نبود، توقف mutation و بررسی مدرس؛ شواهد تاریخی ADV01 را با برچسب جدا توضیح بده. تکرار کامل DaaS و اندازه‌گیری زمان هنوز لازم است.

[C04d] mktemp باید موفق شود؛ VSESSION را از SESSION جدا و مسیر واقعی را یادداشت کن. Pending فقط در این وضعیت WaitForFirstConsumer و نبود مصرف‌کننده انتظار می‌رود. نمونه local-path بقا پس از جایگزینی Pod روی همان نود را ثابت می‌کند، نه خرابی VM/Node یا backup. 1Gi ظرفیت اعلامی است، نه quota تضمینی. حذف PVC/PV ممنوع؛ هیچ chmod یا تغییر provisioner برای رفع خطای عجولانه.
