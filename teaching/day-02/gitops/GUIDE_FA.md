# راهنمای مدرس — J2-PM-04 (S148–S158)
[DRAFT] ۱۵:۵۰ تا ۱۶:۴۵؛ ۲۰ نظری و ۳۵ عملی. J2-17. VM اختصاصی و ایزوله، CloudShop یک Catalogue و سه Commandes v1.0 و دو ClusterIP، config اولیه، release-* حذف و تأییدشده، tunnel بسته، Fluentd حفظ در صورت سلامت. هیچ تغییر VM در طراحی.

## S148 — ۵ دقیقه
رابطه GitOps با حالت desired در Kubernetes: فایل‌های declarative در Git تاریخچه/commit/diff دارند؛ Argo CD وضعیت desired آن فایل‌ها را با cluster مقایسه می‌کند و از API برای sync استفاده می‌کند. کنترلر Kubernetes همچنان Podها را نگه می‌دارد. CI تست/build/image/publish و به‌روزرسانی manifest می‌تواند انجام دهد؛ Argo CD build engine نیست. بپرس تغییر دستی deployment چه زمانی در Git ثبت می‌شود؟ لزوماً هیچ‌وقت.

## S149 — ۵ دقیقه
repo-server فایل‌های Git را می‌خواند و manifests را آماده می‌کند؛ application-controller state واقعی را مقایسه و sync را مدیریت می‌کند؛ server رابط API/UI؛ Redis/cache، Dex/auth، AppSet و notifications نقش‌های جانبی. Application یک CRD/CR است و repoURL/path/targetRevision/destination/project/syncPolicy را دارد. AppProject محدودیت repo/destination/types، نه جداسازی امنیتی چندمستاجری. نصب Argo RBAC سطح cluster دارد؛ فقط VM اختصاصی. بپرس controller Pod چه کسی است؟ Deployment/RS controllers Kubernetes.

## S150 — ۵ دقیقه
Synced/OutOfSync تطبیق تعریف Git با live state؛ Healthy وضعیت سلامت منابع بر اساس قواعد Argo، نه صحت business. مثال Git replicas2، spec live1 و یک Pod Ready: می‌تواند OutOfSync Healthy باشد. Auto-sync هنگام تفاوت، selfHeal اصلاح drift حتی همان SHA، prune حذف منابع خارج Git (در lab false). هماهنگی asynchronous، تضمین زمان یا zero downtime نیست.

## S151 — ۵ دقیقه
دو commit واقعی public demo: R1 70d6dfd50ce2437d1be3be759346b0ee83a65740 و R2 fa39c7a08d0a5ac2ea51ff85a2d1a85650e31241، فقط replicas1→2، نه image1.0→1.1. دو blob و tree با connector تأیید شدند. branch tracking یعنی تشخیص commit جدید؛ این TP انتخاب دو SHA ثابت موجود و auto-sync است، نه push جدید. ADV-03d شاهد تاریخی push واقعی و auto-sync روی ENV01، توضیح جدا. تصمیم محدود به read-only و بدون token/key/password، عدم تداخل با repo یا VM دیگر؛ اگر الزام push عملی باشد، سناریوی per-VM مجزا در consolidation بررسی شود. namespace cloudshop-gitops جدا اما نه isolation network. FQDN Service برای تمایز از cloudshop.

## S152 — ۵ دقیقه
B، export kubeconfig، cd به classroom، SESSION با mktemp خصوصی. gitops.sh start از گارد قبلی و absence release استفاده می‌کند، names argocd/cloudshop-gitops و collision CRD/ClusterRole/Binding را می‌سنجد؛ SHA256 manifest رسمی Argo3.6.3 و ID host lock/amd64 و tag/platform در node stores. PREP بعد J1 import شده باشد. clone public HTTPS بدون checkout و credential helper؛ verify دو blob و فقط path workloads/commandes.yaml. diff واقعی. نسخه local از manifest با Never، original بدون تغییر، baseline snapshot. اگر collision/cache/clone مشکل، STOP. MANIFEST متغیر مسیر فایل.

## S153 — ۵ دقیقه
بعد تأیید مدرس create namespace argocd و apply --server-side -n argocd -f "$MANIFEST" (بدون force). مفهوم SSA field management در API. CRD، cluster RBAC، resources namespaced؛ هیچ port یا secret admin خوانده نشود. rollout status statefulset controller، wait deployments Available، get pods/svc و mode ready (۷ Pod آماده و Services ClusterIP). ADV-03a historical نصب 161.231s، نه زمان این lab. اگر زمان کم شد کنترل را حذف نکن؛ زمان واقعی یادداشت و ادامه پس از بررسی. هیچ force یا نصب دوباره کور.

