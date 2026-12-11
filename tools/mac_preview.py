"""Mac preview landing pages and homepage links. Release metadata is shared by both languages."""
import html
import json
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://maki.trailmagic.co.kr"
STORE = "https://apps.apple.com/app/id6826535242"
EMAIL = "admin@trailmagic.co.kr"

HOME_LABELS = {
    "ko": "Mac용 프리뷰", "en": "Mac preview", "ja": "Macプレビュー版",
    "zh-hans": "Mac 预览版", "zh-hant": "Mac 預覽版", "fr": "Aperçu pour Mac",
    "es": "Versión preliminar para Mac", "de": "Mac-Vorschau", "it": "Anteprima per Mac",
    "pt-br": "Prévia para Mac", "nl": "Preview voor Mac", "id": "Pratinjau Mac",
    "ms": "Pratonton Mac", "vi": "Bản xem trước cho Mac", "th": "รุ่นพรีวิวสำหรับ Mac",
    "hi": "Mac प्रीव्यू", "ar": "نسخة معاينة لـ Mac",
}

COPY = {
    "ko": {
        "path": "/mac/", "home": "/", "title": "maki for Mac — 프리뷰 다운로드",
        "description": "Apple silicon Mac용 maki 프리뷰. macOS 15 이상에서 사용할 수 있는 초기 버전입니다.",
        "skip": "본문으로 건너뛰기", "nav": "주요 메뉴", "home_label": "maki 홈",
        "eyebrow": "Mac용 프리뷰", "lede": "Apple silicon Mac에서 만나는 maki의 초기 프리뷰입니다.",
        "version": "버전", "platform": "지원 Mac", "system": "운영체제", "minimum": "macOS {version} 이상",
        "download": "Mac 프리뷰 다운로드", "pending": "다운로드 준비 중", "pending_line": "다운로드 파일을 준비하고 있습니다.",
        "file": "ZIP 파일", "install": "설치하기",
        "install_line": "ZIP 파일의 압축을 풀고 앱을 응용 프로그램 폴더로 옮겨 실행하세요.",
        "preview_title": "설치 전 확인해 주세요",
        "preview_line": "정식 출시 전 프리뷰입니다. 기능과 안정성은 계속 개선하고 있습니다.",
        "signing_line": "개발자 ID 서명과 Apple 공증을 거치지 않은 버전입니다. macOS가 실행을 차단할 수 있습니다.",
        "checksum": "파일 확인용 SHA-256", "feedback": "사용 의견과 오류 제보",
        "feedback_line": "사용 중 발견한 문제와 의견을 알려 주세요.",
        "ios": "iPhone · iPad용 앱은 App Store에서", "support": "지원", "privacy": "개인정보 처리방침",
    },
    "en": {
        "path": "/en/mac/", "home": "/en/", "title": "maki for Mac — Preview download",
        "description": "An early maki preview for Apple silicon Mac. Requires macOS 15 or later.",
        "skip": "Skip to content", "nav": "Main navigation", "home_label": "maki home",
        "eyebrow": "Mac preview", "lede": "An early preview of maki for your Apple silicon Mac.",
        "version": "Version", "platform": "Supported Mac", "system": "Operating system", "minimum": "macOS {version} or later",
        "download": "Download Mac preview", "pending": "Download coming soon", "pending_line": "The download is being prepared.",
        "file": "ZIP file", "install": "Install the preview",
        "install_line": "Unzip the download, move the app to your Applications folder, then open it.",
        "preview_title": "Before you install",
        "preview_line": "This is a preview ahead of a full release. Features and stability are still being improved.",
        "signing_line": "This version is not Developer ID signed or notarized by Apple. macOS may block it from opening.",
        "checksum": "SHA-256 file checksum", "feedback": "Feedback and bug reports",
        "feedback_line": "Tell us what works for you and what needs attention.",
        "ios": "Get the iPhone and iPad app on the App Store", "support": "Support", "privacy": "Privacy",
    },
}


def release_metadata():
    release = json.loads((ROOT / "tools/mac_release.json").read_text(encoding="utf-8"))
    if release["architecture"] != "Apple silicon" or release["minimum_macos"] != "15":
        raise ValueError("Review the Mac preview copy before changing system requirements")
    # A pending artifact must never produce a guessed or broken public download link.
    url = release.get("artifact_url")
    if url:
        parsed = urlparse(url)
        if (parsed.scheme != "https" or parsed.netloc != "github.com" or parsed.query or parsed.fragment
                or not parsed.path.startswith("/trailmagic-studio/")
                or "/releases/download/" not in parsed.path or not parsed.path.endswith(".zip")):
            raise ValueError("Use the uploaded GitHub release ZIP's permanent HTTPS URL")
        checksum = release.get("artifact_sha256") or ""
        if len(checksum) != 64 or any(c not in "0123456789abcdef" for c in checksum):
            raise ValueError("The release download requires its SHA-256 checksum")
        if not isinstance(release.get("artifact_bytes"), int) or release["artifact_bytes"] <= 0:
            raise ValueError("The release download requires its actual byte size")
    if release["developer_id_signed"] or release["notarized"]:
        raise ValueError("Update the signing notice when signed/notarized distribution is ready")
    return release


