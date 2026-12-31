# -*- coding: utf-8 -*-
"""KRASNAL ACADEMY: katalog i wyszukiwarka legalnych polskich źródeł TV."""
import sys
import urllib.parse
import xbmc
import xbmcplugin
import xbmcgui

HANDLE = int(sys.argv[1])
BASE = sys.argv[0]

# Katalog opisuje oficjalne serwisy i kanały. Odtwarzanie odbywa się
# w serwisie nadawcy; adresy stron WWW nie są bezpośrednimi strumieniami M3U.
CHANNELS = [
    ("TVP1", "TVP VOD", "https://vod.tvp.pl/"),
    ("TVP2", "TVP VOD", "https://vod.tvp.pl/"),
    ("TVP Info", "TVP VOD", "https://vod.tvp.pl/"),
    ("TVP Sport", "TVP VOD", "https://vod.tvp.pl/"),
    ("TVP Kultura", "TVP VOD", "https://vod.tvp.pl/"),
    ("TVP Historia", "TVP VOD", "https://vod.tvp.pl/"),
    ("TVP ABC", "TVP VOD", "https://vod.tvp.pl/"),
    ("TVP Dokument", "TVP VOD", "https://vod.tvp.pl/"),
    ("TVP Nauka", "TVP VOD", "https://vod.tvp.pl/"),
    ("TVP Polonia", "TVP VOD", "https://vod.tvp.pl/"),
    ("TVP Rozrywka", "TVP VOD", "https://vod.tvp.pl/"),
    ("TVP World", "TVP VOD", "https://vod.tvp.pl/"),
    ("TVP3", "TVP VOD", "https://vod.tvp.pl/"),
    ("Belsat", "TVP VOD", "https://vod.tvp.pl/"),
    ("Alfa TVP", "TVP VOD", "https://vod.tvp.pl/"),
    ("Music Box Polska", "MEGOGO Free TV", "https://megogo.net/pl/freetv_pl"),
    ("STARS.TV HD", "MEGOGO Free TV", "https://megogo.net/pl/freetv_pl"),
    ("Sportowa.TV", "MEGOGO Free TV", "https://megogo.net/pl/freetv_pl"),
    ("TV 5 HD", "MEGOGO Free TV", "https://megogo.net/pl/freetv_pl"),
    ("TVP3", "MEGOGO Free TV", "https://megogo.net/pl/freetv_pl"),
]

PROVIDERS = {
    "Darmowa telewizja online": [
        ("MEGOGO Free TV", "Ponad 20 bezpłatnych kanałów. Lista i dostępność mogą się zmieniać; sprawdź aktualny katalog.", "https://megogo.net/pl/freetv_pl"),
        ("TVP VOD - kanały na żywo", "Kanały TVP na żywo. Wymagane konto; dostępność poszczególnych kanałów zależy od serwisu.", "https://vod.tvp.pl/"),
        ("SWEET.TV - Free TV", "Bezpłatna sekcja kanałów, wymaga bezpłatnego konta. Aktualna lista na stronie.", "https://sweet.tv/pl-pl/free-tv"),
        ("Telewizja Online - Starter", "Pakiet Starter opisany jako bezpłatny; wymaga rejestracji. Oferta może się zmieniać.", "https://www.telewizjaonline.pl/oferta/"),
    ],
    "Oficjalne serwisy TVP": [
        ("TVP VOD - kanały na żywo", "Oficjalny serwis TVP z kanałami linearnymi.", "https://vod.tvp.pl/"),
        ("TVP Sport", "Oficjalny serwis sportowy TVP.", "https://sport.tvp.pl/"),
        ("TVP Info", "Oficjalny serwis informacyjny TVP.", "https://tvp.info/"),
        ("TVP Polonia", "Oficjalny serwis TVP Polonia.", "https://polonia.tvp.pl/"),
    ],
    "VOD i materiały bezpłatne": [
        ("Ninateka", "Bezpłatna biblioteka filmów, dokumentów, animacji i spektakli.", "https://ninateka.pl/"),
        ("CANAL+ - oglądaj za darmo", "Wybrane bezpłatne filmy, seriale i materiały; nie jest to darmowa pełna oferta kanałów TV.", "https://pl.canalplus.com/ogladaj-za-darmo/"),
        ("TVP VOD", "Filmy, seriale, programy i kanały na żywo. Część katalogu może być płatna.", "https://vod.tvp.pl/"),
    ],
    "Radio": [
        ("Polskie Radio - na żywo", "Oficjalny serwis Polskiego Radia.", "https://www.polskieradio.pl/"),
        ("Podcasty Polskiego Radia", "Oficjalna biblioteka audycji i podcastów.", "https://podcasty.polskieradio.pl/"),
        ("Polskie Radio Dzieciom", "Oficjalna antena i materiały dla dzieci.", "https://www.polskieradio.pl/18"),
    ],
    "Płatne platformy (oficjalne)": [
        ("Pilot WP", "Platforma z pakietem bezpłatnym i dodatkowymi pakietami płatnymi. Wymaga konta.", "https://pilot.wp.pl/tv/"),
        ("CANAL+", "Kanały premium i treści na żądanie; wymagany odpowiedni pakiet.", "https://pl.canalplus.com/"),
        ("MEGOGO", "Oferta bezpłatna i płatne pakiety; dostępność zależy od planu.", "https://megogo.net/pl"),
    ],
}

