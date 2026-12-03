# -*- coding: utf-8 -*-
"""Copy for the maki 1.1 homepage (Soft theme). One dict per language.

Keep text short: the app screens explain the features (decision 2026-12-03).
Inline HTML is allowed in values that end up in markup (<em>, <br>, <a>, <small>).
Images: L["img"] picks the screenshot set: ko for Korean, en (English app screens) for every other language.
Other languages: names, eyebrow, h1, form messages, consent and footer labels are the approved lines from the
live 1.0.5 site (tools/home_i18n.py there); the rest was written for 1.1 on 2026-12-03.
"""

LANGS = []

# ───────────────────────── 한국어
LANGS.append(dict(
    code="ko", path="/", html_lang="ko", hreflang="ko", og_locale="ko_KR", currency="KRW",
    name="한국어", short="KO", lang_label="언어", img="ko",
    title="maki — 라이브 세트 내비게이터 · DJ 타이머, FX, 녹음 | Trail Magic",
    desc="타이머, 녹음기, 이펙터를 들고 다니지 않아도 돼요. 남은 시간과 남은 곡 수, 타임테이블, FX, 녹음을 iPhone 하나로.",
    og_title="maki — 라이브 세트 내비게이터",
    og_desc="타이머, 녹음기, 이펙터를 들고 다니지 않아도 돼요.",
    ld_desc="라이브 세트 내비게이터. 남은 시간과 남은 곡 수, 타임테이블, FX, 녹음, 셋 기록을 한 앱에서.",
    skip="본문으로 건너뛰기", home_aria="maki 홈", nav_aria="주요 메뉴",
    nav=[("#features", "기능"), ("#mixer", "믹서"), ("#news", "소식")],
    get="받기",

    # hero
    eyebrow="라이브 세트 내비게이터",
    h1="타이머, 녹음기, 이펙터,<br><em>들고 다니지 않아도 돼요.</em>",
    cta_store="App Store에서 받기", cta_news="출시 소식 받기",
    dial=dict(aria="maki 타이머 화면: 남은 시간 57분 50초, 약 15곡 남음",
              capsule="약 {n}곡 남음", set="120분 셋", mixer="Xone:96"),

    # numbers strip
    facts_aria="maki가 보여주는 숫자",
    facts=[("57:50", "남은 시간"), ("<small>약</small>15<small>곡 남음</small>", "내 페이스로 계산"),
           ("+02:10", "예정을 넘긴 시간"), ("23:30", "내 차례")],

    # screens (title + app screen only). No price or plan talk anywhere on the site (decision 2026-12-03).
    # frames=N: the card cycles through {img}-{key}-1..N.webp instead of one {img}-{key}.webp.
    features_aria="기능",
    f=[
        dict(key="timer", h3="남은 시간,<br><em>남은 곡 수까지</em>",
             alt="maki 타이머: 남은 시간 57:50, 약 15곡 남음"),
        dict(key="over", h3="셋이 길어져도,<br><em>넘긴 시간까지</em>",
             alt="예정을 넘긴 타이머: +02:10, 마지막 곡"),
        dict(key="timetable", h3="타임테이블에 맞춰<br><em>바뀌는 시간</em>",
             alt="maki 타임테이블: 내 차례 23:30–01:00, 이 슬롯으로 셋 시작"),
        dict(key="fx", frames=6, h3="이펙터 없이,<br><em>폰 하나로 FX</em>",
             alt="maki FX: DELAY, REVERB, FLANGER, FILTER, CRUSH, ROLL 화면이 차례로 바뀜"),
        dict(key="rec", h3="녹음기 없이,<br><em>폰 하나로 녹음</em>",
             alt="maki 녹음: 00:06:57, 실시간 파형과 입력 레벨"),
        dict(key="history", h3="오늘 셋을<br><em>그대로 다시 보기</em>",
             alt="maki 기록: 12월 2일 셋, 타임라인"),
    ],
    devices=["iPhone", "iPad", "iPhone Duo", "잠금화면", "Apple Watch"],

    # mixers
    mix_h2="믹서에 꽂으면<br><em>이펙터이자 녹음기</em>",
    mixers=[("Allen &amp; Heath Xone:96", "바로 연결"), ("Pioneer DJ DJM 시리즈", "설정 후 사용")],

    # newsletter
    news_h2="출시 소식을 <em>먼저</em>",
    msgs={"ok": "구독됐어요. 새 소식이 생기면 메일로 알려드릴게요.", "exists": "이미 구독 중인 이메일이에요.",
          "invalid": "이메일 주소를 다시 확인해 주세요.", "consent": "소식 수신에 동의해야 구독할 수 있어요.",
          "error": "지금은 구독할 수 없어요. 잠시 후 다시 시도하거나 admin@trailmagic.co.kr로 알려주세요."},
    hp="웹사이트", email_label="이메일", placeholder="이메일 주소", submit="소식 받기",
    consent="만 14세 이상이며, maki 소식을 이메일로 받는 데 동의해요. <a href=\"{privacy}#newsletter\">개인정보 처리방침</a> · 언제든 해지할 수 있어요.",

    # footer
    foot_aria="사이트 정보", foot_support="지원", foot_privacy="개인정보 처리방침",
    slogan="maki. Your live set navigator.",
    legal="© 2026 Trail Magic · 이민규. Allen &amp; Heath와 Xone, Pioneer DJ와 DJM은 각 소유자의 상표이며, maki는 이들 회사와 제휴 관계가 없습니다. App Store, iPhone, iPad, Apple Watch는 Apple Inc.의 상표입니다.",
))

# ───────────────────────── English
LANGS.append(dict(
    code='en', path='/en/', html_lang='en', hreflang='en', og_locale='en_US', currency='USD',
    name='English', short='EN', lang_label='Language', img="en",
    title='maki — Your live set navigator · DJ timer, FX & recorder | Trail Magic',
    desc='No timer, recorder or FX unit to carry. Time left, tracks left, timetable, FX and recording, all on your iPhone.',
    og_title='maki — Your live set navigator',
    og_desc='No timer, recorder or FX unit to carry.',
    ld_desc='Your live set navigator: time left, tracks left, timetable, FX, recording and set history in one app.',
    skip='Skip to content', home_aria='maki home', nav_aria='Main',
    nav=[("#features", 'Features'), ("#mixer", 'Mixers'), ("#news", 'News')],
    get='Get',

    eyebrow='Your live set navigator',
    h1='No timer, recorder<br>or FX unit <em>to carry.</em>',
    cta_store='Download on the App Store', cta_news='Get release news',
    dial=dict(aria='maki timer: 57:50 left, about 15 tracks left',
              capsule='About {n} tracks left', set='120-min set', mixer="Xone:96"),

    facts_aria='The numbers maki shows',
    facts=[('57:50', 'Time left'), ('<small>about</small>15<small>tracks left</small>', 'At your pace'), ('+02:10', 'Over your set time'), ('23:30', 'Your slot')],

    features_aria='Features',
    f=[
        dict(key='timer', h3='Time left,<br><em>and tracks left</em>',
             alt='maki timer: 57:50 left, about 15 tracks left'),
        dict(key='over', h3='Set running long?<br><em>See the overtime</em>',
             alt='Timer past the set time: +02:10, last track'),
        dict(key='timetable', h3='Set times that<br><em>follow the timetable</em>',
             alt='maki timetable: my slot 23:30–01:00, start my set from this slot'),
        dict(key='fx', frames=6, h3='FX,<br><em>without the FX unit</em>',
             alt='maki FX: the DELAY, REVERB, FLANGER, FILTER, CRUSH and ROLL screens in turn'),
        dict(key='rec', h3='Recording,<br><em>without the recorder</em>',
             alt='maki recording: 00:06:57, live waveform and input level'),
        dict(key='history', h3="Look back at<br><em>tonight's set</em>",
             alt='maki history: the Dec 2 set and its timeline'),
    ],
    devices=["iPhone", "iPad", "iPhone Duo", 'Lock Screen', "Apple Watch"],

    mix_h2='Plug into your mixer,<br><em>get FX and a recorder</em>',
    mixers=[("Allen &amp; Heath Xone:96", 'Plug and play'), ('Pioneer DJ DJM series', 'Works after setup')],

    news_h2='Hear about releases <em>first</em>',
    msgs={'ok': 'You are subscribed. We will email you when there is news.', 'exists': 'This email is already subscribed.', 'invalid': 'Please check your email address.', 'consent': 'Please agree to receive emails to subscribe.', 'error': 'We could not subscribe you right now. Please try again later or email admin@trailmagic.co.kr.'},
    hp='Website', email_label='Email', placeholder='Email address', submit='Subscribe',
    consent='I am 16 or older and agree to receive maki update emails. What we collect and how long we keep it is in the <a href="{privacy}#newsletter">Privacy Policy</a>. You can unsubscribe at any time.',

    foot_aria='Footer', foot_support='Support', foot_privacy='Privacy Policy',
    slogan="maki. Your live set navigator.",
    legal='© 2026 Trail Magic · Minkyu Lee. Allen &amp; Heath, Xone, Pioneer DJ and DJM are trademarks of their respective owners; maki is not affiliated with these companies. App Store, iPhone, iPad and Apple Watch are trademarks of Apple Inc.',
))

