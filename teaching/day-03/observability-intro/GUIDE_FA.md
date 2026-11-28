# راهنمای مدرس — J3-AM-05 (S197–S206)
[DRAFT] ۱۱:۵۰–۱۲:۳۰، ۲۴ نظری و ۱۶ عملی. J3-04/05/06. هدف: فهم تفاوت monitoring و observability، سه signal و pipeline OTel، خواندن شواهد فعلی بدون نصب جدید.
## S197 — ۴ دقیقه
سناریوی فرضی CloudShop: Catalogue ممکن است Ready باشد اما POST /api/orders با خطای ارتباط/پاسخ Commandes به 503 برسد (کد catalogue.py). Monitoring تشخیص وضعیت و symptom/alert، observability امکان بررسی وضعیت داخلی از signalها؛ مکمل هم، نه تضمین علت‌یابی. سؤال Ready همه آیا موفقیت سفارش؟ خیر.
## S198 — ۴ دقیقه
Log ثبت رخداد؛ JSON واقعی http_common.py: component/version/instance/method/path/status/duration_ms. timestamp در JSON HTTP نیست، runtime/CRI اضافه می‌کند؛ duration_ms اندازه‌گیری محلی handler تا ارسال پاسخ، نه end-to-end. query string حذف می‌شود، trace_id/span_id وجود ندارد. Fluentd scope cloudshop و source_path+CRI message. GET /health 200 شاهد یک health response، نه سفارش یا تمام درخواست‌ها.
## S199 — ۴ دقیقه
Metric اندازه‌گیری عددی با زمان و زمینه؛ نمونه CPU/RAM، counter درخواست با تغییر در زمان برای rate، distribution latency در صورت instrumentation، error rate. curve مثال بدون اندازه واقعی. Metrics API kubectl top recent و محدود CPU/memory؛ Prometheus بعدازظهر series time، نه metric application خودکار. سؤال با RAM تنها نرخ خطا؟ خیر.
## S200 — ۴ دقیقه
Trace مسیر درخواست؛ span عملیات دارای زمان شروع/پایان و attribute، parent/child و trace_id مشترک با context propagation. POST /api/orders Catalogue→POST /internal/orders Commandes واقعاً مسیر کد؛ نمودار parent/child ساده و مدت‌ها فرضی، instrumented trace نیست. دو log نزدیک زمانی دلیل قطعی trace مشترک یا علت نیست. 
## S201 — ۴ دقیقه
OpenTelemetry استانداردها/API/SDK/tool برای تولید، جمع‌آوری، پردازش و export؛ تمرکز بر سه signal دوره، نه فهرست جامع. instrumentation در app، SDK تنظیمات و export، OTLP پروتکل نمونه؛ Collector receiver→processor→exporter، backend store/query، Grafana visualization. Operator controller منابع Collector/auto-instrumentation compatible را مدیریت می‌کند؛ نصب Operator یا Collector به‌تنهایی trace واقعی ایجاد نمی‌کند، backend نیست. 
## S202 — ۴ دقیقه
استراتژی Cloud Native: Pod پویا، service/version/namespace/instance context، هدف availability/errors/latency/resources، انتخاب منابع و enrichment، retention/alert، هزینه cardinality (request ID unique label metric نامناسب)، trace sampling، عدم داده واقعی/secret. امنیت دسترسی/transport در production ضروری؛ این lab محدود. PM: reuse Fluentd، Prometheus، OTel Operator، Grafana.
## S203 — ۴ دقیقه
B، چهار session واقعی و مسیر lab، bash ../postgresql/db.sh final؛ gate قبلی J2 و DB، پنج PVC/PV exact 7Gi requested، marker و فایل‌های قبلی، read-only exec/SELECT (فعالیت خواندن ممکن است signal طبیعی ایجاد کند)، نه mutation یا HTTP کسب‌وکار. اگر state/UID/capacity فرق کرد یا زمان تمام STOP، نه baseline جدید. زمان ۴ دقیقه پیشنهادی و احتمال طولانی شدن به علت calls زیاد. 
## S204 — ۴ دقیقه
observe.sh logs SESSION، guard و base snapshot، probe.sources و day-end.logging_state صرفاً read (نه verify HTTP)، current Catalogue و receiver. Source logs --timestamps --tail=100 و receiver --tail=1000. UTC timestamp normalize 9 decimals، مسیر CRI با UID دقیق، stdout F، ۷ field دقیق، GET /health 200 catalogue1.0؛ همان JSON/زمان. MATCHED_LOG یک event و تعداد کپی window، نه exactly-once/zero-loss/coverage multi-node/trace. NO_MATCH_IN_WINDOW عدم شاهد در محدوده، نه اثبات loss یا outage، ممکن rotation/format/delay باشد. STOP خطای API. 
## S205 — ۴ دقیقه
observe.sh metrics SESSION، top nodes و pods cloudshop/cloudshop-db؛ API timeouts، base unchanged. CPU mCPU: 1000m=1 logical core؛ RAM MiB؛ زمان UTC و اعداد واقعی، node percentage denominator متفاوت؛ ۳ node منطقی یک VM را جمع نکن. METRIC_QUERY_UNAVAILABLE و n/3 فقط موفقیت command، نه تعداد metrics کامل؛ اگر برخی Pod metric ندارند PARTIAL، صفر نساز. No Prometheus query/latency/error rate.
## S206 — ۴ دقیقه
جدول evidence واقعی با OBSERVÉ/PARTIEL/NON OBSERVÉ، gate، event/time/source، CPU/RAM/unit/time، Trace absent. سؤال اگر 503 hypothetical چه signal لازم؟ log مربوط به همان سفارش/metric error rate در صورت instrument/trace context؛ نه نسبت دادن علت از /health. نه test جدید؛ حفظ همه منابع و ۴ session، tunnel closed، pause 12:30–13:30. PM recheck و Fluentd existing.
## Plan B
اگر gate KO، زمان بیش از ۴ دقیقه یا state تغییر کرده، ادامه عملی بدون gate ممنوع؛ شواهد قبلی واقعی (J2/DB) را با برچسب جدا بخوان، قسمت فعلی NON OBSERVÉ/PARTIEL. اگر no match یا metrics unavailable و base سالم، ثبت دقیق محدودیت و ادامه تحلیل بدون trigger/installation/retry کور. اگر format لاگ متفاوت، مدرس با خواندن محدود و بدون اطلاعات محرمانه بررسی کند؛ هیچ fabricated JSON/timestamp. Trace فقط concept تا instrumentation/collector واقعی. Repetition: زمان gate و reads، format UTC/CRI actual, rotation، readiness logs، دسترسی Metrics API، کیفیت گفتاری FR و مدل رسمی؛ هنوز PASS فنی/آموزشی جدید نداریم.

[C04d] kubectl top از Metrics API و معمولاً metrics-server می‌خواند، نه Prometheus. داده لحظه‌ای CPU/RAM با سری زمانی و metric کسب‌وکار فرق دارد. JSON فعلی trace_id ندارد؛ هم‌زمانی دو log معادل tracing نیست. ۴ session و ۵ PVC/PV قبل ادامه حفظ؛ اگر gate DB رد شد فقط توضیح مستندی، نه اجرای مرحله mutation. ارسال émargement ۱۳ و کلاس ۱۳:۳۰.
