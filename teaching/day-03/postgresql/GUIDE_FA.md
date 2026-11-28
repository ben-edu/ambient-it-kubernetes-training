# راهنمای مدرس — J3-AM-04 (S184–S196)
[DRAFT] ۱۰:۴۵ تا ۱۱:۵۰؛ ۲۰ نظری/۴۵ عملی؛ J3-03. هدف: اثبات physical streaming replication با داده جدید بعد از bootstrap، نه HA. وضعیت پایه J2 و ۳ PVC/PV قبلی، sessionهای واقعی حفظ.
## S184 — ۵ دقیقه
دو PostgreSQL instance در دو StatefulSet مستقل یک Replica، Primary خواندن/نوشتن، Standby خواندن در recovery؛ هرکدام Service headless و PVC جدا 2Gi روی agent-0/1 منطقی در یک VM. StatefulSet هویت و storage را مدیریت می‌کند، PostgreSQL داده را replicate می‌کند. CloudShop موجود به DB وصل نیست. دو DB مستقل خودکار replicate نمی‌شوند.
## S185 — ۵ دقیقه
pg_basebackup کپی اولیه از Primary، -X stream انتقال WAL موردنیاز حین کپی، -R standby.signal و تنظیم اتصال. بعد از bootstrap WAL (Write-Ahead Log) تغییرات را ثبت می‌کند؛ WAL sender در Primary و receiver/replay در Standby. physical replication نه کپی SQL درخواست‌ها. marker بعد از bootstrap و streaming نوشته شود تا کپی اولیه دلیل حضورش نباشد.
## S186 — ۵ دقیقه
async: COMMIT منتظر تأیید Standby نیست؛ امکان فاصله تا دریافت و replay، stale read و از دست رفتن آخرین تراکنش در صورت loss Primary. دیاگرام زمانی مفهوم است نه اندازه‌گیری. synchronous در حالت دیگر نیاز تنظیم و tradeoff، اینجا اجرا نشده. هیچ promotion/manager failover، no HA فیزیکی، replication≠backup. سؤال: خواندن بلافاصله ناموفق لزوماً خطا؟ نه؛ پس از مهلت بدون داده شاهد ناقص.
## S187 — ۵ دقیقه
سه شاهد: pg_is_in_recovery f/t؛ pg_stat_replication application_name/client_addr/state=streaming/sync_state=async و receiver streaming/host/port؛ marker جدید روی Primary و خواندن دقیق از Standby. Ready کافی نیست؛ streaming کافی برای اثبات داده نیست؛ یک marker اثبات SLA یا failover نیست.
## S188 — ۵ دقیقه
B، SESSION/VSESSION/SSESSION قبلی، DSESSION خصوصی جدید. prepare gate J2 + previous(): stateful.after و before و markerهای قبلی، retained با extra_pairs دقیق، پایه unchanged. absent namespace DB، local-path و provisioner، lock ID amd64 host و tag amd64 node؛ نه digest OCI قطعی. CIDR IPv4 واقعی agent-1 بدون overlap agent0. MemAvailable≥2GiB و free≥8GiB / و DockerRootDir حد پیشنهادی توقف، نه sizing؛ دسترسی path و helper cache در rehearsal. اگر STOP هیچ mutation. 
## S189 — ۵ دقیقه
دو manifest تاریخی hash pin؛ فایل اصلی دست‌نخورده، copies memory CIDR واقعی و Retain STS و SA token false. Primary CM init role replicator LOGIN REPLICATION و HBA SCRAM محدود PodCIDR standby؛ init روی PGDATA خالی. دو رمز تصادفی 48 hex مستقل، فقط stdin Secret stringData و UID ثبت، نه Git/arg/output؛ kubernetes Secret خودبه‌خود encryption نیست. No TLS، فقط VM اختصاصی، namespace مرز شبکه نیست؛ تصویر رسمی ممکن است قبل gosu root باشد. تأیید CREER PRIMARY پس از checks، journal attempt، namespace/Secret/CM/Service/STS create جدا، UIDها. 
## S190 — ۵ دقیقه
primary-ready ساختار و endpoint و PV/PVC Bound، node agent0، 4 couples؛ poll180s و SQL60s تقریبی، API جدا، خطر عبور زمان. SQL via kubectl exec psql -X -w -U postgres -d cloudshop -v ON_ERROR_STOP=1 -Atc: local socket، بدون نمایش رمز. version_num170012، recovery=f، wal_level replica، role login+replication، یک rule HBA SCRAM بی‌خطا (CIDR در manifest تزریق شده؛ بررسی کل pg_hba نیست). PRIMARY_READY ثبت UID.
## S191 — ۵ دقیقه
Standby initContainer bootstrap، passfile 0600 در emptyDir RAM، pg_basebackup -X stream -R staging، بررسی PG_VERSION و standby.signal سپس move؛ existing standby preserve و partial refuse. جدا volume 2Gi، agent1. Primary unchanged + capacity guard، CREER STANDBY، create svc/sts. هیچ حذف bootstrap یا PVC؛ wal_keep_size64MB و no permanent slot/archiving، low load فقط. 
## S192 — ۵ دقیقه
streaming poll240s و SQL60s indicative؛ 5 couples exact، دو PV DB جدا، Pod/owner/endpoint/name/UID/node، Primary unchanged. WAL_SENDER cloudshop-standby|IP واقعی|streaming|async، WAL_RECEIVER streaming|pg-primary.cloudshop-db.svc.cluster.local|5432، roles f/t، read_only on. DB_STREAMING فقط پس از شاهد. هیچ نمایش conninfo/passfile/env. در صورت time exceeded STOP. 
## S193 — ۵ دقیقه
write table absence، stream و prior evidence، ECRIRE PRIMARY، marker UUID ثبت پیش mutation، SQL BEGIN CREATE TABLE public.replication_probe(marker text PRIMARY KEY); INSERT; COMMIT; SELECT فقط Primary. نقش هر دستور را توضیح بده. اگر error/commit unclear نه retry، proof journal حفظ. PRIMARY_MARKER واقعی.
## S194 — ۵ دقیقه
read SELECT دو سرور، poll60s برای visibility، خطای read ممکن replay هنوز نشده یا علت دیگر، هیچ write Standby؛ marker exact و stream/structure before/after، REPLICATION_DATA_MATCH. زمان poll benchmark lag نیست. اگر marker نیست نه insert Standby و نه claim PASS.
## S195 — ۵ دقیقه
inspect read-only roles و marker. f/t و transaction_read_only on. سؤال آیا یک StatefulSet 2 replicas کافی؟ آیا failover خودکار؟ آیا ۲ node فیزیکی؟ آیا backup؟ همه نه. Bonus LSN positions sent/replay نه ثانیه؛ اندازه‌گیری نشده.
## S196 — ۵ دقیقه
final gate J2، previous marker و ۵ pairs exact، roles/stream/data، base snapshot، margin، DB_RETAINED و J3_AM04_REPLICATION_MATCH. ۵ PVC/PV (۳×1 +۲×2 =7Gi requested نه quota)، سه Pod test و دو DB، ۳ headless service storage/DB و sessionها حفظ، tunnel بسته. free/df و زمان واقعی ثبت؛ بعد observability بدون نصب ابزار جدید در صبح.
## Plan B
اگر guard/ظرفیت/cache KO: توقف و PREP مدرس؛ no blind pull. primary Pending/init: describe Pod/PVC و events و provisioner، بدون secret dump. Standby bootstrap KO: inspect status/permission/DNS/pg_hba rule و log با حذف اطلاعات محرمانه، نه chmod عمومی و delete data. اگر SQL ناموفق: role/transport/timeout و داده را جداگانه تشخیص بده، نه reset/promotion/rewrite. partial evidence حفظ؛ اگر وقت ۴۵ دقیقه کافی نیست، نتیجه تاریخی ADV02d (دو node منطقی، streaming async و marker واقعاً مشاهده‌شده) را فقط با برچسب ENV01 نشان بده. DaaS smoke قبلی stream/recovery داشت، نه اثبات داده جدید در مسیر کامل. Repetition: cache/helper/permissions, DockerRootDir, auth/CIDR/DNS, ۵ volumes, resource/temps/SQL, script oral, gates. 

[C04d] mktemp و مسیر DSESSION کنترل، ۳ session قبلی ثابت. capacity در db.py حداقل 2Gi MemAvailable و 8Gi آزاد روی / و DockerRootDir؛ آستانه احتیاطی نه اندازه VM. PodCIDR واقعی standby در کپی حافظه جایگزین می‌شود؛ SCRAM اثبات TLS نیست و namespace ایزولاسیون کامل نیست. فقط ستون‌های عمومی SQL، هرگز conninfo یا env و pgpass. داده جدید بعد از streaming و مقایسه SELECT دو سرور، اثبات replication یک تراکنش است، نه failover/backup/zero-loss. ۵ claim با مجموع ۷Gi درخواست، نه مصرف واقعی؛ gate ناقص مانع ادامه nominal.