# ───────────────────────── 日本語
LANGS.append(dict(
    code='ja', path='/ja/', html_lang='ja', hreflang='ja', og_locale='ja_JP', currency='JPY',
    name='日本語', short='JA', lang_label='言語', img="en",
    title='maki — ライブセット・ナビゲーター · DJタイマー、FX、録音 | Trail Magic',
    desc='タイマー、レコーダー、エフェクターはもう持ち歩かなくていい。残り時間と残りトラック、タイムテーブル、FX、録音をiPhoneひとつで。',
    og_title='maki — ライブセット・ナビゲーター',
    og_desc='タイマー、レコーダー、エフェクター。もう持ち歩かなくていい。',
    ld_desc='ライブセット・ナビゲーター。残り時間と残りトラック、タイムテーブル、FX、録音、セットの記録をひとつのアプリで。',
    skip='本文へスキップ', home_aria='maki ホーム', nav_aria='メインメニュー',
    nav=[("#features", '機能'), ("#mixer", 'ミキサー'), ("#news", 'お知らせ')],
    get='入手',

    eyebrow='ライブセット・ナビゲーター',
    h1='タイマー、レコーダー、<br>エフェクター。<br><em>もう<wbr>持ち歩かなくて<wbr>いい。</em>',
    cta_store='App Storeでダウンロード', cta_news='リリース情報を受け取る',
    dial=dict(aria='makiのタイマー画面：残り57分50秒、残り約15トラック',
              capsule='残り約{n}トラック', set='120分セット', mixer="Xone:96"),

    facts_aria='makiが表示する数字',
    facts=[('57:50', '残り時間'), ('<small>残り約</small>15<small>トラック</small>', '自分のペースで計算'), ('+02:10', '予定を超えた時間'), ('23:30', '自分の出番')],

    features_aria='機能',
    f=[
        dict(key='timer', h3='残り時間と、<br><em>残りトラックまで</em>',
             alt='makiのタイマー：残り57:50、残り約15トラック'),
        dict(key='over', h3='セットが延びても、<br><em>超えた時間まで</em>',
             alt='予定を超えたタイマー：+02:10、ラストトラック'),
        dict(key='timetable', h3='タイムテーブルに<br><em>合わせて変わる時間</em>',
             alt='makiのタイムテーブル：自分の出番 23:30–01:00、この枠からセット開始'),
        dict(key='fx', frames=6, h3='エフェクターなしで、<br><em>スマホひとつでFX</em>',
             alt='maki FX：DELAY、REVERB、FLANGER、FILTER、CRUSH、ROLLの画面が順に切り替わる'),
        dict(key='rec', h3='レコーダーなしで、<br><em>スマホひとつで録音</em>',
             alt='makiの録音：00:06:57、リアルタイム波形と入力レベル'),
        dict(key='history', h3='今夜のセットを<br><em>そのまま振り返る</em>',
             alt='makiの記録：12月2日のセットとタイムライン'),
    ],
    devices=["iPhone", "iPad", "iPhone Duo", 'ロック画面', "Apple Watch"],

    mix_h2='ミキサーにつなげば<br><em>エフェクターにもレコーダーにも</em>',
    mixers=[("Allen &amp; Heath Xone:96", 'すぐ接続'), ('Pioneer DJ DJMシリーズ', '設定して使用')],

    news_h2='リリース情報を<em>いち早く</em>',
    msgs={'ok': '登録しました。新しいお知らせがあればメールでお送りします。', 'exists': 'このメールアドレスはすでに登録されています。', 'invalid': 'メールアドレスをもう一度確認してください。', 'consent': '登録するには、メールの受信に同意してください。', 'error': '現在登録できません。しばらくしてからもう一度お試しいただくか、admin@trailmagic.co.kr までご連絡ください。'},
    hp='ウェブサイト', email_label='メール', placeholder='メールアドレス', submit='登録する',
    consent='16歳以上であり、makiのアップデート情報をメールで受け取ることに同意します。収集する項目と保管期間は<a href="{privacy}#newsletter">プライバシーポリシー（英語）</a>に記載しています。いつでも登録を解除できます。',

    foot_aria='フッターメニュー', foot_support='サポート（英語）', foot_privacy='プライバシーポリシー（英語）',
    slogan="maki. Your live set navigator.",
    legal='© 2026 Trail Magic · Minkyu Lee. Allen &amp; Heath、Xone、Pioneer DJ、DJMは各所有者の商標です。makiはこれらの企業と提携関係にありません。App Store、iPhone、iPad、Apple WatchはApple Inc.の商標です。',
))

# ───────────────────────── 简体中文
LANGS.append(dict(
    code='zh-hans', path='/zh-hans/', html_lang='zh-Hans', hreflang='zh-Hans', og_locale='zh_CN', currency='CNY',
    name='简体中文', short='简中', lang_label='语言', img="en",
    title='maki — 现场演出导航 · DJ 计时器、FX、录音 | Trail Magic',
    desc='计时器、录音机、效果器，都不用再带了。剩余时间和剩余曲目、时间表、FX、录音，一部 iPhone 就够。',
    og_title='maki — 现场演出导航',
    og_desc='计时器、录音机、效果器，都不用再带了。',
    ld_desc='现场演出导航。剩余时间和剩余曲目、时间表、FX、录音、演出记录，尽在一个 App。',
    skip='跳到正文', home_aria='maki 首页', nav_aria='主菜单',
    nav=[("#features", '功能'), ("#mixer", '混音台'), ("#news", '消息')],
    get='获取',

    eyebrow='现场演出导航',
    h1='计时器、录音机、效果器，<br><em>都不用再带了。</em>',
    cta_store='在 App Store 下载', cta_news='获取发布消息',
    dial=dict(aria='maki 计时器画面：剩余 57 分 50 秒，约剩 15 首',
              capsule='约剩 {n} 首', set='120 分钟演出', mixer="Xone:96"),

    facts_aria='maki 显示的数字',
    facts=[('57:50', '剩余时间'), ('<small>约剩</small>15<small>首</small>', '按你的节奏计算'), ('+02:10', '超出预定的时间'), ('23:30', '轮到你')],

    features_aria='功能',
    f=[
        dict(key='timer', h3='剩余时间，<br><em>还有剩余曲目</em>',
             alt='maki 计时器：剩余 57:50，约剩 15 首'),
        dict(key='over', h3='演出超时，<br><em>也显示超出多少</em>',
             alt='超出预定的计时器：+02:10，最后一首'),
        dict(key='timetable', h3='跟着时间表<br><em>自动调整时间</em>',
             alt='maki 时间表：轮到你 23:30–01:00，从这个时段开始演出'),
        dict(key='fx', frames=6, h3='不用效果器，<br><em>一部手机就能加 FX</em>',
             alt='maki FX：DELAY、REVERB、FLANGER、FILTER、CRUSH、ROLL 画面依次切换'),
        dict(key='rec', h3='不用录音机，<br><em>一部手机就能录音</em>',
             alt='maki 录音：00:06:57，实时波形和输入电平'),
        dict(key='history', h3='今晚的演出，<br><em>原样回顾</em>',
             alt='maki 记录：12 月 2 日的演出和时间线'),
    ],
    devices=["iPhone", "iPad", "iPhone Duo", '锁定屏幕', "Apple Watch"],

    mix_h2='接上混音台，<br><em>就是效果器和录音机</em>',
    mixers=[("Allen &amp; Heath Xone:96", '即插即用'), ('Pioneer DJ DJM 系列', '设置后使用')],

    news_h2='<em>抢先</em>获取发布消息',
    msgs={'ok': '订阅成功。有新消息时我们会发邮件给你。', 'exists': '这个邮箱已经订阅了。', 'invalid': '请检查邮箱地址。', 'consent': '需要同意接收邮件才能订阅。', 'error': '暂时无法订阅。请稍后再试，或发邮件至 admin@trailmagic.co.kr。'},
    hp='网站', email_label='邮箱', placeholder='邮箱地址', submit='订阅',
    consent='我已年满 16 岁，同意通过邮件接收 maki 更新消息。收集的信息和保存期限请见<a href="{privacy}#newsletter">隐私政策（英文）</a>。可随时取消订阅。',

    foot_aria='页脚菜单', foot_support='支持（英文）', foot_privacy='隐私政策（英文）',
    slogan="maki. Your live set navigator.",
    legal='© 2026 Trail Magic · Minkyu Lee。Allen &amp; Heath、Xone、Pioneer DJ 和 DJM 是其各自所有者的商标，maki 与这些公司没有关联。App Store、iPhone、iPad 和 Apple Watch 是 Apple Inc. 的商标。',
))

# ───────────────────────── 繁體中文
LANGS.append(dict(
    code='zh-hant', path='/zh-hant/', html_lang='zh-Hant', hreflang='zh-Hant', og_locale='zh_TW', currency='TWD',
    name='繁體中文', short='繁中', lang_label='語言', img="en",
    title='maki — 現場演出導航 · DJ 計時器、FX、錄音 | Trail Magic',
    desc='計時器、錄音機、效果器，都不用再帶了。剩餘時間和剩餘曲目、時間表、FX、錄音，一支 iPhone 就夠。',
    og_title='maki — 現場演出導航',
    og_desc='計時器、錄音機、效果器，都不用再帶了。',
    ld_desc='現場演出導航。剩餘時間和剩餘曲目、時間表、FX、錄音、演出紀錄，盡在一個 App。',
    skip='跳到主要內容', home_aria='maki 首頁', nav_aria='主選單',
    nav=[("#features", '功能'), ("#mixer", '混音台'), ("#news", '消息')],
    get='取得',

    eyebrow='現場演出導航',
    h1='計時器、錄音機、效果器，<br><em>都不用再帶了。</em>',
    cta_store='在 App Store 下載', cta_news='接收發布消息',
    dial=dict(aria='maki 計時器畫面：剩餘 57 分 50 秒，約剩 15 首',
              capsule='約剩 {n} 首', set='120 分鐘演出', mixer="Xone:96"),

    facts_aria='maki 顯示的數字',
    facts=[('57:50', '剩餘時間'), ('<small>約剩</small>15<small>首</small>', '依你的節奏計算'), ('+02:10', '超出預定的時間'), ('23:30', '輪到你')],

    features_aria='功能',
    f=[
        dict(key='timer', h3='剩餘時間，<br><em>還有剩餘曲目</em>',
             alt='maki 計時器：剩餘 57:50，約剩 15 首'),
        dict(key='over', h3='演出超時，<br><em>也顯示超出多少</em>',
             alt='超出預定的計時器：+02:10，最後一首'),
        dict(key='timetable', h3='跟著時間表<br><em>自動調整時間</em>',
             alt='maki 時間表：輪到你 23:30–01:00，從這個時段開始演出'),
        dict(key='fx', frames=6, h3='不用效果器，<br><em>一支手機就能加 FX</em>',
             alt='maki FX：DELAY、REVERB、FLANGER、FILTER、CRUSH、ROLL 畫面依序切換'),
        dict(key='rec', h3='不用錄音機，<br><em>一支手機就能錄音</em>',
             alt='maki 錄音：00:06:57，即時波形和輸入音量'),
        dict(key='history', h3='今晚的演出，<br><em>原樣回顧</em>',
             alt='maki 紀錄：12 月 2 日的演出和時間軸'),
    ],
    devices=["iPhone", "iPad", "iPhone Duo", '鎖定畫面', "Apple Watch"],

    mix_h2='接上混音台，<br><em>就是效果器和錄音機</em>',
    mixers=[("Allen &amp; Heath Xone:96", '隨插即用'), ('Pioneer DJ DJM 系列', '設定後使用')],

    news_h2='<em>搶先</em>接收發布消息',
    msgs={'ok': '訂閱成功。有新消息時我們會寄信給你。', 'exists': '這個 Email 已經訂閱了。', 'invalid': '請確認 Email 地址。', 'consent': '需要同意接收 Email 才能訂閱。', 'error': '目前無法訂閱。請稍後再試，或寄信至 admin@trailmagic.co.kr。'},
    hp='網站', email_label='Email', placeholder='Email 地址', submit='訂閱',
    consent='我已年滿 16 歲，同意透過 Email 接收 maki 更新消息。收集的資料與保存期限請見<a href="{privacy}#newsletter">隱私權政策（英文）</a>。可隨時取消訂閱。',

    foot_aria='頁尾選單', foot_support='支援（英文）', foot_privacy='隱私權政策（英文）',
    slogan="maki. Your live set navigator.",
    legal='© 2026 Trail Magic · Minkyu Lee。Allen &amp; Heath、Xone、Pioneer DJ 和 DJM 是其各自所有者的商標，maki 與這些公司沒有關聯。App Store、iPhone、iPad 和 Apple Watch 是 Apple Inc. 的商標。',
))