## S154 — ۵ دقیقه
cat application.yaml و خواندن project/source/path/targetRevision/destination/syncPolicy. AppProject فقط public HTTPS repo، in-cluster cloudshop-gitops، Deployment و Service، whitelist cluster خالی. Application همان project، R1 full SHA، auto sync/selfHeal true/prune false. create namespace مقصد و create -f؛ هیچ kubectl apply workload. اگر partial توقف و UID را نگه دار.

## S155 — ۵ دقیقه
initial انتظار SHA کامل R1 + Synced Healthy، دقیقاً Deployment/Service، ۱ replica/Ready/Endpoint و owner chain و image v1.0، UID Application/Deployment/Service و IP ثبت. POST client Python exec در Catalogue، مقصد FQDN commandes.cloudshop-gitops.svc.cluster.local:8080/internal/orders، P01 normalized 2500×2، HTTP200/5000/message1.0/instance متعلق به Pod. نه UI یا code HTTP Catalogue، نه persist، فقط یک نمونه در هر کنترل. baseline CloudShop compare، BASE_UNCHANGED. اگر wait یا قرارداد KO، STOP.

## S156 — ۵ دقیقه
advance کنترل state R1 و UID، JSON Patch test UID/RV/old targetRevision و replace تنها field به R2؛ atomic روی یک object نه کل cluster. Conflict = STOP. انتظار auto-sync نه scale/apply دستی، same UID/IP و 2 Ready/2 endpoints، HTTP200. زمان واقعی B قبل/بعد، نه latency push. ممکن است OutOfSync گذرا دیده نشود، ادعای ساختگی نکن.

## S157 — ۵ دقیقه
drift فقط روی Deployment commandes در cloudshop-gitops، state R2 و UID، patch test UID/RV/spec replicas2 و replace1. DRIFT_ACCEPTED پاسخ spec1؛ Git SHA R2 باقی. انتظار بدون mutation بعدی تا spec2/status Ready2/endpoints2/order و UID همان. ممکن است Pod حذف نشود یا OutOfSync دیده نشود؛ اثبات spec تغییر و بازگشت کافی برای drift control در محیط exclusive. اگر selfHeal fail، هیچ scale برای جعل نتیجه، diagnostic و corrective action جدا با اجازه مدرس و ثبت. 

## S158 — ۵ دقیقه
final mode R2 + snapshot base دقیق + guard config و state1.0. get pods argocd و gitops، logging وضعیت مشاهده شود. حفظ Argo/GitOps برای J3 metrics و logs احتمالی. Fluentd فعلی glob namespace cloudshop است، GitOps را جمع نمی‌کند، scope فقط در J3 با طراحی/تأیید اضافه شود. حفظ session و شواهد، no delete/reset. پایان روز دوم در بخش بعدی.
## برنامه جایگزین
۳۵ دقیقه عملی شامل clone/guard، نصب Argo، چند wait 180s (indicative نه سقف کل)، selfHeal و HTTP است؛ احتمال فشار زمانی در S153/155/156/157. در rehearsal واقعی زمان/مصرف را بسنج، اگر لازم است مدل نصب guided/PREP و تقسیم زمان را بعد از توافق اصلاح کن، نه حذف کنترل‌ها. اگر network/git public fail قبل از نصب، مطالعه manifest local و شواهد تاریخی با برچسب، نه ادعای اجرای GitOps. اگر install partial، read-only describe/events/rollouts، کوئی mutation یا reset خودکار. اگر auto-sync یا selfHeal fail، read status/history/condition/controller/repo logs بدون secret، verify SHA و actual target، تشخیص و اصلاح هدفمند فقط با اجازه. اگر base تغییر کرده یا وضعیت مشکوک است، هیچ mutation بعدی. قبل J3 بررسی state واقعی، نه فرض خروجی مطابق انتظار. 

[C04c] SESSION GitOps با RELEASE_SESSION فرق دارد؛ مسیر دقیق را یادداشت کن و اگر mktemp/clone/garde شکست خورد، هیچ apply. اسم argocd-offline.yaml فقط به ایمیج Never اشاره دارد؛ repo-server هنوز به HTTPS Git نیاز دارد. وجود cache host به معنای cache node یا Git offline نیست. AppProject مرز کامل امنیتی نیست و نصب CRD/RBAC در سطح کلاستر است. ۲ انتظار ۱۸۰ ثانیه‌ای می‌تواند از ۵ دقیقه عبور کند. شاهد push واقعی تاریخی را جدا بگو؛ هیچ write به GitHub در CLASS. در پایان SESSION و baseline اصلی، state R2 و Fluentd ساختاری لازم برای J3.