def home_link(language, relative_root):
    path = "mac/" if language == "ko" else "en/mac/"
    return relative_root + path, HOME_LABELS[language]


def page(language, release):
    c = COPY[language]
    escape = lambda value: html.escape(str(value), quote=True)
    prefix = "../" if language == "ko" else "../../"
    home = prefix if language == "ko" else prefix + "en/"
    support = prefix + ("support/" if language == "ko" else "en/support/")
    privacy = prefix + ("privacy/" if language == "ko" else "en/privacy/")
    url = SITE + c["path"]
    version = escape(release["version"])
    if release.get("artifact_url"):
        download = ('<a class="btn-blue btn-lg" href="' + escape(release["artifact_url"]) + '" rel="noopener">'
                    + escape(c["download"]) + '</a>')
        detail = c["file"] + " · " + format(release["artifact_bytes"] / 1_000_000, ".1f") + " MB"
        checksum = ('<details class="mac-checksum"><summary>' + escape(c["checksum"]) + '</summary><code>'
                    + escape(release["artifact_sha256"]) + '</code></details>')
        install = ('<section class="mac-install" aria-labelledby="install-title"><h2 id="install-title">'
                   + escape(c["install"]) + '</h2><p>' + escape(c["install_line"]) + '</p></section>')
    else:
        download = '<button class="btn-blue btn-lg" type="button" disabled>' + escape(c["pending"]) + '</button>'
        detail, checksum, install = c["pending_line"], "", ""
    return f'''<!doctype html>
<html lang="{language}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{escape(c["title"])}</title>
  <meta name="description" content="{escape(c["description"])}">
  <link rel="canonical" href="{url}">
  <link rel="alternate" hreflang="ko" href="{SITE}/mac/">
  <link rel="alternate" hreflang="en" href="{SITE}/en/mac/">
  <link rel="alternate" hreflang="x-default" href="{SITE}/en/mac/">
  <meta name="theme-color" content="#000000">
  <meta name="color-scheme" content="dark">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="maki / Trail Magic">
  <meta property="og:title" content="{escape(c["title"])}">
  <meta property="og:description" content="{escape(c["description"])}">
  <meta property="og:url" content="{url}">
  <link rel="icon" type="image/png" sizes="32x32" href="{prefix}assets/img/favicon-32.png">
  <link rel="stylesheet" href="{prefix}assets/next.css?v=125">
  <link rel="stylesheet" href="{prefix}assets/mac.css?v=1">
</head>
<body class="mac-page">
  <a class="skip" href="#main">{escape(c["skip"])}</a>
  <header class="site-header ln">
    <div class="ln-bar">
      <a class="ln-name" href="{home}" aria-label="{escape(c["home_label"])}">maki</a>
      <nav class="ln-menu" aria-label="{escape(c["nav"])}">
        <a class="ln-link" href="{prefix}mac/" lang="ko" hreflang="ko"{' aria-current="page"' if language == 'ko' else ''}>한국어</a>
        <a class="ln-link" href="{prefix}en/mac/" lang="en" hreflang="en"{' aria-current="page"' if language == 'en' else ''}>English</a>
      </nav>
    </div>
  </header>
  <main class="wrap mac-main" id="main">
    <section class="mac-intro" aria-labelledby="mac-title">
      <p class="mac-eyebrow">{escape(c["eyebrow"])} · {version}</p>
      <h1 id="mac-title">maki for Mac.</h1>
      <p class="mac-lede">{escape(c["lede"])}</p>
      <dl class="mac-specs">
        <div><dt>{escape(c["version"])}</dt><dd>{version}</dd></div>
        <div><dt>{escape(c["platform"])}</dt><dd>Apple silicon</dd></div>
        <div><dt>{escape(c["system"])}</dt><dd>{escape(c["minimum"].format(version=release["minimum_macos"]))}</dd></div>
      </dl>
      <div class="mac-download">{download}<p>{escape(detail)}</p></div>
      {checksum}
    </section>
    <aside class="mac-notice" aria-labelledby="preview-title">
      <h2 id="preview-title">{escape(c["preview_title"])}</h2>
      <p>{escape(c["preview_line"])}</p>
      <p>{escape(c["signing_line"])}</p>
    </aside>
    {install}
    <section class="mac-feedback" aria-labelledby="feedback-title">
      <h2 id="feedback-title">{escape(c["feedback"])}</h2>
      <p>{escape(c["feedback_line"])} <a href="mailto:{EMAIL}?subject=maki%20Mac%20{version}">{EMAIL}</a></p>
    </section>
    <p class="mac-ios"><a href="{STORE}" rel="noopener">{escape(c["ios"])}</a></p>
  </main>
  <footer class="site-footer"><div class="wrap foot-row">
    <p class="foot-copy">maki · Trail Magic</p>
    <nav aria-label="{escape(c["nav"])}"><a href="{support}">{escape(c["support"])}</a><a href="{privacy}">{escape(c["privacy"])}</a></nav>
  </div></footer>
</body>
</html>
'''


def build():
    release = release_metadata()
    for language, copy in COPY.items():
        target = ROOT / copy["path"].strip("/") / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page(language, release), encoding="utf-8")
        print("wrote", target.relative_to(ROOT))


if __name__ == "__main__":
    build()