# ───────────────────────── Français
LANGS.append(dict(
    code='fr', path='/fr/', html_lang='fr', hreflang='fr', og_locale='fr_FR', currency='EUR',
    name='Français', short='FR', lang_label='Langue', img="en",
    title='maki — Votre copilote pour les sets live · minuteur DJ, FX et enregistreur | Trail Magic',
    desc='Laissez minuteur, enregistreur et multi-effets à la maison. Temps restant, morceaux restants, programme, FX et enregistrement, tout sur votre iPhone.',
    og_title='maki — Votre copilote pour les sets live',
    og_desc='Laissez minuteur, enregistreur et multi-effets à la maison.',
    ld_desc='Votre copilote pour les sets live\xa0: temps restant, morceaux restants, programme, FX, enregistrement et historique des sets dans une seule app.',
    skip='Aller au contenu', home_aria='Accueil maki', nav_aria='Menu principal',
    nav=[("#features", 'Fonctions'), ("#mixer", 'Consoles'), ("#news", 'Actus')],
    get='Obtenir',

    eyebrow='Votre copilote pour les sets live',
    h1='Laissez minuteur, enregistreur<br>et multi-effets <em>à la maison.</em>',
    cta_store="Télécharger sur l'App Store", cta_news='Être informé des sorties',
    dial=dict(aria='Minuteur maki\xa0: 57:50 restantes, environ 15 morceaux restants',
              capsule='Environ {n} morceaux restants', set='Set de 120 min', mixer="Xone:96"),

    facts_aria='Les chiffres affichés par maki',
    facts=[('57:50', 'Temps restant'), ('<small>env.</small>15<small>morceaux</small>', 'À votre rythme'), ('+02:10', 'Dépassement'), ('23:30', 'Votre passage')],

    features_aria='Fonctions',
    f=[
        dict(key='timer', h3='Temps restant,<br><em>morceaux restants</em>',
             alt='Minuteur maki\xa0: 57:50 restantes, environ 15 morceaux restants'),
        dict(key='over', h3='Set qui déborde&nbsp;?<br><em>Voyez de combien</em>',
             alt='Minuteur en dépassement\xa0: +02:10, dernier morceau'),
        dict(key='timetable', h3='Horaires calés<br><em>sur le programme</em>',
             alt='Programme maki\xa0: mon passage 23:30–01:00, lancer mon set depuis ce créneau'),
        dict(key='fx', frames=6, h3='Des FX,<br><em>sans multi-effets</em>',
             alt='maki FX\xa0: les écrans DELAY, REVERB, FLANGER, FILTER, CRUSH et ROLL défilent'),
        dict(key='rec', h3="L'enregistrement,<br><em>sans enregistreur</em>",
             alt="Enregistrement maki\xa0: 00:06:57, forme d'onde en direct et niveau d'entrée"),
        dict(key='history', h3='Revivez<br><em>le set de ce soir</em>',
             alt='Historique maki\xa0: le set du 2 décembre et sa chronologie'),
    ],
    devices=["iPhone", "iPad", "iPhone Duo", 'Écran verrouillé', "Apple Watch"],

    mix_h2='Branché à la console,<br><em>multi-effets et enregistreur</em>',
    mixers=[("Allen &amp; Heath Xone:96", "Prêt à l'emploi"), ('Pioneer DJ série DJM', 'Après réglage')],

    news_h2='Les sorties, <em>en premier</em>',
    msgs={'ok': 'Inscription confirmée. Nous vous écrirons quand il y aura du nouveau.', 'exists': 'Cette adresse est déjà inscrite.', 'invalid': 'Vérifiez votre adresse e-mail.', 'consent': 'Acceptez de recevoir nos e-mails pour vous inscrire.', 'error': 'Inscription impossible pour le moment. Réessayez plus tard ou écrivez à admin@trailmagic.co.kr.'},
    hp='Site web', email_label='E-mail', placeholder='Adresse e-mail', submit="S'inscrire",
    consent='J\'ai 16 ans ou plus et j\'accepte de recevoir les nouveautés de maki par e-mail. Les données collectées et leur durée de conservation figurent dans la <a href="{privacy}#newsletter">politique de confidentialité (en anglais)</a>. Désinscription possible à tout moment.',

    foot_aria='Menu de bas de page', foot_support='Assistance (en anglais)', foot_privacy='Confidentialité (en anglais)',
    slogan="maki. Your live set navigator.",
    legal="© 2026 Trail Magic · Minkyu Lee. Allen &amp; Heath, Xone, Pioneer DJ et DJM sont des marques de leurs propriétaires respectifs&nbsp;; maki n'est affilié à aucune de ces sociétés. App Store, iPhone, iPad et Apple Watch sont des marques d'Apple Inc.",
))

# ───────────────────────── Español
LANGS.append(dict(
    code='es', path='/es/', html_lang='es', hreflang='es', og_locale='es_ES', currency='EUR',
    name='Español', short='ES', lang_label='Idioma', img="en",
    title='maki — Tu copiloto para sets en vivo · temporizador DJ, FX y grabadora | Trail Magic',
    desc='Sin temporizador, grabadora ni multiefectos a cuestas. Tiempo restante, temas restantes, horario, FX y grabación, todo en tu iPhone.',
    og_title='maki — Tu copiloto para sets en vivo',
    og_desc='Sin temporizador, grabadora ni multiefectos a cuestas.',
    ld_desc='Tu copiloto para sets en vivo: tiempo restante, temas restantes, horario, FX, grabación e historial de sets en una sola app.',
    skip='Saltar al contenido', home_aria='Inicio de maki', nav_aria='Menú principal',
    nav=[("#features", 'Funciones'), ("#mixer", 'Mezcladores'), ("#news", 'Novedades')],
    get='Obtener',

    eyebrow='Tu copiloto para sets en vivo',
    h1='Sin temporizador, grabadora<br>ni multiefectos <em>a cuestas.</em>',
    cta_store='Descargar en la App Store', cta_news='Recibir avisos de lanzamientos',
    dial=dict(aria='Temporizador de maki: quedan 57:50, unos 15 temas',
              capsule='Quedan unos {n} temas', set='Set de 120 min', mixer="Xone:96"),

    facts_aria='Los números que muestra maki',
    facts=[('57:50', 'Tiempo restante'), ('<small>unos</small>15<small>temas</small>', 'A tu ritmo'), ('+02:10', 'Tiempo de más'), ('23:30', 'Tu turno')],

    features_aria='Funciones',
    f=[
        dict(key='timer', h3='Tiempo restante,<br><em>temas restantes</em>',
             alt='Temporizador de maki: quedan 57:50, unos 15 temas'),
        dict(key='over', h3='¿Se alarga el set?<br><em>Mira cuánto te pasas</em>',
             alt='Temporizador pasado de tiempo: +02:10, último tema'),
        dict(key='timetable', h3='Horarios que<br><em>siguen el programa</em>',
             alt='Horario de maki: mi turno 23:30–01:00, empezar mi set desde este turno'),
        dict(key='fx', frames=6, h3='FX,<br><em>sin multiefectos</em>',
             alt='maki FX: se alternan las pantallas DELAY, REVERB, FLANGER, FILTER, CRUSH y ROLL'),
        dict(key='rec', h3='Grabación,<br><em>sin grabadora</em>',
             alt='Grabación de maki: 00:06:57, forma de onda en directo y nivel de entrada'),
        dict(key='history', h3='Revive<br><em>el set de esta noche</em>',
             alt='Historial de maki: el set del 2 de diciembre y su línea de tiempo'),
    ],
    devices=["iPhone", "iPad", "iPhone Duo", 'Pantalla bloqueada', "Apple Watch"],

    mix_h2='En el mezclador,<br><em>multiefectos y grabadora</em>',
    mixers=[("Allen &amp; Heath Xone:96", 'Conectar y listo'), ('Pioneer DJ serie DJM', 'Tras configurarlo')],

    news_h2='Los lanzamientos, <em>primero</em>',
    msgs={'ok': '¡Listo! Te escribiremos cuando haya novedades.', 'exists': 'Este correo ya está suscrito.', 'invalid': 'Revisa tu dirección de correo.', 'consent': 'Acepta recibir correos para suscribirte.', 'error': 'No pudimos suscribirte ahora. Inténtalo más tarde o escribe a admin@trailmagic.co.kr.'},
    hp='Sitio web', email_label='Correo', placeholder='Correo electrónico', submit='Suscribirme',
    consent='Tengo 16 años o más y acepto recibir novedades de maki por correo. Qué datos recogemos y cuánto tiempo los guardamos está en la <a href="{privacy}#newsletter">política de privacidad (en inglés)</a>. Puedes darte de baja cuando quieras.',

    foot_aria='Menú inferior', foot_support='Soporte (en inglés)', foot_privacy='Privacidad (en inglés)',
    slogan="maki. Your live set navigator.",
    legal='© 2026 Trail Magic · Minkyu Lee. Allen &amp; Heath, Xone, Pioneer DJ y DJM son marcas de sus respectivos propietarios; maki no está afiliado a estas empresas. App Store, iPhone, iPad y Apple Watch son marcas de Apple Inc.',
))

