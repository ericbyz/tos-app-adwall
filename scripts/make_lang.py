#!/usr/bin/env python3
"""Generate adwall.lang for the TOS App Center (26 locales).

TOS 7.0 baseline ships 14 languages; TOS 7.1 documents a 26-language set.
We generate all 26 so the app displays correctly on both. Sections present
must never have empty name/auth/descript (review rule 8.5) — untranslated
languages are filled with English. Output: UTF-8 without BOM, LF endings.
"""
NAME_EN = "AdWall"
AUTHOR = "ericbyz"
DESC_EN = (
    "Lightweight LAN DNS ad-blocker: sinks advertising and tracking domains "
    "(hosts and AdGuard-syntax blocklists, refreshed at runtime) with a "
    "Chinese-first web panel featuring live query logs, per-source blocklist "
    "management, a whitelist and hot-reload settings. Floating window inside "
    "the TOS desktop; the DNS service listens on port 53."
)
NOTE_EN = "1. Original app developed for the TOS App Center."
NOTE_ZH = "1. 为 TOS 应用中心原创开发的应用。"

# (locale, native name, native description) — English fallback for the rest
PRIMARY = [
    ("zh-cn", "AdWall 局域网广告过滤",
     "轻量级局域网 DNS 广告过滤：拦截广告与跟踪域名（支持 hosts 与 AdGuard 语法块表，"
     "运行时可更新），提供中文优先的管理面板，含实时查询日志、块表管理、白名单与热生效设置。"
     "悬浮窗内嵌于 TOS 桌面，DNS 服务监听 53 端口。"),
    ("zh-hk", "AdWall 局域網廣告過濾",
     "輕量級局域網 DNS 廣告過濾：攔截廣告與跟蹤域名（支持 hosts 與 AdGuard 語法塊表，"
     "運行時可更新），提供中文優先的管理面板，含實時查詢日誌、塊表管理、白名單與熱生效設置。"
     "懸浮窗內嵌於 TOS 桌面，DNS 服務監聽 53 端口。"),
]

