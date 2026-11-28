# راهنمای مدرس — J3-PM-01
[DRAFT] ۱۳:۳۰–۱۴:۱۵، ۱۵ نظری/۳۰ عملی، J3-07. ثبت حضور در شروع. هدف: فهم معماری نصب‌شده J2 و اثبات انتقال Log جدید از دو node در صورت امکان، بدون نصب مجدد.
## S207 (۵ دقیقه)
سه node منطقی در یک VM، DaemonSet هر node eligible یک collector، Deployment receiver1 و Service ClusterIP24224. نصب J2-PM-01 قبلاً در مسیر کلاس انجام شده؛ آن را بررسی و در صورت انطباق حفظ کن. نمودار placement source فرضی است. سؤال: چرا DS، چرا Ready کافی نیست؟
## S208 (۵ دقیقه)
stdout برنامه → فایل CRI روی node → in_tail → out_forward → Service → receiver in_forward → stdout. path دو glob namespace cloudshop، نه cloudshop-gitops یا DB؛ parse none خط CRI را حفظ می‌کند، source_path شامل UID، pos_file در emptyDir، refresh5s. read_from_head false و موقعیت ثبت‌شده، معنای نبود تضمین خواندن تمام تاریخچه. خط محلی و مرکزی همان event نه trace.
## S209 (۵ دقیقه)
buffer memory 8MiB/chunk256KiB/flush1s/retry60s/drop_oldest_chunk؛ interval و timeout تضمین زمان تحویل نیست. خطر حذف در saturation/restart/rotation، pos_file با حذف Pod از دست می‌رود. no TLS/auth، namespace مرز شبکه نیست، محیط اختصاصی و داده ساختگی. نه backend durable، نه zero loss، نه failover. 
## S210 (۵ دقیقه)
حفظ SESSION/VSESSION/SSESSION/DSESSION، LSESSION تازه خصوصی و export پنج متغیر. plan گارد DaaS و db final (خواندن SQL و فایل‌های قبلی، کنترل J2 و ۵ pairs)، stateful و base unchanged؛ preflight CRI path و state شامل UID اشیا/Pods و node/restart. انتخاب Catalogue و حداکثر یک Pod روی node متفاوت، UUID یکتا؛ بدون baseline جدید یا force placement. PLAN واقعی. گارد طولانی، خطر زمان.
## S211 (۵ دقیقه)
cat manifest J2، get ds/deploy/svc/cm و pods wide؛ UID و config واقعی، سه collector/یک receiver، scopes و mount readOnly، root/nonprivileged/drop ALL، image Never. نه create/apply؛ historical ADV04a scope دیگری داشته و قابل جایگزینی نیست.
## S212 (۵ دقیقه)
پیش‌بینی GET مسیر ناموجود؛ 404 عمدی نه outage. emit recheck، تأیید EMETTRE LOGS، attempt قبل mutation، یک GET loopback هر target بدون proxy؛ HTTP_SOURCE و marker واقعی، no purchase/no external port. اگر شکست جزئی STOP نه repeat. 
## S213 (۵ دقیقه)
collect فقط read، receiver since10m/tail4000، source timestamps/since10m/tail1000، poll60s تقریبی با timeout جدا. یک line source برای marker، ۷ field JSON و timestamp UTC normalized، CRI stdout F و path UID دقیق در receiver. LOG_EVIDENCE source و central_paths؛ تعداد copies پنجره، نه latency یا trace. اگر چند source line برای یک GET STOP.
## S214 (۵ دقیقه)
دو node دارای هر دو شاهد DISTRIBUTED_LOGS_MATCH؛ یک LOCAL_LOG_ONLY_PARTIAL؛ صفر NO_MATCH_IN_WINDOW. missing window ممکن rotation/format/delay، نه اثبات loss. خطای API/guard جدا STOP. دانشجو نتیجه و دلیل محدودیت را بگوید؛ حفظ شواهد.
## S215 (۵ دقیقه)
final db gate و base/Fluentd exact state، نتیجه ذخیره‌شده را بازخوانی می‌کند نه دریافت دوباره؛ J3_PM01_RETAINED + verdict حتی partial، نه PASS کامل. ۵ session و ۵ PVC/PV (7Gi request)، DB/CloudShop/Argo/Fluentd حفظ؛ top اختیاری و زمان واقعی ثبت. بعد Prometheus.
## Plan B
اگر گارد/ظرفیت/state متفاوت، توقف و تشخیص خواندنی، baseline نساز. اگر مسیر CRI نیست، بررسی Pod/UID/Node و mount/permissions؛ نه chmod یا reapply کور. اگر marker نیست، evidence و زمان/پنجره را ثبت، بررسی config/path/collector/receiver/buffer/rotation و format، بدون GET دوباره. ADV04a historical دو node و 404 واقعی با scope GitOps است؛ صرفاً شاهد تاریخی جدا، نه نتیجه کلاس. زمان ۳۰ دقیقه و گاردهای زیاد، format واقعی، retention، oral FR و template در rehearsal بررسی شوند.

[C04d] ایمیل حضور و غیاب ۱۳، شروع ۱۳:۳۰. LSESSION خصوصی فقط بعد mktemp موفق؛ چهار مسیر قبلی محفوظ. hostPath تمام /var/log/pods را فقط خواندنی mount می‌کند، glob مرز امنیتی نیست؛ فقط VM اختصاصی و داده ساختگی. NO_MATCH_IN_WINDOW عدم شاهد در بازه است، نه اثبات loss. verdict واقعی و structure جدا؛ اگر gate ساختاری ناقص، ادامه nominal ممنوع. هیچ نصب دوم یا تغییر scope.