# ───────────────────────── Deutsch
LANGS.append(dict(
    code='de', path='/de/', html_lang='de', hreflang='de', og_locale='de_DE', currency='EUR',
    name='Deutsch', short='DE', lang_label='Sprache', img="en",
    title='maki — Dein Navigator für Live-Sets · DJ-Timer, FX und Recorder | Trail Magic',
    desc='Kein Timer, Recorder oder Effektgerät im Gepäck. Restzeit, verbleibende Tracks, Timetable, FX und Aufnahme – alles auf deinem iPhone.',
    og_title='maki — Dein Navigator für Live-Sets',
    og_desc='Kein Timer, Recorder oder Effektgerät im Gepäck.',
    ld_desc='Dein Navigator für Live-Sets: Restzeit, verbleibende Tracks, Timetable, FX, Aufnahme und Set-Verlauf in einer App.',
    skip='Zum Inhalt springen', home_aria='maki Startseite', nav_aria='Hauptmenü',
    nav=[("#features", 'Funktionen'), ("#mixer", 'Mixer'), ("#news", 'News')],
    get='Laden',

    eyebrow='Dein Navigator für Live-Sets',
    h1='Kein Timer, Recorder<br>oder Effektgerät <em>im Gepäck.</em>',
    cta_store='Im App Store laden', cta_news='Release-News erhalten',
    dial=dict(aria='maki Timer: 57:50 übrig, noch etwa 15 Tracks',
              capsule='Noch etwa {n} Tracks', set='120-Min-Set', mixer="Xone:96"),

    facts_aria='Die Zahlen, die maki zeigt',
    facts=[('57:50', 'Restzeit'), ('<small>ca.</small>15<small>Tracks übrig</small>', 'In deinem Tempo'), ('+02:10', 'Über der Zeit'), ('23:30', 'Dein Slot')],

    features_aria='Funktionen',
    f=[
        dict(key='timer', h3='Zeit übrig,<br><em>Tracks übrig</em>',
             alt='maki Timer: 57:50 übrig, noch etwa 15 Tracks'),
        dict(key='over', h3='Set dauert länger?<br><em>Sieh die Überzeit</em>',
             alt='Timer über der Zeit: +02:10, letzter Track'),
        dict(key='timetable', h3='Zeiten, die der<br><em>Timetable folgen</em>',
             alt='maki Timetable: mein Slot 23:30–01:00, Set ab diesem Slot starten'),
        dict(key='fx', frames=6, h3='FX,<br><em>ohne Effektgerät</em>',
             alt='maki FX: DELAY, REVERB, FLANGER, FILTER, CRUSH und ROLL im Wechsel'),
        dict(key='rec', h3='Aufnahme,<br><em>ohne Recorder</em>',
             alt='maki Aufnahme: 00:06:57, Live-Wellenform und Eingangspegel'),
        dict(key='history', h3='Heutiges Set<br><em>noch mal ansehen</em>',
             alt='maki Verlauf: das Set vom 2. Dezember mit Timeline'),
    ],
    devices=["iPhone", "iPad", "iPhone Duo", 'Sperrbildschirm', "Apple Watch"],

    mix_h2='Am Mixer:<br><em>Effektgerät und Recorder</em>',
    mixers=[("Allen &amp; Heath Xone:96", 'Sofort verbunden'), ('Pioneer DJ DJM-Serie', 'Nach Einrichtung')],

    news_h2='Releases <em>zuerst</em> erfahren',
    msgs={'ok': 'Du bist angemeldet. Wir melden uns, wenn es Neuigkeiten gibt.', 'exists': 'Diese E-Mail-Adresse ist bereits angemeldet.', 'invalid': 'Bitte überprüfe deine E-Mail-Adresse.', 'consent': 'Bitte stimme dem E-Mail-Empfang zu, um dich anzumelden.', 'error': 'Die Anmeldung klappt gerade nicht. Versuch es später erneut oder schreib an admin@trailmagic.co.kr.'},
    hp='Website', email_label='E-Mail', placeholder='E-Mail-Adresse', submit='Anmelden',
    consent='Ich bin mindestens 16 Jahre alt und möchte Neuigkeiten zu maki per E-Mail erhalten. Welche Daten erhoben und wie lange sie gespeichert werden, steht in der <a href="{privacy}#newsletter">Datenschutzerklärung (auf Englisch)</a>. Abmelden ist jederzeit möglich.',

    foot_aria='Fußzeilenmenü', foot_support='Support (auf Englisch)', foot_privacy='Datenschutz (auf Englisch)',
    slogan="maki. Your live set navigator.",
    legal='© 2026 Trail Magic · Minkyu Lee. Allen &amp; Heath, Xone, Pioneer DJ und DJM sind Marken ihrer jeweiligen Inhaber; maki steht in keiner Verbindung zu diesen Unternehmen. App Store, iPhone, iPad und Apple Watch sind Marken der Apple Inc.',
))

# ───────────────────────── Italiano
LANGS.append(dict(
    code='it', path='/it/', html_lang='it', hreflang='it', og_locale='it_IT', currency='EUR',
    name='Italiano', short='IT', lang_label='Lingua', img="en",
    title='maki — Il tuo navigatore per i set live · timer DJ, FX e registratore | Trail Magic',
    desc='Niente timer, registratore o multieffetto da portare. Tempo rimanente, brani rimanenti, programma, FX e registrazione, tutto sul tuo iPhone.',
    og_title='maki — Il tuo navigatore per i set live',
    og_desc='Niente timer, registratore o multieffetto da portare.',
    ld_desc="Il tuo navigatore per i set live: tempo rimanente, brani rimanenti, programma, FX, registrazione e storico dei set in un'unica app.",
    skip='Vai al contenuto', home_aria='Home di maki', nav_aria='Menu principale',
    nav=[("#features", 'Funzioni'), ("#mixer", 'Mixer'), ("#news", 'Novità')],
    get='Ottieni',

    eyebrow='Il tuo navigatore per i set live',
    h1='Niente timer, registratore<br>o multieffetto <em>da portare.</em>',
    cta_store="Scarica dall'App Store", cta_news='Ricevi le novità sulle uscite',
    dial=dict(aria='Timer di maki: mancano 57:50, circa 15 brani',
              capsule='Circa {n} brani rimanenti', set='Set da 120 min', mixer="Xone:96"),

    facts_aria='I numeri che mostra maki',
    facts=[('57:50', 'Tempo rimanente'), ('<small>circa</small>15<small>brani</small>', 'Al tuo ritmo'), ('+02:10', "Oltre l'orario"), ('23:30', 'Il tuo turno')],

    features_aria='Funzioni',
    f=[
        dict(key='timer', h3='Il tempo rimanente,<br><em>e i brani che restano</em>',
             alt='Timer di maki: mancano 57:50, circa 15 brani'),
        dict(key='over', h3='Il set si allunga?<br><em>Vedi di quanto sfori</em>',
             alt="Timer oltre l'orario: +02:10, ultimo brano"),
        dict(key='timetable', h3='Orari al passo<br><em>col programma</em>',
             alt='Programma di maki: il mio turno 23:30–01:00, avvia il set da questo slot'),
        dict(key='fx', frames=6, h3='FX,<br><em>senza multieffetto</em>',
             alt='maki FX: si alternano le schermate DELAY, REVERB, FLANGER, FILTER, CRUSH e ROLL'),
        dict(key='rec', h3='Registrazione,<br><em>senza registratore</em>',
             alt="Registrazione di maki: 00:06:57, forma d'onda in tempo reale e livello d'ingresso"),
        dict(key='history', h3='Rivivi<br><em>il set di stasera</em>',
             alt='Storico di maki: il set del 2 dicembre e la sua timeline'),
    ],
    devices=["iPhone", "iPad", "iPhone Duo", 'Schermata di blocco', "Apple Watch"],

    mix_h2='Collegato al mixer,<br><em>multieffetto e registratore</em>',
    mixers=[("Allen &amp; Heath Xone:96", "Pronto all'uso"), ('Pioneer DJ serie DJM', 'Dopo la configurazione')],

    news_h2='Scopri le uscite <em>per primo</em>',
    msgs={'ok': 'Iscrizione completata. Ti scriveremo quando ci saranno novità.', 'exists': 'Questa email è già iscritta.', 'invalid': 'Controlla il tuo indirizzo email.', 'consent': 'Per iscriverti devi accettare di ricevere email.', 'error': 'Al momento non è possibile iscriversi. Riprova più tardi o scrivi a admin@trailmagic.co.kr.'},
    hp='Sito web', email_label='Email', placeholder='Indirizzo email', submit='Iscriviti',
    consent='Ho almeno 16 anni e accetto di ricevere via email le novità di maki. I dati raccolti e per quanto tempo li conserviamo sono indicati nell\'<a href="{privacy}#newsletter">informativa sulla privacy (in inglese)</a>. Puoi annullare l\'iscrizione in qualsiasi momento.',

    foot_aria='Menu a piè di pagina', foot_support='Assistenza (in inglese)', foot_privacy='Privacy (in inglese)',
    slogan="maki. Your live set navigator.",
    legal='© 2026 Trail Magic · Minkyu Lee. Allen &amp; Heath, Xone, Pioneer DJ e DJM sono marchi dei rispettivi proprietari; maki non è affiliata a queste aziende. App Store, iPhone, iPad e Apple Watch sono marchi di Apple Inc.',
))

