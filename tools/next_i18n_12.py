# -*- coding: utf-8 -*-
"""maki 1.2 homepage copy (2026-12-08): five tabs — Dig, Schedule, Timer, Mixer, My Sets.

Source: the 1.2 press release (Claude doc "maki 보도자료 — All-in-One DJ App"), headline and section titles.
Tab names and the one-line description under each chapter come from the app itself
(Localizable.strings 1.2: "Dig", nav.schedule, "Timer", nav.mixer, nav.sets, whatsnew.*), copied into
tools/app_strings_12.json so the site says exactly what the app says. Korean and English were written here;
the other 15 languages are Claude translations (not yet checked by native speakers).
No price or plan talk on the site (decision 2026-12-03).
"""
import json
import os

SLOGAN = "Dig. Play. Record. Share."

# site code -> app code
APP_CODE = {"zh-hans": "zh-Hans", "zh-hant": "zh-Hant", "pt-br": "pt-BR"}

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "app_strings_12.json"), encoding="utf-8") as fh:
    APP = json.load(fh)

V12 = {
    "ko": dict(
        title="maki — All-in-One DJ App · 디깅, 일정, 타이머, FX, 녹음 | Trail Magic",
        desc="디깅부터 공연, 믹스 업로드까지. 매장에서 판을 비추면 Discogs 가격과 음원을, 부스에서는 남은 시간과 남은 곡 수를, 셋이 끝나면 녹음을 다듬어 Mixcloud에. 다섯 탭으로 다시 짠 DJ 앱.",
        og_desc="디깅부터 공연, 믹스 업로드까지. DJ의 일을 한 앱에.",
        ld_desc="All-in-One DJ 앱. 디깅, 일정, 타이머, 믹서(FX·녹음), 내 셋(검수·마스터링·Mixcloud 업로드)을 한 앱에서.",
        h1="디깅부터 공연,<br>믹스 업로드까지.<br><em>DJ의 일을 한 앱에.</em>",
        next="다음 곡은<br><em>내 보관함에서</em>",
        dig="매장에서 판을 비추면,<br><em>가격과 음원까지</em>",
        schedule="공연과 이동을<br><em>한곳에서</em>",
        sets="녹음을 다듬어<br><em>올리기까지</em>",
    ),
    "en": dict(
        title="maki — All-in-One DJ App · digging, schedule, timer, FX, recording | Trail Magic",
        desc="From digging to the gig to the mix upload. Discogs prices and digital releases in the shop, time and tracks left in the booth, and a mastered recording on Mixcloud after the set. A DJ app in five tabs.",
        og_desc="From digging to the gig to the mix upload. A DJ's work, in one app.",
        ld_desc="An all-in-one DJ app: digging, schedule, timer, mixer (FX and recording) and your sets (check, master and upload to Mixcloud).",
        h1="From digging to the gig<br>to the mix upload.<br><em>A DJ's work, in one app.</em>",
        next="Next track,<br><em>from your own library</em>",
        dig="Snap a record in the shop,<br><em>get its price and release</em>",
        schedule="Gigs and travel,<br><em>in one place</em>",
        sets="Polish the recording,<br><em>then upload it</em>",
    ),
    "ja": dict(
        title="maki — All-in-One DJ App · ディグ、スケジュール、タイマー、FX、録音 | Trail Magic",
        desc="ディグから本番、ミックスのアップロードまで。お店で盤を撮ればDiscogsの価格とデジタル配信を、ブースでは残り時間と残りトラックを、セットのあとは録音を整えてMixcloudへ。5つのタブで組み直したDJアプリ。",
        og_desc="ディグから本番、ミックスのアップロードまで。DJの仕事を、ひとつのアプリに。",
        ld_desc="オールインワンのDJアプリ。ディグ、スケジュール、タイマー、ミキサー(FX・録音)、マイセット(チェック・マスタリング・Mixcloudへのアップロード)をひとつに。",
        h1="ディグから<wbr>本番、<br>ミックスの<wbr>アップロードまで。<br><em>DJの<wbr>仕事を、<wbr>ひとつの<wbr>アプリに。</em>",
        next="次の曲は、<br><em>自分の<wbr>ライブラリから</em>",
        dig="お店で<wbr>盤を<wbr>撮れば、<br><em>価格と<wbr>音源まで</em>",
        schedule="ライブと<wbr>移動を<br><em>ひとつの<wbr>場所で</em>",
        sets="録音を<wbr>整えて、<br><em>アップロードまで</em>",
    ),
    "zh-hans": dict(
        title="maki — All-in-One DJ App · 淘碟、日程、计时器、FX、录音 | Trail Magic",
        desc="从淘碟到演出，再到上传混音。在店里拍下唱片即可查看 Discogs 价格和数字发行，在 DJ 台上看剩余时间和剩余曲数，演出后整理录音并上传到 Mixcloud。用五个标签页重新设计的 DJ App。",
        og_desc="从淘碟到演出，再到上传混音。DJ 的工作，一个 App 搞定。",
        ld_desc="一体化 DJ App：淘碟、日程、计时器、混音台（FX 与录音）、我的 Set（检查、母带处理、上传到 Mixcloud）。",
        h1="从淘碟到演出，<br>再到上传混音。<br><em>DJ 的工作，一个 App 搞定。</em>",
        next="下一首，<br><em>从你自己的曲库里找</em>",
        dig="在店里拍下唱片，<br><em>价格和数字版一目了然</em>",
        schedule="演出和行程，<br><em>集中在一处</em>",
        sets="打磨录音，<br><em>直到上传</em>",
    ),
    "zh-hant": dict(
        title="maki — All-in-One DJ App · 挖片、行程、計時器、FX、錄音 | Trail Magic",
        desc="從挖片到演出，再到上傳混音。在店裡拍下唱片就能看 Discogs 價格和數位發行，在 DJ 台上看剩餘時間和剩餘曲數，演出後整理錄音並上傳到 Mixcloud。以五個分頁重新設計的 DJ App。",
        og_desc="從挖片到演出，再到上傳混音。DJ 的工作，一個 App 搞定。",
        ld_desc="一站式 DJ App：挖片、行程、計時器、混音器（FX 與錄音）、我的 Set（檢查、母帶處理、上傳到 Mixcloud）。",
        h1="從挖片到演出，<br>再到上傳混音。<br><em>DJ 的工作，一個 App 搞定。</em>",
        next="下一首，<br><em>從你自己的曲庫裡找</em>",
        dig="在店裡拍下唱片，<br><em>價格和數位版一目了然</em>",
        schedule="演出和行程，<br><em>集中在一處</em>",
        sets="整理錄音，<br><em>直到上傳</em>",
    ),
    "fr": dict(
        title="maki — All-in-One DJ App · digging, agenda, minuteur, FX, enregistrement | Trail Magic",
        desc="Du digging au live, jusqu'à la mise en ligne du mix. En boutique, les prix Discogs et la version numérique ; en cabine, le temps et les morceaux restants ; après le set, l'enregistrement masterisé sur Mixcloud. Une app DJ en cinq onglets.",
        og_desc="Du digging au live, jusqu'à la mise en ligne du mix. Le travail du DJ, dans une seule app.",
        ld_desc="Une app DJ tout-en-un : digging, agenda, minuteur, console (FX et enregistrement) et vos sets (vérification, mastering et mise en ligne sur Mixcloud).",
        h1="Du digging au live,<br>jusqu'au mix en ligne.<br><em>Le travail du DJ, dans une seule app.</em>",
        next="Le morceau suivant,<br><em>tiré de votre bibliothèque</em>",
        dig="Photographiez un disque,<br><em>prix et version numérique</em>",
        schedule="Dates et voyages,<br><em>au même endroit</em>",
        sets="Peaufinez l'enregistrement,<br><em>puis publiez-le</em>",
    ),
    "es": dict(
        title="maki — All-in-One DJ App · digging, agenda, temporizador, FX, grabación | Trail Magic",
        desc="Del digging al bolo, hasta subir la mezcla. En la tienda, precios de Discogs y edición digital; en la cabina, tiempo y pistas restantes; después del set, la grabación masterizada en Mixcloud. Una app para DJ en cinco pestañas.",
        og_desc="Del digging al bolo, hasta subir la mezcla. El trabajo del DJ, en una sola app.",
        ld_desc="App todo en uno para DJ: digging, agenda, temporizador, mezclador (FX y grabación) y tus sets (revisión, masterización y subida a Mixcloud).",
        h1="Del digging al bolo,<br>hasta subir la mezcla.<br><em>El trabajo del DJ, en una sola app.</em>",
        next="La siguiente pista,<br><em>de tu propia biblioteca</em>",
        dig="Fotografía un disco,<br><em>precio y edición digital</em>",
        schedule="Bolos y viajes,<br><em>en un solo lugar</em>",
        sets="Pule la grabación<br><em>y súbela</em>",
    ),
    "de": dict(
        title="maki — All-in-One DJ App · Diggen, Termine, Timer, FX, Aufnahme | Trail Magic",
        desc="Vom Diggen über den Gig bis zum Mix-Upload. Im Laden Discogs-Preise und die digitale Ausgabe, in der Booth Restzeit und verbleibende Tracks, nach dem Set die gemasterte Aufnahme auf Mixcloud. Eine DJ-App in fünf Tabs.",
        og_desc="Vom Diggen über den Gig bis zum Mix-Upload. Die Arbeit von DJs in einer App.",
        ld_desc="All-in-One-App für DJs: Diggen, Termine, Timer, Mixer (FX und Aufnahme) und deine Sets (Prüfung, Mastering und Upload zu Mixcloud).",
        h1="Vom Diggen über den Gig<br>bis zum Mix-Upload.<br><em>DJ-Arbeit in einer App.</em>",
        next="Der nächste Track,<br><em>aus deiner Bibliothek</em>",
        dig="Platte im Laden fotografieren,<br><em>Preis und Digital sehen</em>",
        schedule="Gigs und Reisen<br><em>an einem Ort</em>",
        sets="Aufnahme verfeinern<br><em>und hochladen</em>",
    ),
    "it": dict(
        title="maki — All-in-One DJ App · digging, agenda, timer, FX, registrazione | Trail Magic",
        desc="Dal digging alla serata, fino al caricamento del mix. In negozio i prezzi Discogs e la versione digitale, in consolle il tempo e i brani rimasti, dopo il set la registrazione masterizzata su Mixcloud. Un'app per DJ in cinque schede.",
        og_desc="Dal digging alla serata, fino al caricamento del mix. Il lavoro del DJ, in un'unica app.",
        ld_desc="App tutto in uno per DJ: digging, agenda, timer, mixer (FX e registrazione) e i tuoi set (controllo, mastering e caricamento su Mixcloud).",
        h1="Dal digging alla serata,<br>fino al mix online.<br><em>Il lavoro del DJ, in un'unica app.</em>",
        next="Il prossimo brano,<br><em>dalla tua libreria</em>",
        dig="Fotografa un disco,<br><em>prezzo e versione digitale</em>",
        schedule="Date e viaggi,<br><em>in un unico posto</em>",
        sets="Rifinisci la registrazione<br><em>e caricala</em>",
    ),
    "pt-br": dict(
        title="maki — All-in-One DJ App · digging, agenda, timer, FX, gravação | Trail Magic",
        desc="Do digging ao show, até subir a mixagem. Na loja, preços do Discogs e o lançamento digital; na cabine, tempo e faixas restantes; depois do set, a gravação masterizada no Mixcloud. Um app para DJ em cinco abas.",
        og_desc="Do digging ao show, até subir a mixagem. O trabalho do DJ em um só app.",
        ld_desc="App tudo em um para DJ: digging, agenda, timer, mixer (FX e gravação) e seus sets (revisão, masterização e envio ao Mixcloud).",
        h1="Do digging ao show,<br>até subir a mixagem.<br><em>O trabalho do DJ em um só app.</em>",
        next="A próxima faixa,<br><em>da sua biblioteca</em>",
        dig="Fotografe um disco na loja,<br><em>preço e versão digital</em>",
        schedule="Shows e viagens<br><em>em um só lugar</em>",
        sets="Finalize a gravação<br><em>e publique</em>",
    ),
    "nl": dict(
        title="maki — All-in-One DJ App · diggen, agenda, timer, FX, opname | Trail Magic",
        desc="Van diggen via de gig tot de mix-upload. In de winkel Discogs-prijzen en de digitale release, in de booth resterende tijd en tracks, na de set de gemasterde opname op Mixcloud. Een dj-app in vijf tabs.",
        og_desc="Van diggen via de gig tot de mix-upload. Het werk van een dj in één app.",
        ld_desc="Alles-in-één dj-app: diggen, agenda, timer, mixer (FX en opname) en je sets (controle, mastering en upload naar Mixcloud).",
        h1="Van diggen via de gig<br>tot de mix-upload.<br><em>Dj-werk in één app.</em>",
        next="De volgende track,<br><em>uit je eigen bibliotheek</em>",
        dig="Fotografeer een plaat,<br><em>zie prijs en digitale release</em>",
        schedule="Gigs en reizen<br><em>op één plek</em>",
        sets="Werk de opname bij<br><em>en upload hem</em>",
    ),
    "id": dict(
        title="maki — All-in-One DJ App · digging, jadwal, timer, FX, rekaman | Trail Magic",
        desc="Dari digging, manggung, sampai unggah mix. Di toko, harga Discogs dan rilis digital; di booth, sisa waktu dan sisa lagu; setelah set, rekaman yang sudah di-master ke Mixcloud. Aplikasi DJ dengan lima tab.",
        og_desc="Dari digging, manggung, sampai unggah mix. Pekerjaan DJ dalam satu aplikasi.",
        ld_desc="Aplikasi DJ serba ada: digging, jadwal, timer, mixer (FX dan rekaman), dan set kamu (pemeriksaan, mastering, dan unggah ke Mixcloud).",
        h1="Dari digging, manggung,<br>sampai unggah mix.<br><em>Pekerjaan DJ dalam satu aplikasi.</em>",
        next="Lagu berikutnya,<br><em>dari koleksimu sendiri</em>",
        dig="Foto piringan di toko,<br><em>lihat harga dan rilis digital</em>",
        schedule="Manggung dan perjalanan<br><em>di satu tempat</em>",
        sets="Rapikan rekaman,<br><em>lalu unggah</em>",
    ),
    "ms": dict(
        title="maki — All-in-One DJ App · digging, jadual, pemasa, FX, rakaman | Trail Magic",
        desc="Dari digging, persembahan, hingga muat naik mix. Di kedai, harga Discogs dan keluaran digital; di booth, baki masa dan baki lagu; selepas set, rakaman yang dimaster ke Mixcloud. Aplikasi DJ dengan lima tab.",
        og_desc="Dari digging, persembahan, hingga muat naik mix. Kerja DJ dalam satu aplikasi.",
        ld_desc="Aplikasi DJ semua dalam satu: digging, jadual, pemasa, mixer (FX dan rakaman) dan set anda (semakan, mastering dan muat naik ke Mixcloud).",
        h1="Dari digging, persembahan,<br>hingga muat naik mix.<br><em>Kerja DJ dalam satu aplikasi.</em>",
        next="Lagu seterusnya,<br><em>daripada koleksi anda</em>",
        dig="Ambil foto rekod di kedai,<br><em>lihat harga dan versi digital</em>",
        schedule="Persembahan dan perjalanan<br><em>di satu tempat</em>",
        sets="Kemaskan rakaman,<br><em>kemudian muat naik</em>",
    ),
    "vi": dict(
        title="maki — All-in-One DJ App · đào đĩa, lịch, hẹn giờ, FX, ghi âm | Trail Magic",
        desc="Từ đi đào đĩa, biểu diễn đến tải mix lên. Ở cửa hàng, xem giá Discogs và bản phát hành số; trong booth, thời gian và số bài còn lại; sau set, bản ghi đã master lên Mixcloud. Ứng dụng DJ với năm thẻ.",
        og_desc="Từ đi đào đĩa, biểu diễn đến tải mix lên. Công việc của DJ trong một ứng dụng.",
        ld_desc="Ứng dụng DJ tất cả trong một: đào đĩa, lịch, hẹn giờ, bàn trộn (FX và ghi âm) và các set của bạn (kiểm tra, master và tải lên Mixcloud).",
        h1="Từ đào đĩa, biểu diễn<br>đến tải mix lên.<br><em>Công việc của DJ trong một ứng dụng.</em>",
        next="Bài tiếp theo,<br><em>từ thư viện của bạn</em>",
        dig="Chụp đĩa ở cửa hàng,<br><em>xem giá và bản số</em>",
        schedule="Lịch diễn và chuyến đi<br><em>ở cùng một chỗ</em>",
        sets="Chỉnh bản ghi<br><em>rồi tải lên</em>",
    ),
    "th": dict(
        title="maki — All-in-One DJ App · ขุดแผ่น ตาราง จับเวลา FX บันทึกเสียง | Trail Magic",
        desc="ตั้งแต่ขุดแผ่น ไปเล่นโชว์ จนถึงอัปโหลดมิกซ์ ในร้านดูราคา Discogs และเวอร์ชันดิจิทัล ในบูธดูเวลาและจำนวนเพลงที่เหลือ หลังเซ็ตส่งไฟล์บันทึกที่มาสเตอร์แล้วขึ้น Mixcloud แอปดีเจในห้าแท็บ",
        og_desc="ตั้งแต่ขุดแผ่น ไปเล่นโชว์ จนถึงอัปโหลดมิกซ์ งานของดีเจในแอปเดียว",
        ld_desc="แอปดีเจครบในแอปเดียว: ขุดแผ่น ตาราง จับเวลา มิกเซอร์ (FX และบันทึกเสียง) และเซ็ตของคุณ (ตรวจ มาสเตอร์ และอัปโหลดขึ้น Mixcloud)",
        h1="ตั้งแต่ขุดแผ่น ไปเล่นโชว์<br>จนถึงอัปโหลดมิกซ์<br><em>งานของดีเจในแอปเดียว</em>",
        next="เพลงถัดไป<br><em>จากคลังเพลงของคุณเอง</em>",
        dig="ถ่ายรูปแผ่นในร้าน<br><em>ดูราคาและเวอร์ชันดิจิทัล</em>",
        schedule="งานเล่นและการเดินทาง<br><em>ในที่เดียว</em>",
        sets="เกลาไฟล์บันทึก<br><em>แล้วอัปโหลด</em>",
    ),
    "hi": dict(
        title="maki — All-in-One DJ App · डिगिंग, शेड्यूल, टाइमर, FX, रिकॉर्डिंग | Trail Magic",
        desc="डिगिंग से गिग तक, और मिक्स अपलोड करने तक। दुकान में Discogs की क़ीमतें और डिजिटल रिलीज़, बूथ में बचा समय और बचे ट्रैक, सेट के बाद मास्टर की गई रिकॉर्डिंग Mixcloud पर। पाँच टैब वाला DJ ऐप।",
        og_desc="डिगिंग से गिग तक, और मिक्स अपलोड करने तक। DJ का काम, एक ही ऐप में।",
        ld_desc="ऑल-इन-वन DJ ऐप: डिगिंग, शेड्यूल, टाइमर, मिक्सर (FX और रिकॉर्डिंग) और आपके सेट (जाँच, मास्टरिंग और Mixcloud पर अपलोड)।",
        h1="डिगिंग से गिग तक,<br>और मिक्स अपलोड तक।<br><em>DJ का काम, एक ही ऐप में।</em>",
        next="अगला ट्रैक,<br><em>आपकी अपनी लाइब्रेरी से</em>",
        dig="दुकान में रिकॉर्ड की फ़ोटो लें,<br><em>क़ीमत और डिजिटल रिलीज़ देखें</em>",
        schedule="गिग और यात्रा,<br><em>एक ही जगह</em>",
        sets="रिकॉर्डिंग निखारें,<br><em>फिर अपलोड करें</em>",
    ),
    "ar": dict(
        title="maki — All-in-One DJ App · البحث عن الأسطوانات، الجدول، المؤقّت، FX، التسجيل | Trail Magic",
        desc="من البحث عن الأسطوانات إلى الحفلة، وحتى رفع الميكس. في المتجر أسعار Discogs والإصدار الرقمي، وفي الكابينة الوقت والمقطوعات المتبقية، وبعد العرض التسجيل بعد الماسترينغ على Mixcloud. تطبيق DJ بخمس علامات تبويب.",
        og_desc="من البحث عن الأسطوانات إلى الحفلة، وحتى رفع الميكس. عمل الـDJ في تطبيق واحد.",
        ld_desc="تطبيق DJ متكامل: البحث عن الأسطوانات، الجدول، المؤقّت، وحدة المزج (المؤثرات والتسجيل) وعروضك (الفحص والماسترينغ والرفع إلى Mixcloud).",
        h1="من البحث عن الأسطوانات إلى الحفلة،<br>وحتى رفع الميكس.<br><em>عمل الـDJ في تطبيق واحد.</em>",
        next="المقطوعة التالية،<br><em>من مكتبتك أنت</em>",
        dig="صوّر الأسطوانة في المتجر،<br><em>واعرف سعرها ونسختها الرقمية</em>",
        schedule="الحفلات والسفر<br><em>في مكان واحد</em>",
        sets="حسّن التسجيل،<br><em>ثم ارفعه</em>",
    ),
}


def apply(L):
    """Fold the 1.2 copy and the app's own tab strings into a language dict (in place)."""
    v = V12[L["code"]]
    a = APP[APP_CODE.get(L["code"], L["code"])]
    L.update(title=v["title"], desc=v["desc"], og_title="maki — All-in-One DJ App", og_desc=v["og_desc"],
             ld_desc=v["ld_desc"], eyebrow=SLOGAN, h1=v["h1"], slogan=SLOGAN)
    L["v12"] = dict(v, tabs={k: a["tab_" + k] for k in ("dig", "schedule", "timer", "mixer", "sets")},
                    lines={k: a["line_" + k] for k in ("dig", "schedule", "mixer", "sets")},
                    rec_steps=a["rec_steps"])
    return L
