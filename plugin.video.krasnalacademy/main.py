# -*- coding: utf-8 -*-
"""KRASNAL ACADEMY: legalne katalogi i oficjalne strony nadawców."""
import sys
import urllib.parse
import xbmc
import xbmcplugin
import xbmcgui

HANDLE = int(sys.argv[1])
BASE = sys.argv[0]

# Oficjalne serwisy nadawców. Linki otwierają stronę/aplikację nadawcy;
# dodatek nie pobiera ani nie hostuje cudzych strumieni.
CATALOG = {
    "Telewizja Polska": [
        ("TVP VOD - kanały na żywo", "Oficjalny serwis TVP z kanałami live. Dostępność kanałów może wymagać logowania lub pakietu.", "https://vod.tvp.pl/"),
        ("TVP Sport", "Oficjalna strona TVP Sport. Transmisje zależą od praw i dostępności w serwisie.", "https://sport.tvp.pl/"),
        ("TVP Info", "Oficjalny serwis informacyjny TVP.", "https://tvp.info/"),
        ("TVP Polonia", "Oficjalny serwis TVP Polonia.", "https://polonia.tvp.pl/"),
    ],
    "VOD": [
        ("TVP VOD", "Filmy, seriale, programy i kanały na żywo. Katalog zawiera pozycje bezpłatne i płatne.", "https://vod.tvp.pl/"),
        ("Ninateka", "Bezpłatne filmy, dokumenty, animacje, spektakle i koncerty. Serwis FINA.", "https://ninateka.pl/"),
    ],
    "Radio": [
        ("Polskie Radio - słuchaj na żywo", "Oficjalny odtwarzacz i serwis Polskiego Radia. Dostępne stacje i podcasty.", "https://www.polskieradio.pl/"),
        ("Polskie Radio - podcasty", "Oficjalna biblioteka audycji i podcastów.", "https://podcasty.polskieradio.pl/"),
        ("Polskie Radio Dzieciom", "Oficjalna antena i materiały dla dzieci.", "https://www.polskieradio.pl/18"),
    ],
}

INFO = {
    "EPG i playlisty": (
        "Dodatek nie publikuje jeszcze własnej playlisty M3U ani XMLTV. "
        "Nie wpisujemy adresów stron WWW jako strumieni TV, bo to nie są playlisty. "
        "Dodamy M3U/EPG dopiero po znalezieniu oficjalnych, publicznych źródeł "
        "i potwierdzeniu prawa do ich wykorzystania. "
        "Do obsługi własnej legalnej playlisty w Kodi służy PVR IPTV Simple Client."
    ),
    "Informacje i zasady": (
        "KRASNAL ACADEMY kataloguje oficjalne serwisy nadawców. "
        "Część materiałów może wymagać konta lub abonamentu. "
        "Dodatek nie omija DRM, logowania, paywalli ani zabezpieczeń "
        "i nie udostępnia nieautoryzowanych transmisji."
    ),
}

def plugin_url(**kwargs):
    return BASE + "?" + urllib.parse.urlencode(kwargs)

def add_folder(label, description):
    item = xbmcgui.ListItem(label=label)
    item.setInfo("video", {"title": label, "plot": description})
    xbmcplugin.addDirectoryItem(
        HANDLE, plugin_url(category=label), item, isFolder=True
    )

def add_link(label, description, url):
    item = xbmcgui.ListItem(label=label)
    item.setInfo("video", {"title": label, "plot": description})
    item.setProperty("IsPlayable", "false")
    xbmcplugin.addDirectoryItem(
        HANDLE, plugin_url(action="open", title=label, url=url), item,
        isFolder=False
    )

def show_root():
    add_folder("Telewizja Polska", "Oficjalne strony i kanały TVP.")
    add_folder("VOD", "Legalne katalogi filmów i programów na żądanie.")
    add_folder("Radio", "Oficjalne stacje i podcasty radiowe.")
    add_folder("EPG i playlisty", "Informacje o M3U, XMLTV i obsłudze PVR.")
    add_folder("Informacje i zasady", "Zasady legalności i dostępności źródeł.")
    xbmcplugin.endOfDirectory(HANDLE)

def show_category(category):
    if category in CATALOG:
        for label, description, url in CATALOG[category]:
            add_link(label, description, url)
    else:
        text = INFO.get(category, "Nie znaleziono tej sekcji.")
        item = xbmcgui.ListItem(label="Informacje")
        item.setInfo("video", {"title": "Informacje", "plot": text})
        xbmcplugin.addDirectoryItem(
            HANDLE, plugin_url(action="info", title=category), item,
            isFolder=False
        )
    xbmcplugin.endOfDirectory(HANDLE)

def open_official_url(title, url):
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme != "https" or not parsed.netloc:
        xbmcgui.Dialog().ok("KRASNAL ACADEMY", "Odrzucono nieprawidłowy adres.")
        return
    if xbmc.getCondVisibility("System.Platform.Android"):
        command = "StartAndroidActivity(,android.intent.action.VIEW," + url + ")"
        xbmc.executebuiltin(command)
    else:
        xbmcgui.Dialog().textviewer(title, url)

params = dict(urllib.parse.parse_qsl(urllib.parse.urlparse(sys.argv[2]).query))
category = params.get("category")
action = params.get("action")
if action == "open":
    open_official_url(params.get("title", "Oficjalna strona"), params.get("url", ""))
elif action == "info":
    xbmcgui.Dialog().textviewer(
        params.get("title", "Informacje"),
        INFO.get(params.get("title"), "Brak dodatkowych informacji.")
    )
elif category:
    show_category(category)
else:
    show_root()