# ───────────────────────── Português (Brasil)
LANGS.append(dict(
    code='pt-br', path='/pt-br/', html_lang='pt-BR', hreflang='pt-BR', og_locale='pt_BR', currency='BRL',
    name='Português (Brasil)', short='PT', lang_label='Idioma', img="en",
    title='maki — Seu copiloto para sets ao vivo · timer de DJ, FX e gravador | Trail Magic',
    desc='Sem timer, gravador ou multiefeitos na bagagem. Tempo restante, faixas restantes, programação, FX e gravação, tudo no seu iPhone.',
    og_title='maki — Seu copiloto para sets ao vivo',
    og_desc='Sem timer, gravador ou multiefeitos na bagagem.',
    ld_desc='Seu copiloto para sets ao vivo: tempo restante, faixas restantes, programação, FX, gravação e histórico de sets em um só app.',
    skip='Pular para o conteúdo', home_aria='Início do maki', nav_aria='Menu principal',
    nav=[("#features", 'Recursos'), ("#mixer", 'Mixers'), ("#news", 'Novidades')],
    get='Obter',

    eyebrow='Seu copiloto para sets ao vivo',
    h1='Sem timer, gravador<br>ou multiefeitos <em>na bagagem.</em>',
    cta_store='Baixar na App Store', cta_news='Receber novidades de lançamentos',
    dial=dict(aria='Timer do maki: faltam 57:50, cerca de 15 faixas',
              capsule='Faltam cerca de {n} faixas', set='Set de 120 min', mixer="Xone:96"),

    facts_aria='Os números que o maki mostra',
    facts=[('57:50', 'Tempo restante'), ('<small>cerca de</small>15<small>faixas</small>', 'No seu ritmo'), ('+02:10', 'Além do horário'), ('23:30', 'Sua vez')],

    features_aria='Recursos',
    f=[
        dict(key='timer', h3='Tempo restante,<br><em>faixas restantes</em>',
             alt='Timer do maki: faltam 57:50, cerca de 15 faixas'),
        dict(key='over', h3='Passou da hora?<br><em>Veja quanto</em>',
             alt='Timer além do horário: +02:10, última faixa'),
        dict(key='timetable', h3='Horários no ritmo<br><em>da programação</em>',
             alt='Programação do maki: minha vez 23:30–01:00, começar meu set neste horário'),
        dict(key='fx', frames=6, h3='FX,<br><em>sem multiefeitos</em>',
             alt='maki FX: as telas DELAY, REVERB, FLANGER, FILTER, CRUSH e ROLL se alternam'),
        dict(key='rec', h3='Gravação,<br><em>sem gravador</em>',
             alt='Gravação do maki: 00:06:57, forma de onda ao vivo e nível de entrada'),
        dict(key='history', h3='Reveja<br><em>o set desta noite</em>',
             alt='Histórico do maki: o set de 2 de dezembro e sua linha do tempo'),
    ],
    devices=["iPhone", "iPad", "iPhone Duo", 'Tela Bloqueada', "Apple Watch"],

    mix_h2='Conectado ao mixer,<br><em>multiefeitos e gravador</em>',
    mixers=[("Allen &amp; Heath Xone:96", 'Conecte e use'), ('Pioneer DJ série DJM', 'Após configurar')],

    news_h2='Os lançamentos <em>em primeira mão</em>',
    msgs={'ok': 'Inscrição feita. Vamos mandar e-mail quando houver novidades.', 'exists': 'Este e-mail já está inscrito.', 'invalid': 'Confira seu endereço de e-mail.', 'consent': 'Para se inscrever, aceite receber e-mails.', 'error': 'Não foi possível fazer a inscrição agora. Tente mais tarde ou escreva para admin@trailmagic.co.kr.'},
    hp='Site', email_label='E-mail', placeholder='Endereço de e-mail', submit='Inscrever-se',
    consent='Tenho 16 anos ou mais e aceito receber novidades do maki por e-mail. Os dados coletados e por quanto tempo ficam guardados estão na <a href="{privacy}#newsletter">Política de Privacidade (em inglês)</a>. Você pode cancelar a qualquer momento.',

    foot_aria='Menu do rodapé', foot_support='Suporte (em inglês)', foot_privacy='Privacidade (em inglês)',
    slogan="maki. Your live set navigator.",
    legal='© 2026 Trail Magic · Minkyu Lee. Allen &amp; Heath, Xone, Pioneer DJ e DJM são marcas de seus respectivos donos; o maki não tem afiliação com essas empresas. App Store, iPhone, iPad e Apple Watch são marcas da Apple Inc.',
))

# ───────────────────────── Nederlands
LANGS.append(dict(
    code='nl', path='/nl/', html_lang='nl', hreflang='nl', og_locale='nl_NL', currency='EUR',
    name='Nederlands', short='NL', lang_label='Taal', img="en",
    title='maki — Je navigator voor live sets · DJ-timer, FX en recorder | Trail Magic',
    desc='Geen timer, recorder of effectunit mee te sjouwen. Resterende tijd, resterende tracks, timetable, FX en opnemen, allemaal op je iPhone.',
    og_title='maki — Je navigator voor live sets',
    og_desc='Geen timer, recorder of effectunit mee te sjouwen.',
    ld_desc='Je navigator voor live sets: resterende tijd, resterende tracks, timetable, FX, opnemen en setgeschiedenis in één app.',
    skip='Naar de inhoud', home_aria='maki home', nav_aria='Hoofdmenu',
    nav=[("#features", 'Functies'), ("#mixer", 'Mixers'), ("#news", 'Nieuws')],
    get='Download',

    eyebrow='Je navigator voor live sets',
    h1='Geen timer, recorder<br>of effectunit <em>mee te sjouwen.</em>',
    cta_store='Download in de App Store', cta_news='Releasenieuws ontvangen',
    dial=dict(aria='maki-timer: nog 57:50, nog ongeveer 15 tracks',
              capsule='Nog ongeveer {n} tracks', set='Set van 120 min', mixer="Xone:96"),

    facts_aria='De cijfers die maki toont',
    facts=[('57:50', 'Resterende tijd'), ('<small>ca.</small>15<small>tracks over</small>', 'Op jouw tempo'), ('+02:10', 'Over je tijd'), ('23:30', 'Jouw slot')],

    features_aria='Functies',
    f=[
        dict(key='timer', h3='Resterende tijd,<br><em>en resterende tracks</em>',
             alt='maki-timer: nog 57:50, nog ongeveer 15 tracks'),
        dict(key='over', h3='Loopt je set uit?<br><em>Zie hoeveel</em>',
             alt='Timer over de tijd: +02:10, laatste track'),
        dict(key='timetable', h3='Tijden die<br><em>de timetable volgen</em>',
             alt='maki-timetable: mijn slot 23:30–01:00, mijn set starten vanaf dit slot'),
        dict(key='fx', frames=6, h3='FX,<br><em>zonder effectunit</em>',
             alt='maki FX: DELAY, REVERB, FLANGER, FILTER, CRUSH en ROLL wisselen elkaar af'),
        dict(key='rec', h3='Opnemen,<br><em>zonder recorder</em>',
             alt='maki-opname: 00:06:57, live golfvorm en ingangsniveau'),
        dict(key='history', h3='Kijk terug op<br><em>de set van vanavond</em>',
             alt='maki-geschiedenis: de set van 2 december met tijdlijn'),
    ],
    devices=["iPhone", "iPad", "iPhone Duo", 'Toegangsscherm', "Apple Watch"],

    mix_h2='Aangesloten op je mixer,<br><em>effectunit én recorder</em>',
    mixers=[("Allen &amp; Heath Xone:96", 'Direct verbonden'), ('Pioneer DJ DJM-serie', 'Na instellen')],

    news_h2='Releases <em>als eerste</em>',
    msgs={'ok': 'Je bent aangemeld. We mailen je als er nieuws is.', 'exists': 'Dit e-mailadres is al aangemeld.', 'invalid': 'Controleer je e-mailadres.', 'consent': 'Ga akkoord met het ontvangen van e-mails om je aan te melden.', 'error': 'Aanmelden lukt nu niet. Probeer het later opnieuw of mail naar admin@trailmagic.co.kr.'},
    hp='Website', email_label='E-mail', placeholder='E-mailadres', submit='Aanmelden',
    consent='Ik ben 16 jaar of ouder en ga akkoord met het ontvangen van update-e-mails van maki. Welke gegevens we verzamelen en hoe lang we ze bewaren, staat in het <a href="{privacy}#newsletter">privacybeleid (Engels)</a>. Je kunt je altijd afmelden.',

    foot_aria='Voettekstmenu', foot_support='Support (Engels)', foot_privacy='Privacybeleid (Engels)',
    slogan="maki. Your live set navigator.",
    legal='© 2026 Trail Magic · Minkyu Lee. Allen &amp; Heath, Xone, Pioneer DJ en DJM zijn handelsmerken van hun respectieve eigenaren; maki is niet verbonden aan deze bedrijven. App Store, iPhone, iPad en Apple Watch zijn handelsmerken van Apple Inc.',
))

