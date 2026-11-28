# راهنمای مدرس — J2-PM-03 (S140–S147)
[DRAFT] ۱۵:۱۰–۱۵:۵۰، ۲۰ نظری و ۲۰ عملی. J2-16. CloudShop بعد rollback باید ۱ Catalogue و ۳ Commandes v1.0 با دو Service ClusterIP و tunnel بسته باشد. Fluentd قبلی اگر سالم است حفظ شود. هیچ تغییر VM در طراحی.

## S140 — ۵ دقیقه
سه راهبرد را با تصویر مقایسه کن: RollingUpdate تغییر template در Deployment و جایگزینی تدریجی؛ Blue/Green دو Deployment آماده و جابه‌جایی selector/route؛ Canary همزیستی و قرار دادن بخشی از ترافیک در معرض نسخه جدید برای مشاهده. هرکدام هزینه و ریسک دارد. هیچ‌کدام تضمین قطعی zero downtime نیست. بپرس کدام حالت نسخه قبلی را آماده بازگشت نگه می‌دارد؟

## S141 — ۵ دقیقه
دو Deployment مستقل، selectorهای بدون overlap: label مشترک training.cloudshop/sequence=j2-pm-03 و color متفاوت. Service اولیه فقط blue را می‌بیند. Green Ready به معنی دریافت ترافیک نیست؛ پیش از تغییر selector، سلامت تجاری با POST ساختگی loopback بررسی می‌شود. patch selector فقط Service را تغییر می‌دهد، نه template؛ IP و UID همان. کنترلر EndpointSlice و dataplane ممکن است با تأخیر همگرا شوند؛ ارتباط قدیمی و readiness محدودیت دارند. Blue همچنان فعال ولی خارج انتخاب.

## S142 — ۵ دقیقه
Selector مشترک بدون شرط رنگ، دو blue و یک green را انتخاب می‌کند. یک‌سوم endpoint با یک‌سوم ترافیک تضمین‌شده فرق دارد. Service پارامتر weight این سناریو ندارد. مشاهده ۳۰ درخواست sequential و short connection، نه load test یا ضمانت آماری. اگر هر دو نسخه مشاهده نشوند، PARTIAL، نه تغییر تعداد برای تولید نتیجه مطلوب. برای routing وزن‌دار واقعی نیاز به ابزار مناسب و تست جداست. از دانشجو بخواه تعداد endpoint و نسبت مشاهده‌شده را جداگانه توضیح دهد.

## S143 — ۵ دقیقه
مسیر اصلی Catalogue→commandes→۳ Commandes1.0 دست‌نخورده. مسیر تمرین release-commandes با release-blue ۲ Pod نسخه1.0 و release-green ۱ Pod نسخه1.1 در همان namespace، بدون label app. Client Python با exec در Catalogue، مستقیماً POST /internal/orders روی Service موقت و محصول normalized P01 price_cents2500 quantity2؛ از کد HTTP Catalogue عبور نمی‌کند. داده persist نمی‌شود. نتیجه واقعی API آزمایشی، نه UI یا ترافیک کاربران. این جداسازی منطقی است نه NetworkPolicy. Green ظرفیت برابر با blue ندارد، فقط نمونه کم‌هزینه. Fluentd فعلی فقط glob catalogue/commandes دارد، release-* را جمع نمی‌کند، تنظیمش تغییر نمی‌کند. 

## S144 — ۵ دقیقه
Terminal B، session خصوصی mktemp -d "$HOME/release.XXXXXX"، گارد release.sh start "$SESSION" از check.sh start قبلی استفاده می‌کند (VM/kubeconfig، ۱/۳، strategy، cache دقیق tags/amd64، /info و سفارش)، نبود names/labels/EndpointSlices TP، ذخیره snapshot. cat YAML، بعد اجازه مدرس create -f. ثبت UID با get custom-columns، دو rollout status 90s. اگر creation partial، توقف، ثبت اشیای واقعی، نه retry. record بعد convergence UID سه object و IP Service در ids.json، بررسی Deployment→ReplicaSet→Pods؛ EndpointSlice متعلق Service و UID/IP مقصد. ۸ درخواست blue؛ ممکن است فقط یک blue دیده شود. 