NATIVE = {
    "ko-kr": "가벼운 LAN DNS 광고 차단기입니다. 광고·추적 도메인(hosts 및 AdGuard 구문 차단 목록, 실시간 갱신)을 싱크홀 처리하고, 실시간 쿼리 로그·차단 목록 관리·화이트리스트·즉시 적용 설정을 갖춘 웹 패널을 제공합니다. TOS 데스크톱에 플로팅 창으로 표시되며 DNS 서비스는 53 포트에서 실행됩니다.",
    "ja-jp": "軽量な LAN DNS 広告ブロッカー。広告・トラッキング域名(hosts および AdGuard 構文のブロックリスト、実行時に更新)をシンクホールし、リアルタイム照会ログ・ブロックリスト管理・ホワイトリスト・即時反映の設定を備えた Web パネルを提供します。TOS デスクトップにフローティングウィンドウで組み込まれ、DNS サービスは 53 番ポートで待ち受けます。",
    "de-de": "Leichter LAN-DNS-Werbeblocker: Versenkt Werbe- und Tracking-Domains (Hosts- und AdGuard-Syntax-Blocklisten, Laufzeit-Aktualisierung) und bietet ein Webpanel mit Live-Abfrageprotokoll, Blocklisten-Verwaltung, Whitelist und sofort wirksamen Einstellungen. Schwebendes Fenster im TOS-Desktop; der DNS-Dienst lauscht auf Port 53.",
    "fr-fr": "Bloqueur de publicités DNS léger pour LAN : neutralise les domaines publicitaires et de suivi (listes hosts et syntaxe AdGuard, mises à jour à l'exécution) avec un panneau web offrant journaux de requêtes en direct, gestion des listes, liste blanche et réglages appliqués à chaud. Fenêtre flottante dans le bureau TOS ; le service DNS écoute sur le port 53.",
    "it-it": "Bloccatore di annunci DNS leggero per LAN: sinkhole dei domini pubblicitari e di tracciamento (liste hosts e sintassi AdGuard, aggiornate a runtime) con pannello web con log delle query in tempo reale, gestione delle liste, whitelist e impostazioni a caldo. Finestra flottante nel desktop TOS; il servizio DNS ascolta sulla porta 53.",
    "es-es": "Bloqueador de anuncios DNS ligero para LAN: hunde dominios de publicidad y rastreo (listas hosts y sintaxis AdGuard, actualizadas en ejecución) con un panel web con registros de consultas en vivo, gestión de listas, lista blanca y ajustes aplicados al instante. Ventana flotante en el escritorio TOS; el servicio DNS escucha en el puerto 53.",
    "hu-hu": "Könnyű LAN DNS hirdetésblokkoló: elnyeli a hirdető és követő domaineket (hosts és AdGuard szintaxisú listák, futásidejű frissítés), webes panellel: élő lekérdezési napló, listakezelés, fehérlista és azonnal érvényes beállítások. Lebegő ablak a TOS asztalon; a DNS szolgáltatás a 53-as portot használja.",
    "pl-pl": "Lekki bloker reklam DNS dla sieci LAN: zatrzymuje domeny reklamowe i śledzące (listy hosts i składnia AdGuard, aktualizowane w trakcie pracy) z panelem webowym: logi zapytań na żywo, zarządzanie listami, biała lista i ustawienia działające od razu. Okno pływające w pulpicie TOS; usługa DNS nasłuchuje na porcie 53.",
    "tr-tr": "Hafif LAN DNS reklam engelleyici: reklam ve izleme alan adlarını (hosts ve AdGuard sözdizimli listeler, çalışma anında güncellenir) batırır; canlı sorgu günlüğü, liste yönetimi, beyaz liste ve anında geçerli ayarlar sunan web paneline sahiptir. TOS masaüstünde yüzen pencere; DNS servisi 53. portu dinler.",
    "ru-ru": "Лёгкий DNS-блокировщик рекламы для локальной сети: отправляет рекламные и трекинговые домены в «чёрную дыру» (списки hosts и синтаксиса AdGuard, обновляются на ходу) с веб-панелью: журнал запросов в реальном времени, управление списками, белый список и мгновенно применяемые настройки. Плавающее окно в рабочем столе TOS; служба DNS слушает порт 53.",
    "pt-pt": "Bloqueador de anúncios DNS leve para LAN: afunda domínios de publicidade e rastreamento (listas hosts e sintaxe AdGuard, atualizadas em execução) com painel web com registos de consultas em direto, gestão de listas, lista branca e definições aplicadas de imediato. Janela flutuante no ambiente de trabalho TOS; o serviço DNS escuta no porto 53.",
    "cs-cz": "Lehký DNS blokátor reklam pro LAN: pohltí reklamní a sledující domény (listy hosts a syntaxe AdGuard, aktualizace za běhu) s webovým panelem: živý protokol dotazů, správa seznamů, bílá lista a okamžitě platná nastavení. Plovoucí okno v ploše TOS; služba DNS naslouchá na portu 53.",
    "da-dk": "Letvægts DNS-reklameblokering til LAN: sænker reklame- og sporingsdomæner (hosts- og AdGuard-syntaks-lister, opdateret under kørsel) med webpanel med live forespørgselslog, listestyring, hvidliste og øjeblikkeligt virkende indstillinger. Flydende vindue i TOS-skrivebordet; DNS-tjenesten lytter på port 53.",
    "nl-nl": "Lichte LAN-DNS-advertentieblokker: laat advertentie- en trackingdomeinen wegzakken (hosts- en AdGuard-syntaxlijsten, tijdens runtime bijgewerkt) met een webpaneel met live querylog, lijstbeheer, whitelist en direct werkende instellingen. Zwevend venster in het TOS-bureaublad; de DNS-service luistert op poort 53.",
    "nb-no": "Lett DNS-annonsblokkerer for LAN: senker reklame- og sporingsdomener (hosts- og AdGuard-syntakslister, oppdatert under kjøring) med webpanel med sanntids spørringslogg, listeadministrasjon, hvitliste og øyeblikkelig gyldige innstillinger. Flytende vindu i TOS-skrivebordet; DNS-tjenesten lytter på port 53.",
    "sv-se": "Lätt DNS-reklamblockerare för LAN: sänker reklam- och spårningsdomäner (hosts- och AdGuard-syntaxlistor, uppdateras vid körning) med webbpanel med livefrågelogg, listhantering, vitlista och omedelbart gällande inställningar. Flytande fönster i TOS-skrivbordet; DNS-tjänsten lyssnar på port 53.",
    "el-gr": "Ελαφρύς αποκλειστής διαφημίσεων DNS για LAN: βυθίζει διαφημιστικά και παρακολούθησης domain (λίστες hosts και σύνταξης AdGuard, ενημέρωση κατά την εκτέλεση) με web πάνελ: ζωντανό ημερολόγιο ερωτημάτων, διαχείριση λιστών, whitelist και άμεσα ισχύουσες ρυθμίσεις. Αιωρούμενο παράθυρο στην επιφάνεια εργασίας TOS; η υπηρεσία DNS ακούει στη θύρα 53.",
    "ro-ro": "Blocant de reclame DNS ușor pentru LAN: scufundă domeniile publicitare și de urmărire (liste hosts și sintaxă AdGuard, actualizate în timpul rulării) cu panou web cu jurnal de interogări în timp real, gestionarea listelor, listă albă și setări aplicate instant. Fereastră flotantă în desktopul TOS; serviciul DNS ascultă pe portul 53.",
    "th-th": "ตัวบล็อกโฆษณา DNS ขนาดเบาสำหรับ LAN: ดูดกลืนโดเมนโฆษณาและการติดตาม (ลิสต์ hosts และไวยากรณ์ AdGuard อัปเดตขณะทำงาน) พร้อมแผงเว็บที่มีบันทึกการสืบค้นแบบสด การจัดการลิสต์ ไวท์ลิสต์ และการตั้งค่าที่มีผลทันที หน้าต่างลอยในเดสก์ท็อป TOS บริการ DNS ฟังพอร์ต 53",
    "vi-vn": "Trình chặn quảng cáo DNS nhẹ cho LAN: chìm các tên miền quảng cáo và theo dõi (danh sách hosts và cú pháp AdGuard, cập nhật khi chạy) cùng bảng điều khiển web có nhật ký truy vấn trực tiếp, quản lý danh sách, danh sách trắng và cài đặt có hiệu lực ngay. Cửa sổ nổi trong desktop TOS; dịch vụ DNS lắng nghe cổng 53.",
    "id-id": "Pemblokir iklan DNS LAN yang ringan: menenggelamkan domain iklan dan pelacakan (daftar hosts dan sintaks AdGuard, diperbarui saat berjalan) dengan panel web berisi log kueri langsung, manajemen daftar, daftar putih, dan pengaturan yang langsung berlaku. Jendela mengambang di desktop TOS; layanan DNS mendengarkan port 53.",
    "ar-sa": "حاصد إعلانات DNS خفيف للشبكة المحلية: يُسقط نطاقات الإعلانات والتتبع (قوائم hosts وبناء AdGuard، تُحدَّث أثناء التشغيل) مع لوحة ويب تتضمن سجل استعلامات مباشرًا وإدارة قوائم وقائمة بيضاء وإعدادات تُطبق فورًا. نافذة عائمة داخل سطح مكتب TOS؛ خدمة DNS تستمع على المنفذ 53.",
    "he-il": "חוסם פרסומות DNS קל לרשת המקומית: משקיע דומיינים של פרסומות ומעקב (רשימות hosts ותחביר AdGuard, מתעדכן בזמן ריצה) עם פאנל אינטרנט ובו יומן שאילתות חי, ניהול רשימות, רשימה לבנה והגדרות שנכנסות לתוקף מיד. חלון צף בשולחן העבודה של TOS; שירות ה-DNS מאזין בפורט 53.",
}

ORDER = ["zh-cn", "zh-hk", "en-us", "ko-kr", "ja-jp", "de-de", "fr-fr", "it-it",
         "es-es", "hu-hu", "pl-pl", "tr-tr", "ru-ru", "pt-pt", "cs-cz", "da-dk",
         "nl-nl", "nb-no", "sv-se", "el-gr", "ro-ro", "th-th", "vi-vn", "id-id",
         "ar-sa", "he-il"]


def main(out_path: str) -> int:
    lines = []
    for loc in ORDER:
        for l, n, d in PRIMARY:
            if l == loc:
                name, desc = n, d
                break
        else:
            name, desc = NAME_EN, NATIVE.get(loc, DESC_EN)
        note = NOTE_ZH if loc in ("zh-cn", "zh-hk") else NOTE_EN
        lines.append(f"[{loc}]")
        lines.append(f'name = "{name}"')
        lines.append(f'auth = "{AUTHOR}"')
        lines.append(f'descript = "{desc}"')
        lines.append(f'note = "{note}"')
        lines.append("")
    open(out_path, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
    print(f"wrote {out_path}: {len(ORDER)} locales")


if __name__ == "__main__":
    raise SystemExit(main("adwall.lang"))