# ───────────────────────── Bahasa Indonesia
LANGS.append(dict(
    code='id', path='/id/', html_lang='id', hreflang='id', og_locale='id_ID', currency='IDR',
    name='Bahasa Indonesia', short='ID', lang_label='Bahasa', img="en",
    title='maki — Navigator set live Anda · timer DJ, FX, dan perekam | Trail Magic',
    desc='Tak perlu bawa timer, perekam, atau unit efek. Sisa waktu, sisa trek, jadwal, FX, dan rekaman, semuanya di iPhone Anda.',
    og_title='maki — Navigator set live Anda',
    og_desc='Tak perlu bawa timer, perekam, atau unit efek.',
    ld_desc='Navigator set live Anda: sisa waktu, sisa trek, jadwal, FX, rekaman, dan riwayat set dalam satu aplikasi.',
    skip='Langsung ke konten', home_aria='Beranda maki', nav_aria='Menu utama',
    nav=[("#features", 'Fitur'), ("#mixer", 'Mixer'), ("#news", 'Kabar')],
    get='Unduh',

    eyebrow='Navigator set live Anda',
    h1='Tak perlu bawa timer,<br>perekam, <em>atau unit efek.</em>',
    cta_store='Unduh di App Store', cta_news='Dapatkan kabar rilis',
    dial=dict(aria='Timer maki: sisa 57:50, sekitar 15 trek lagi',
              capsule='Sekitar {n} trek lagi', set='Set 120 menit', mixer="Xone:96"),

    facts_aria='Angka yang ditampilkan maki',
    facts=[('57:50', 'Sisa waktu'), ('<small>sekitar</small>15<small>trek lagi</small>', 'Sesuai tempo Anda'), ('+02:10', 'Lewat jadwal'), ('23:30', 'Giliran Anda')],

    features_aria='Fitur',
    f=[
        dict(key='timer', h3='Sisa waktu,<br><em>hingga sisa trek</em>',
             alt='Timer maki: sisa 57:50, sekitar 15 trek lagi'),
        dict(key='over', h3='Set molor?<br><em>Lihat kelebihannya</em>',
             alt='Timer lewat jadwal: +02:10, trek terakhir'),
        dict(key='timetable', h3='Waktu yang<br><em>mengikuti jadwal</em>',
             alt='Jadwal maki: giliran saya 23:30–01:00, mulai set dari slot ini'),
        dict(key='fx', frames=6, h3='FX,<br><em>tanpa unit efek</em>',
             alt='maki FX: layar DELAY, REVERB, FLANGER, FILTER, CRUSH, dan ROLL bergantian'),
        dict(key='rec', h3='Rekaman,<br><em>tanpa perekam</em>',
             alt='Rekaman maki: 00:06:57, gelombang suara langsung dan level input'),
        dict(key='history', h3='Lihat lagi<br><em>set malam ini</em>',
             alt='Riwayat maki: set tanggal 2 Desember dan lini masanya'),
    ],
    devices=["iPhone", "iPad", "iPhone Duo", 'Layar Terkunci', "Apple Watch"],

    mix_h2='Colokkan ke mixer,<br><em>jadi unit efek dan perekam</em>',
    mixers=[("Allen &amp; Heath Xone:96", 'Langsung terhubung'), ('Pioneer DJ seri DJM', 'Setelah diatur')],

    news_h2='Kabar rilis <em>lebih dulu</em>',
    msgs={'ok': 'Anda sudah berlangganan. Kami akan mengirim email saat ada kabar.', 'exists': 'Email ini sudah berlangganan.', 'invalid': 'Periksa kembali alamat email Anda.', 'consent': 'Setujui penerimaan email untuk berlangganan.', 'error': 'Saat ini belum bisa berlangganan. Coba lagi nanti atau email ke admin@trailmagic.co.kr.'},
    hp='Situs web', email_label='Email', placeholder='Alamat email', submit='Berlangganan',
    consent='Saya berusia 16 tahun ke atas dan setuju menerima email pembaruan maki. Data yang dikumpulkan dan lama penyimpanannya ada di <a href="{privacy}#newsletter">Kebijakan Privasi (bahasa Inggris)</a>. Anda bisa berhenti berlangganan kapan saja.',

    foot_aria='Menu bawah', foot_support='Dukungan (bahasa Inggris)', foot_privacy='Kebijakan Privasi (bahasa Inggris)',
    slogan="maki. Your live set navigator.",
    legal='© 2026 Trail Magic · Minkyu Lee. Allen &amp; Heath, Xone, Pioneer DJ, dan DJM adalah merek dagang milik pemiliknya masing-masing; maki tidak berafiliasi dengan perusahaan-perusahaan tersebut. App Store, iPhone, iPad, dan Apple Watch adalah merek dagang Apple Inc.',
))

# ───────────────────────── Bahasa Melayu
LANGS.append(dict(
    code='ms', path='/ms/', html_lang='ms', hreflang='ms', og_locale='ms_MY', currency='MYR',
    name='Bahasa Melayu', short='MS', lang_label='Bahasa', img="en",
    title='maki — Navigator set langsung anda · pemasa DJ, FX dan perakam | Trail Magic',
    desc='Tak perlu bawa pemasa, perakam atau unit kesan. Baki masa, baki trek, jadual, FX dan rakaman, semuanya dalam iPhone anda.',
    og_title='maki — Navigator set langsung anda',
    og_desc='Tak perlu bawa pemasa, perakam atau unit kesan.',
    ld_desc='Navigator set langsung anda: baki masa, baki trek, jadual, FX, rakaman dan sejarah set dalam satu aplikasi.',
    skip='Langkau ke kandungan', home_aria='Laman utama maki', nav_aria='Menu utama',
    nav=[("#features", 'Ciri'), ("#mixer", 'Mikser'), ("#news", 'Berita')],
    get='Dapatkan',

    eyebrow='Navigator set langsung anda',
    h1='Tak perlu bawa pemasa,<br>perakam <em>atau unit kesan.</em>',
    cta_store='Muat turun di App Store', cta_news='Dapatkan berita keluaran',
    dial=dict(aria='Pemasa maki: baki 57:50, kira-kira 15 trek lagi',
              capsule='Kira-kira {n} trek lagi', set='Set 120 minit', mixer="Xone:96"),

    facts_aria='Nombor yang dipaparkan maki',
    facts=[('57:50', 'Baki masa'), ('<small>~</small>15<small>trek lagi</small>', 'Ikut rentak anda'), ('+02:10', 'Melebihi jadual'), ('23:30', 'Giliran anda')],

    features_aria='Ciri',
    f=[
        dict(key='timer', h3='Baki masa,<br><em>hingga baki trek</em>',
             alt='Pemasa maki: baki 57:50, kira-kira 15 trek lagi'),
        dict(key='over', h3='Set terlajak?<br><em>Lihat lebihnya</em>',
             alt='Pemasa melebihi jadual: +02:10, trek terakhir'),
        dict(key='timetable', h3='Masa yang<br><em>mengikut jadual</em>',
             alt='Jadual maki: giliran saya 23:30–01:00, mulakan set dari slot ini'),
        dict(key='fx', frames=6, h3='FX,<br><em>tanpa unit kesan</em>',
             alt='maki FX: skrin DELAY, REVERB, FLANGER, FILTER, CRUSH dan ROLL bersilih ganti'),
        dict(key='rec', h3='Rakaman,<br><em>tanpa perakam</em>',
             alt='Rakaman maki: 00:06:57, bentuk gelombang langsung dan aras input'),
        dict(key='history', h3='Imbas semula<br><em>set malam ini</em>',
             alt='Sejarah maki: set 2 Disember dan garis masanya'),
    ],
    devices=["iPhone", "iPad", "iPhone Duo", 'Skrin Kunci', "Apple Watch"],

    mix_h2='Sambung ke mikser,<br><em>jadi unit kesan dan perakam</em>',
    mixers=[("Allen &amp; Heath Xone:96", 'Terus bersambung'), ('Pioneer DJ siri DJM', 'Selepas tetapan')],

    news_h2='Berita keluaran <em>lebih awal</em>',
    msgs={'ok': 'Anda telah melanggan. Kami akan menghantar e-mel apabila ada berita.', 'exists': 'E-mel ini sudah melanggan.', 'invalid': 'Sila semak alamat e-mel anda.', 'consent': 'Sila bersetuju menerima e-mel untuk melanggan.', 'error': 'Kami tidak dapat melanggankan anda sekarang. Cuba lagi nanti atau e-mel admin@trailmagic.co.kr.'},
    hp='Laman web', email_label='E-mel', placeholder='Alamat e-mel', submit='Langgan',
    consent='Saya berumur 16 tahun ke atas dan bersetuju menerima e-mel kemas kini maki. Data yang dikumpul dan tempoh simpanannya dinyatakan dalam <a href="{privacy}#newsletter">Dasar Privasi (bahasa Inggeris)</a>. Anda boleh berhenti melanggan pada bila-bila masa.',

    foot_aria='Menu bawah', foot_support='Sokongan (bahasa Inggeris)', foot_privacy='Dasar Privasi (bahasa Inggeris)',
    slogan="maki. Your live set navigator.",
    legal='© 2026 Trail Magic · Minkyu Lee. Allen &amp; Heath, Xone, Pioneer DJ dan DJM ialah tanda dagangan pemilik masing-masing; maki tidak bergabung dengan syarikat-syarikat ini. App Store, iPhone, iPad dan Apple Watch ialah tanda dagangan Apple Inc.',
))

