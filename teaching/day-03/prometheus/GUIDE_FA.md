# راهنمای مدرس — J3-PM-02 (S216–S224)
[DRAFT] ۱۴:۱۵–۱۵:۰۰، ۱۵ نظری/۳۰ عملی، J3-08. هدف نصب Prometheus مستقل و اثبات جمع‌آوری واقعی سه Target، نه Grafana/metrics business. پیش‌نیاز Fluentd و DB و ۵ PVC/PV قبلی با ۵ session واقعی؛ verdict Fluentd کامل/ناقص/عدم تطبیق حفظ شود، gate ساختاری باید سالم باشد.
## S216 — ۵ دقیقه
Fluentd event؛ Prometheus در مدل pull از /metrics با HTTP/HTTPS scrape می‌کند، نمونه عددی با labels و timestamp در TSDB. سه job static: self127.0.0.1:9090، kubernetes.default.svc:443 HTTPS و CA/token SA، argocd-metrics.argocd.svc.cluster.local:8082 HTTP. interval15s/timeout10s. نه discovery خودکار و نه metrics فروشگاه/CPU container. CloudShop code /metrics ندارد. سؤال Push اجباری؟ خیر.
## S217 — ۵ دقیقه
سری زمانی metric name + label set؛ job گروه و instance address. up=1 scrape موفق، 0 شکست، absent نبود سری در query (قبل scrape/قدیمی/حذف/علت دیگر)، صفر نیست. instant query timestamp ارزیابی، نه زمان دقیق scrape؛ نمونه آخر در دسترس. Ready و up سلامت کسب‌وکار نیست، Argo up نمی‌گوید app Synced. 
## S218 — ۵ دقیقه
Counter cumulative افزایش یا reset؛ نمودار فرضی. sum(apiserver_request_total) جمع مقادیر جاری سری‌ها، نه کل درخواست‌ها از ابتدا یا فروش. rate روی counter در پنجره [1m] برآورد افزایش در ثانیه، reset را لحاظ می‌کند، ابتدا rate سپس sum. sample کم → empty. argocd_app_info gauge info با labels sync_status/health_status، rate روی آن نه. 
## S219 — ۵ دقیقه
B، export پنج session واقعی و MSESSION جدید خصوصی HOME metrics.*. prepare guard DaaS، collect.sh final شامل DB/J2، فایل‌ها و SQL read، five exact PVC/PV، verdict log قبلی حتی partial. عدم namespace/ClusterRole/Binding، pin تاریخی و manifest جدا، cache ID/amd64 host و tag amd64 node (نه digest node قطعی). db.capacity ≥2GiB و ≥8GiB disk / و DockerRootDir، قبل create ≥3GiB RAM پیشنهادی از ENV01؛ نه sizing. اگر STOP/time، هیچ mutation. 
## S220 — ۵ دقیقه
prometheus.yaml شش object از manifest تاریخی، فقط Never، namespace جدا. SA identity، ClusterRole nonResourceURLs /metrics verb get، binding به SA، نه cluster-admin/nodes proxy، حق‌های پیش‌فرض SA جدا؛ API HTTPS CA/token، بدون نمایش token. CM سه jobs، Deployment 1، SA و fsGroup/UID65534، resource request100m/192Mi limit750m/768Mi غیر benchmark؛ ClusterIP9090 HTTP بدون auth در lab ایزوله، نه production. Confirm CREER PROMETHEUS، attempt قبل create ns و ۶ object، UID journal، نه apply یا retry. 
## S221 — ۵ دقیقه
ready poll180s تقریبی، calls جدا، UIDها/CM/RBAC/replica/owner/endpoint UID/IP/image/args/resources/emptyDir، 1 Pod، Service internal، kube-root-ca.crt خودکار، صفر PVC namespace metrics. TSDB emptyDir sizeLimit1Gi، retention 6h/512MB نه سقف مطلق فوری، WAL/blocks overhead، با حذف Pod داده از دست می‌رود. ۵ PVC قبلی حفظ.
## S222 — ۵ دقیقه
targets: exec Catalogue python urllib no proxy HTTP internal FQDN Prometheus، URL encode query up، no tunnel. JSON status success vector، timestamp/value finite، دقیق ۳ job/instance مطابق config بدون duplicate و ۱. poll90s تقریبی، UP_SAMPLES. اگر absent/down/خطای API STOP؛ بررسی config/DNS/Service/RBAC و CA بدون چاپ token. هیچ claim سلامت métier.
## S223 — ۵ دقیقه
samples: sum(api total) مثبت یکتا، argocd_app_info با name cloudshop-gitops/job/instance و value1/labels Synced Healthy، poll60s؛ نمایش API_REQUESTS_TOTAL/ARGO_APP_METRIC. rate 1m query هم اجرا، vector empty قابل قبول NON OBSERVÉ، API error STOP؛ unit req/s، نه benchmark، time evaluation. 
## S224 — ۵ دقیقه
final gate قبلی و metrics check up و API/Argo دوباره، identities و margin، J3_PM02_METRICS_MATCH فقط شاهد کامل. no tunnel؛ حفظ ۶ session، Prometheus و پنج PVC/PV/7Gi requested، Fluentd و DB و Argo. OTel بلوک بعدی، Grafana بعدتر همان namespace؛ در PM04 inventory guard را دقیق برای Grafana گسترش بده بدون baseline جدید. 
## Plan B
Collision/cache/guard KO: STOP، نه install/pull/role delete. Pending/CrashLoop: describe pod و events، logs هدفمند با redaction، image/mount/permissions/requests. up absent/0: config map و Service/EndpointSlice و DNS/API TLS/SA/RBAC، Argo metrics service و target، نه افزایش کلی دسترسی یا خاموش کردن TLS verify. query empty/error: distinguish type vs no sample, poll bounded; هیچ رقم ساختگی. سابقه ADV05a: 210.040s combined apply+rollout شامل pull، 3 UP، sum 211662 و Argo labels واقعی ENV01؛ فقط با برچسب historical، نه نتیجه کلاس. DaaS smoke قبلی 3 UP با stack combined. مدت ۳۰ دقیقه، strict guards، RBAC/API/format/permissions/cache و مصرف واقعی و oral FR در rehearsal بررسی شود. 