## S145 — ۵ دقیقه
bash release.sh green "$SESSION" فقط پس از تطبیق blue و مجوز. pretest green مستقیم loopback Pod واقعی، HTTP200/5000/1.1/message/instance. در خطا patch انجام نمی‌شود. بعد relire و JSON Patch شامل test UID/resourceVersion/selector سابق و replace selector؛ atomic test برای همان Service، نه برای کل cluster. patch کامل در خروجی؛ توضیح بده چرا از merge patch برای حذف شرط رنگ استفاده نکردیم. انتظار ۳۵s برای همگرایی API با polling، هر فرمان timeout خودش دارد و سقف کل سخت نیست. بعد ۸ request مستقیم از Catalogue، بررسی مقصد/نسخه و snapshot endpoints بعد. Green ۱ endpoint، IP ثابت. اگر خطای transient بعد از patch، ثبت و STOP، نه پاک کردن خطا.

## S146 — ۵ دقیقه
bash release.sh canary "$SESSION" از green به selector مشترک، ۳ endpoint آماده با UID/IP واقعی. ۳۰ نمونه بدون retry، pause .2s و timeout socket 3s، Connection:close. count/version/instance/errors. نسبت green از پاسخ معتبر = Ngreen/(Nblue+Ngreen)، همراه تعداد کل و خطاها؛ اگر مخرج صفر نسبت تعریف نشده. marker CANARY_PARTIAL یعنی فقط یک version مشاهده شده، حتی code0؛ اگر خطا code≠0 و STOP. هیچ درصد ثابت یا zero loss تضمین نشود.

## S147 — ۵ دقیقه
bash release.sh blue "$SESSION" از canary به blue، ۸ درخواست معتبر 1.0. فقط با تأیید مدرس و UID ثبت‌شده، cleanup و عبارت SUPPRIMER RELEASE TP. حذف Service موقت، Deployment green، blue به صورت foreground؛ هر UID و label قبل حذف بررسی، عملیات غیراتمیک و VM بدون actor concurrent. نبود اسامی/label/EndpointSlice موقت و snapshot اولیه برابر، guard config و state1.0 با HTTP200/5000. اگر Pod base تغییر طبیعی داشت، دلیل را بررسی و discrepancy ثبت؛ نه ادعای unchanged. هیچ namespace، Service یا Deployment اصلی حذف نمی‌شود. session و شواهد حفظ، Fluentd دست‌نخورده. بعدی GitOps.

## جایگزین و عیب‌یابی
زمان ۲۰ دقیقه ممکن است برای دو rollout و چهار مرحله probe و cleanup کافی نباشد؛ در rehearsal واقعی اندازه بگیر و اگر لازم شد demo هدایت‌شده/زمان‌بندی اصلاح شود، نه حذف کنترل امنیتی. در هر خطا STOP و خروجی/UID نگه‌داری؛ اگر patch قبلاً رفته، mode قبلی فرض نکن. مدرس actual selector/UID/resources را می‌خواند، فقط تغییر هدفمند پس از اثبات هویت و مجوز؛ بدون reset/force یا retry nominal. اگر فقط نسخه واحد دیده شد و همه پاسخ معتبرند، توضیح PARTIAL و مسیر بازگشت می‌تواند ادامه یابد. اگر cache/guard نامعتبر، مطالعه YAML و شواهد تاریخی مشخص؛ عملی non observé. قبل GitOps base واقعی باید تأیید شود. 

[C04c] ساخت پوشه خصوصی باید موفق باشد؛ مسیر session Release در یادداشت و متغیر RELEASE_SESSION قبل از SESSION جدید GitOps محفوظ بماند. CANARY_PARTIAL حتی با exit0 یعنی مشاهده هر دو نسخه کامل نیست؛ نسبت ۳۰ نمونه وزن تضمینی یا تست ظرفیت نیست. اگر cleanup ناقص بود GitOps شروع نشود.