# ───────────────────────── Tiếng Việt
LANGS.append(dict(
    code='vi', path='/vi/', html_lang='vi', hreflang='vi', og_locale='vi_VN', currency='VND',
    name='Tiếng Việt', short='VI', lang_label='Ngôn ngữ', img="en",
    title='maki — Dẫn đường cho set live của bạn · hẹn giờ DJ, FX, ghi âm | Trail Magic',
    desc='Không cần mang đồng hồ hẹn giờ, máy ghi âm hay bộ hiệu ứng. Thời gian còn lại, số bài còn lại, lịch diễn, FX và ghi âm, tất cả trên iPhone.',
    og_title='maki — Dẫn đường cho set live của bạn',
    og_desc='Không cần mang đồng hồ hẹn giờ, máy ghi âm hay bộ hiệu ứng.',
    ld_desc='Dẫn đường cho set live của bạn: thời gian còn lại, số bài còn lại, lịch diễn, FX, ghi âm và lịch sử set trong một ứng dụng.',
    skip='Chuyển đến nội dung', home_aria='Trang chủ maki', nav_aria='Menu chính',
    nav=[("#features", 'Tính năng'), ("#mixer", 'Mixer'), ("#news", 'Tin tức')],
    get='Tải về',

    eyebrow='Dẫn đường cho set live của bạn',
    h1='Không cần mang đồng hồ hẹn giờ, máy ghi âm <em>hay bộ hiệu ứng.</em>',
    cta_store='Tải về trên App Store', cta_news='Nhận tin phát hành',
    dial=dict(aria='Màn hình hẹn giờ maki: còn 57:50, khoảng 15 bài nữa',
              capsule='Còn khoảng {n} bài', set='Set 120 phút', mixer="Xone:96"),

    facts_aria='Những con số maki hiển thị',
    facts=[('57:50', 'Thời gian còn lại'), ('<small>khoảng</small>15<small>bài nữa</small>', 'Theo nhịp của bạn'), ('+02:10', 'Quá giờ dự kiến'), ('23:30', 'Lượt của bạn')],

    features_aria='Tính năng',
    f=[
        dict(key='timer', h3='Thời gian còn lại,<br><em>cả số bài còn lại</em>',
             alt='Hẹn giờ maki: còn 57:50, khoảng 15 bài nữa'),
        dict(key='over', h3='Set kéo dài?<br><em>Biết ngay quá bao lâu</em>',
             alt='Hẹn giờ quá giờ: +02:10, bài cuối'),
        dict(key='timetable', h3='Giờ diễn chạy<br><em>theo lịch diễn</em>',
             alt='Lịch diễn maki: lượt của tôi 23:30–01:00, bắt đầu set từ khung giờ này'),
        dict(key='fx', frames=6, h3='FX mà không cần<br><em>bộ hiệu ứng</em>',
             alt='maki FX: các màn hình DELAY, REVERB, FLANGER, FILTER, CRUSH và ROLL lần lượt chuyển'),
        dict(key='rec', h3='Ghi âm mà không cần<br><em>máy ghi âm</em>',
             alt='Ghi âm maki: 00:06:57, dạng sóng trực tiếp và mức tín hiệu vào'),
        dict(key='history', h3='Xem lại<br><em>set tối nay</em>',
             alt='Lịch sử maki: set ngày 2 tháng 12 và dòng thời gian'),
    ],
    devices=["iPhone", "iPad", "iPhone Duo", 'Màn hình khóa', "Apple Watch"],

    mix_h2='Cắm vào mixer,<br><em>thành bộ hiệu ứng và máy ghi âm</em>',
    mixers=[("Allen &amp; Heath Xone:96", 'Kết nối ngay'), ('Pioneer DJ dòng DJM', 'Dùng sau khi cài đặt')],

    news_h2='Tin phát hành <em>sớm nhất</em>',
    msgs={'ok': 'Đã đăng ký. Chúng tôi sẽ gửi email khi có tin mới.', 'exists': 'Email này đã đăng ký rồi.', 'invalid': 'Vui lòng kiểm tra lại địa chỉ email.', 'consent': 'Bạn cần đồng ý nhận email để đăng ký.', 'error': 'Hiện chưa thể đăng ký. Vui lòng thử lại sau hoặc gửi email đến admin@trailmagic.co.kr.'},
    hp='Trang web', email_label='Email', placeholder='Địa chỉ email', submit='Đăng ký',
    consent='Tôi từ 16 tuổi trở lên và đồng ý nhận email cập nhật của maki. Dữ liệu được thu thập và thời gian lưu giữ có trong <a href="{privacy}#newsletter">Chính sách quyền riêng tư (tiếng Anh)</a>. Bạn có thể hủy đăng ký bất cứ lúc nào.',

    foot_aria='Menu chân trang', foot_support='Hỗ trợ (tiếng Anh)', foot_privacy='Chính sách quyền riêng tư (tiếng Anh)',
    slogan="maki. Your live set navigator.",
    legal='© 2026 Trail Magic · Minkyu Lee. Allen &amp; Heath, Xone, Pioneer DJ và DJM là nhãn hiệu của chủ sở hữu tương ứng; maki không liên kết với các công ty này. App Store, iPhone, iPad và Apple Watch là nhãn hiệu của Apple Inc.',
))

# ───────────────────────── ไทย
LANGS.append(dict(
    code='th', path='/th/', html_lang='th', hreflang='th', og_locale='th_TH', currency='THB',
    name='ไทย', short='TH', lang_label='ภาษา', img="en",
    title='maki — ตัวนำทางเซ็ตไลฟ์ของคุณ · ตัวจับเวลา DJ, FX, บันทึกเสียง | Trail Magic',
    desc='ไม่ต้องพกตัวจับเวลา เครื่องบันทึก หรือเครื่องเอฟเฟกต์ เวลาที่เหลือ แทร็กที่เหลือ ตารางเวลา FX และการบันทึกเสียง ครบใน iPhone เครื่องเดียว',
    og_title='maki — ตัวนำทางเซ็ตไลฟ์ของคุณ',
    og_desc='ไม่ต้องพกตัวจับเวลา เครื่องบันทึก หรือเครื่องเอฟเฟกต์',
    ld_desc='ตัวนำทางเซ็ตไลฟ์ของคุณ: เวลาที่เหลือ แทร็กที่เหลือ ตารางเวลา FX การบันทึกเสียง และประวัติเซ็ต ในแอปเดียว',
    skip='ข้ามไปยังเนื้อหา', home_aria='หน้าแรก maki', nav_aria='เมนูหลัก',
    nav=[("#features", 'ฟีเจอร์'), ("#mixer", 'มิกเซอร์'), ("#news", 'ข่าวสาร')],
    get='ดาวน์โหลด',

    eyebrow='ตัวนำทางเซ็ตไลฟ์ของคุณ',
    h1='ไม่ต้องพกตัวจับเวลา<br>เครื่องบันทึก <em>หรือเครื่องเอฟเฟกต์</em>',
    cta_store='ดาวน์โหลดบน App Store', cta_news='รับข่าวการเปิดตัว',
    dial=dict(aria='หน้าจอตัวจับเวลา maki: เหลือ 57:50 อีกประมาณ 15 แทร็ก',
              capsule='เหลืออีกประมาณ {n} แทร็ก', set='เซ็ต 120 นาที', mixer="Xone:96"),

    facts_aria='ตัวเลขที่ maki แสดง',
    facts=[('57:50', 'เวลาที่เหลือ'), ('<small>ประมาณ</small>15<small>แทร็ก</small>', 'คำนวณตามจังหวะของคุณ'), ('+02:10', 'เวลาที่เกินกำหนด'), ('23:30', 'คิวของคุณ')],

    features_aria='ฟีเจอร์',
    f=[
        dict(key='timer', h3='เวลาที่เหลือ<br><em>และแทร็กที่เหลือ</em>',
             alt='ตัวจับเวลา maki: เหลือ 57:50 อีกประมาณ 15 แทร็ก'),
        dict(key='over', h3='เซ็ตยาวเกินเวลา<br><em>ก็รู้ว่าเกินไปเท่าไร</em>',
             alt='ตัวจับเวลาที่เกินกำหนด: +02:10 แทร็กสุดท้าย'),
        dict(key='timetable', h3='เวลาที่เปลี่ยน<br><em>ตามตารางเวลา</em>',
             alt='ตารางเวลา maki: คิวของฉัน 23:30–01:00 เริ่มเซ็ตจากช่วงเวลานี้'),
        dict(key='fx', frames=6, h3='ไม่ต้องมีเอฟเฟกต์<br><em>ใช้ FX ด้วยมือถือ</em>',
             alt='maki FX: หน้าจอ DELAY, REVERB, FLANGER, FILTER, CRUSH และ ROLL สลับกัน'),
        dict(key='rec', h3='ไม่ต้องมีเครื่องบันทึก<br><em>อัดเสียงด้วยมือถือ</em>',
             alt='การบันทึกเสียงของ maki: 00:06:57 รูปคลื่นแบบเรียลไทม์และระดับสัญญาณเข้า'),
        dict(key='history', h3='ย้อนดูเซ็ต<br><em>ของคืนนี้</em>',
             alt='ประวัติของ maki: เซ็ตวันที่ 2 ธันวาคม และไทม์ไลน์'),
    ],
    devices=["iPhone", "iPad", "iPhone Duo", 'หน้าจอล็อก', "Apple Watch"],

    mix_h2='เสียบเข้ามิกเซอร์<br><em>ก็เป็นทั้งเอฟเฟกต์และเครื่องบันทึก</em>',
    mixers=[("Allen &amp; Heath Xone:96", 'เชื่อมต่อได้ทันที'), ('Pioneer DJ ซีรีส์ DJM', 'ใช้ได้หลังตั้งค่า')],

    news_h2='รับข่าวการเปิดตัว<em>ก่อนใคร</em>',
    msgs={'ok': 'สมัครรับข่าวแล้ว เราจะส่งอีเมลเมื่อมีข่าวใหม่', 'exists': 'อีเมลนี้สมัครไว้แล้ว', 'invalid': 'โปรดตรวจสอบอีเมลอีกครั้ง', 'consent': 'โปรดยินยอมรับอีเมลเพื่อสมัคร', 'error': 'ตอนนี้ยังสมัครไม่ได้ โปรดลองใหม่ภายหลังหรืออีเมลไปที่ admin@trailmagic.co.kr'},
    hp='เว็บไซต์', email_label='อีเมล', placeholder='ที่อยู่อีเมล', submit='สมัคร',
    consent='ฉันอายุ 16 ปีขึ้นไปและยินยอมรับอีเมลอัปเดตของ maki ข้อมูลที่เก็บและระยะเวลาการเก็บอยู่ใน<a href="{privacy}#newsletter">นโยบายความเป็นส่วนตัว (ภาษาอังกฤษ)</a> ยกเลิกการสมัครได้ทุกเมื่อ',

    foot_aria='เมนูท้ายหน้า', foot_support='ช่วยเหลือ (ภาษาอังกฤษ)', foot_privacy='นโยบายความเป็นส่วนตัว (ภาษาอังกฤษ)',
    slogan="maki. Your live set navigator.",
    legal='© 2026 Trail Magic · Minkyu Lee. Allen &amp; Heath, Xone, Pioneer DJ และ DJM เป็นเครื่องหมายการค้าของเจ้าของแต่ละราย maki ไม่มีความเกี่ยวข้องกับบริษัทเหล่านี้ และ App Store, iPhone, iPad และ Apple Watch เป็นเครื่องหมายการค้าของ Apple Inc.',
))