INFO = {
    "EPG i M3U": (
        "EPG XMLTV: https://epg.ovh/pl.xml (5 dni) oraz "
        "https://epg.ovh/plar.xml (10 dni z archiwum).\n\n"
        "W Kodi dodaj XMLTV w ustawieniach PVR IPTV Simple Client. "
        "M3U wymaga bezpośrednich adresów strumieni udostępnionych przez "
        "nadawcę. Linki do stron TVP, MEGOGO czy Pilot WP nie są strumieniami "
        "M3U i nie będą działać jako kanały PVR. Ten dodatek nie obchodzi "
        "logowania, DRM ani abonamentów."
    ),
    "Informacje i zasady": (
        "KRASNAL ACADEMY kataloguje oficjalne polskie źródła. "
        "Pozycje oznaczone jako bezpłatne mogą wymagać darmowego konta. "
        "Katalog i dostępność kanałów zmieniają się u operatorów. "
        "Dodatek nie hostuje cudzych transmisji i nie omija zabezpieczeń."
    ),
}

def plugin_url(**kwargs):
    return BASE + "?" + urllib.parse.urlencode(kwargs)

def add_folder(label, description):
    item = xbmcgui.ListItem(label=label)
    item.setInfo("video", {"title": label, "plot": description})
    xbmcplugin.addDirectoryItem(HANDLE, plugin_url(category=label), item, True)

def add_link(label, description, url):
    item = xbmcgui.ListItem(label=label)
    item.setInfo("video", {"title": label, "plot": description})
    xbmcplugin.addDirectoryItem(
        HANDLE, plugin_url(action="open", title=label, url=url), item, False
    )

def show_root():
    add_folder("Wyszukaj polski kanał", "Wpisz nazwę kanału, aby znaleźć oficjalny serwis.")
    add_folder("Darmowa telewizja online", "Oficjalne platformy z bezpłatnymi kanałami.")
    add_folder("Oficjalne serwisy TVP", "Kanały i serwisy Telewizji Polskiej.")
    add_folder("VOD i materiały bezpłatne", "Legalne katalogi filmów i programów.")
    add_folder("Płatne platformy (oficjalne)", "Oficjalne serwisy z ofertą płatną lub mieszaną.")
    add_folder("Radio", "Oficjalne stacje i podcasty.")
    add_folder("EPG i M3U", "Konfiguracja przewodnika i wyjaśnienie playlist.")
    add_folder("Informacje i zasady", "Informacje o źródłach i dostępności.")
    xbmcplugin.endOfDirectory(HANDLE)

def show_category(category):
    if category == "Wyszukaj polski kanał":
        query = xbmcgui.Dialog().input("Wpisz nazwę kanału")
        if query:
            matches = [c for c in CHANNELS if query.casefold() in c[0].casefold()]
            if matches:
                for name, provider, url in matches:
                    add_link(name + " - " + provider,
                             "Otwiera oficjalną platformę " + provider +
                             ". Dostęp może wymagać konta lub pakietu.", url)
            else:
                xbmcgui.Dialog().ok("KRASNAL ACADEMY", "Nie znaleziono kanału w katalogu. Katalog będzie rozbudowywany.")
        xbmcplugin.endOfDirectory(HANDLE)
        return
    if category in PROVIDERS:
        for label, description, url in PROVIDERS[category]:
            add_link(label, description, url)
    else:
        text = INFO.get(category, "Nie znaleziono tej sekcji.")
        item = xbmcgui.ListItem(label="Informacje")
        item.setInfo("video", {"title": "Informacje", "plot": text})
        xbmcplugin.addDirectoryItem(HANDLE, plugin_url(action="info", title=category), item, False)
    xbmcplugin.endOfDirectory(HANDLE)

def open_official_url(title, url):
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme != "https" or not parsed.netloc:
        xbmcgui.Dialog().ok("KRASNAL ACADEMY", "Odrzucono nieprawidłowy adres.")
        return
    if xbmc.getCondVisibility("System.Platform.Android"):
        xbmc.executebuiltin("StartAndroidActivity(,android.intent.action.VIEW," + url + ")")
    else:
        xbmcgui.Dialog().textviewer(title, url)

params = dict(urllib.parse.parse_qsl(urllib.parse.urlparse(sys.argv[2]).query))
category = params.get("category")
action = params.get("action")
if action == "open":
    open_official_url(params.get("title", "Oficjalna strona"), params.get("url", ""))
elif action == "info":
    xbmcgui.Dialog().textviewer(params.get("title", "Informacje"),
                                INFO.get(params.get("title"), "Brak dodatkowych informacji."))
elif category:
    show_category(category)
else:
    show_root()