# ───────────────────────── हिन्दी
LANGS.append(dict(
    code='hi', path='/hi/', html_lang='hi', hreflang='hi', og_locale='hi_IN', currency='INR',
    name='हिन्दी', short='HI', lang_label='भाषा', img="en",
    title='maki — आपके लाइव सेट का नेविगेटर · DJ टाइमर, FX और रिकॉर्डर | Trail Magic',
    desc='टाइमर, रिकॉर्डर और FX यूनिट साथ ले जाने की ज़रूरत नहीं। बचा हुआ समय, बचे हुए ट्रैक, समय-सारणी, FX और रिकॉर्डिंग, सब आपके iPhone पर।',
    og_title='maki — आपके लाइव सेट का नेविगेटर',
    og_desc='टाइमर, रिकॉर्डर और FX यूनिट साथ ले जाने की ज़रूरत नहीं।',
    ld_desc='आपके लाइव सेट का नेविगेटर: बचा हुआ समय, बचे हुए ट्रैक, समय-सारणी, FX, रिकॉर्डिंग और सेट का इतिहास, एक ही ऐप में।',
    skip='सामग्री पर जाएँ', home_aria='maki होम', nav_aria='मुख्य मेनू',
    nav=[("#features", 'सुविधाएँ'), ("#mixer", 'मिक्सर'), ("#news", 'समाचार')],
    get='पाएँ',

    eyebrow='आपके लाइव सेट का नेविगेटर',
    h1='टाइमर, रिकॉर्डर और FX यूनिट<br><em>साथ ले जाने की ज़रूरत नहीं।</em>',
    cta_store='App Store से डाउनलोड करें', cta_news='रिलीज़ की ख़बरें पाएँ',
    dial=dict(aria='maki टाइमर: 57:50 बाकी, लगभग 15 ट्रैक बाकी',
              capsule='लगभग {n} ट्रैक बाकी', set='120 मिनट का सेट', mixer="Xone:96"),

    facts_aria='maki जो संख्याएँ दिखाता है',
    facts=[('57:50', 'बचा हुआ समय'), ('<small>लगभग</small>15<small>ट्रैक बाकी</small>', 'आपकी रफ़्तार से'), ('+02:10', 'तय समय से ज़्यादा'), ('23:30', 'आपकी बारी')],

    features_aria='सुविधाएँ',
    f=[
        dict(key='timer', h3='बचा हुआ समय,<br><em>बचे हुए ट्रैक भी</em>',
             alt='maki टाइमर: 57:50 बाकी, लगभग 15 ट्रैक बाकी'),
        dict(key='over', h3='सेट लंबा चला?<br><em>देखें कितना ज़्यादा</em>',
             alt='तय समय से आगे टाइमर: +02:10, आख़िरी ट्रैक'),
        dict(key='timetable', h3='समय-सारणी के साथ<br><em>बदलता समय</em>',
             alt='maki समय-सारणी: मेरी बारी 23:30–01:00, इसी स्लॉट से सेट शुरू करें'),
        dict(key='fx', frames=6, h3='FX,<br><em>बिना FX यूनिट के</em>',
             alt='maki FX: DELAY, REVERB, FLANGER, FILTER, CRUSH और ROLL स्क्रीन बारी-बारी से'),
        dict(key='rec', h3='रिकॉर्डिंग,<br><em>बिना रिकॉर्डर के</em>',
             alt='maki रिकॉर्डिंग: 00:06:57, लाइव वेवफ़ॉर्म और इनपुट लेवल'),
        dict(key='history', h3='आज रात का सेट<br><em>फिर से देखें</em>',
             alt='maki इतिहास: 2 दिसंबर का सेट और उसकी टाइमलाइन'),
    ],
    devices=["iPhone", "iPad", "iPhone Duo", 'लॉक स्क्रीन', "Apple Watch"],

    mix_h2='मिक्सर से जोड़ें,<br><em>FX यूनिट भी, रिकॉर्डर भी</em>',
    mixers=[("Allen &amp; Heath Xone:96", 'सीधे जुड़ता है'), ('Pioneer DJ DJM सीरीज़', 'सेटअप के बाद')],

    news_h2='रिलीज़ की ख़बरें <em>सबसे पहले</em>',
    msgs={'ok': 'आपने सदस्यता ले ली है। कुछ नया होने पर हम ईमेल करेंगे।', 'exists': 'यह ईमेल पहले से सदस्य है।', 'invalid': 'कृपया अपना ईमेल पता जाँचें।', 'consent': 'सदस्यता के लिए ईमेल पाने की सहमति ज़रूरी है।', 'error': 'अभी सदस्यता नहीं हो सकी। बाद में फिर कोशिश करें या admin@trailmagic.co.kr पर ईमेल करें।'},
    hp='वेबसाइट', email_label='ईमेल', placeholder='ईमेल पता', submit='सदस्यता लें',
    consent='मेरी उम्र 16 साल या उससे ज़्यादा है और मैं maki के अपडेट ईमेल पाने के लिए सहमत हूँ। हम कौन-सी जानकारी लेते हैं और कब तक रखते हैं, यह <a href="{privacy}#newsletter">गोपनीयता नीति (अंग्रेज़ी)</a> में है। आप कभी भी सदस्यता छोड़ सकते हैं।',

    foot_aria='फ़ुटर मेनू', foot_support='सहायता (अंग्रेज़ी)', foot_privacy='गोपनीयता नीति (अंग्रेज़ी)',
    slogan="maki. Your live set navigator.",
    legal='© 2026 Trail Magic · Minkyu Lee. Allen &amp; Heath, Xone, Pioneer DJ और DJM अपने-अपने मालिकों के ट्रेडमार्क हैं; maki का इन कंपनियों से कोई संबंध नहीं है। App Store, iPhone, iPad और Apple Watch, Apple Inc. के ट्रेडमार्क हैं।',
))

# ───────────────────────── العربية
LANGS.append(dict(
    code='ar', path='/ar/', html_lang='ar', hreflang='ar', og_locale='ar_AR', currency='SAR',
    name='العربية', short='AR', lang_label='اللغة', img="en", dir='rtl',
    title='maki — مرشدك في السِت المباشر · مؤقت DJ ومؤثرات FX ومسجّل | Trail Magic',
    desc='لا مؤقت ولا مسجّل ولا وحدة مؤثرات تحملها. الوقت المتبقي والمقاطع المتبقية والجدول الزمني ومؤثرات FX والتسجيل، كلها على iPhone.',
    og_title='maki — مرشدك في السِت المباشر',
    og_desc='لا مؤقت ولا مسجّل ولا وحدة مؤثرات تحملها.',
    ld_desc='مرشدك في السِت المباشر: الوقت المتبقي والمقاطع المتبقية والجدول الزمني ومؤثرات FX والتسجيل وسجل السِتات في تطبيق واحد.',
    skip='انتقل إلى المحتوى', home_aria='الصفحة الرئيسية لـ maki', nav_aria='القائمة الرئيسية',
    nav=[("#features", 'الميزات'), ("#mixer", 'المكسرات'), ("#news", 'الأخبار')],
    get='تنزيل',

    eyebrow='مرشدك في السِت المباشر',
    h1='لا مؤقت ولا مسجّل<br><em>ولا وحدة مؤثرات تحملها.</em>',
    cta_store='نزّله من App Store', cta_news='تلقَّ أخبار الإصدارات',
    dial=dict(aria='مؤقت maki: متبقٍ 57:50، ونحو 15 مقطعًا',
              capsule='يتبقى نحو {n} مقطعًا', set='سِت 120 دقيقة', mixer="Xone:96"),

    facts_aria='الأرقام التي يعرضها maki',
    facts=[('57:50', 'الوقت المتبقي'), ('<small>نحو</small>15<small>مقطعًا</small>', 'حسب إيقاعك'), ('<bdi dir="ltr">+02:10</bdi>', 'الوقت الزائد'), ('23:30', 'دورك')],

    features_aria='الميزات',
    f=[
        dict(key='timer', h3='الوقت المتبقي<br><em>والمقاطع المتبقية</em>',
             alt='مؤقت maki: متبقٍ 57:50، ونحو 15 مقطعًا'),
        dict(key='over', h3='طال السِت؟<br><em>اعرف كم تجاوزت</em>',
             alt='مؤقت تجاوز الموعد: \u200e+02:10\u200f، آخر مقطع'),
        dict(key='timetable', h3='أوقات<br><em>تتبع الجدول الزمني</em>',
             alt='جدول maki الزمني: دوري 23:30–01:00، ابدأ السِت من هذه الفترة'),
        dict(key='fx', frames=6, h3='مؤثرات FX<br><em>بلا وحدة مؤثرات</em>',
             alt='maki FX: تتبدّل شاشات DELAY وREVERB وFLANGER وFILTER وCRUSH وROLL'),
        dict(key='rec', h3='التسجيل<br><em>بلا جهاز تسجيل</em>',
             alt='تسجيل maki: 00:06:57، شكل موجي مباشر ومستوى الإدخال'),
        dict(key='history', h3='استعد<br><em>سِت الليلة</em>',
             alt='سجل maki: سِت 2 ديسمبر وخطه الزمني'),
    ],
    devices=["iPhone", "iPad", "iPhone Duo", 'شاشة القفل', "Apple Watch"],

    mix_h2='وصّله بالمكسر<br><em>يصبح وحدة مؤثرات ومسجّلًا</em>',
    mixers=[("Allen &amp; Heath Xone:96", 'اتصال مباشر'), ('سلسلة DJM من Pioneer DJ', 'بعد الإعداد')],

    news_h2='أخبار الإصدارات <em>أولًا</em>',
    msgs={'ok': 'تم الاشتراك. سنراسلك عندما تكون هناك أخبار.', 'exists': 'هذا البريد مشترك بالفعل.', 'invalid': 'يُرجى التحقق من عنوان بريدك الإلكتروني.', 'consent': 'يُرجى الموافقة على تلقي الرسائل للاشتراك.', 'error': 'تعذّر الاشتراك الآن. حاول لاحقًا أو راسل admin@trailmagic.co.kr.'},
    hp='الموقع', email_label='البريد الإلكتروني', placeholder='عنوان البريد الإلكتروني', submit='اشترك',
    consent='عمري 16 عامًا أو أكثر وأوافق على تلقي رسائل تحديثات maki. البيانات التي نجمعها ومدة الاحتفاظ بها موضحة في <a href="{privacy}#newsletter">سياسة الخصوصية (بالإنجليزية)</a>. يمكنك إلغاء الاشتراك في أي وقت.',

    foot_aria='قائمة التذييل', foot_support='الدعم (بالإنجليزية)', foot_privacy='سياسة الخصوصية (بالإنجليزية)',
    slogan="maki. Your live set navigator.",
    legal='© 2026 Trail Magic · Minkyu Lee. Allen &amp; Heath وXone وPioneer DJ وDJM علامات تجارية لمالكيها، وmaki غير تابع لهذه الشركات. وApp Store وiPhone وiPad وApple Watch علامات تجارية لشركة Apple Inc.',
))
