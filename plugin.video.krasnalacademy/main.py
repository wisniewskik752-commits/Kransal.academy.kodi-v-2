# -*- coding: utf-8 -*-
"""KRASNAL ACADEMY - legalny katalog i prosta telewizja M3U."""
import sys
import os
import json
import urllib.request
import urllib.parse
import xbmc
import xbmcplugin
import xbmcgui

HANDLE = int(sys.argv[1])
BASE = sys.argv[0]
ADDON_DIR = os.path.dirname(__file__)
M3U_PATH = os.path.join(ADDON_DIR, "resources", "krasnal.m3u")
EPG_URLS = ("https://epg.ovh/pl.xml", "https://epg.ovh/plar.xml")

CHANNELS = [
    ("4FUN TV", "Muzyka", "https://stream.4fun.tv:8888/hls/4f_high/index.m3u8"),
    ("TVT", "Regionalne", "https://live.streamtvt.pl/LiveAppStreamTVT/streams/853271271313930867905724.m3u8"),
]
PROVIDERS = {
    "Darmowa telewizja online": [
        ("MEGOGO Free TV", "Oficjalna sekcja bezpłatnych kanałów; katalog zależy od operatora.", "https://megogo.net/pl/freetv_pl"),
        ("TVP VOD", "Kanały i materiały TVP; część treści może wymagać konta.", "https://vod.tvp.pl/"),
        ("SWEET.TV Free TV", "Oficjalna oferta operatora; sprawdź aktualną dostępność.", "https://sweet.tv/pl-pl/free-tv"),
        ("4FUN TV - strona nadawcy", "Oficjalny serwis nadawcy.", "https://4fun.tv/"),
    ],
    "Oficjalne serwisy TVP": [
        ("TVP VOD", "Oficjalny serwis TVP.", "https://vod.tvp.pl/"),
        ("TVP Sport", "Oficjalny serwis sportowy TVP.", "https://sport.tvp.pl/"),
        ("TVP Info", "Oficjalny serwis informacyjny TVP.", "https://tvp.info/"),
        ("TVP Polonia", "Oficjalny serwis TVP Polonia.", "https://polonia.tvp.pl/"),
    ],
    "VOD i materiały bezpłatne": [
        ("Ninateka", "Bezpłatna biblioteka filmów, dokumentów i spektakli.", "https://ninateka.pl/"),
        ("TVP VOD", "Filmy, seriale, programy i kanały na żywo.", "https://vod.tvp.pl/"),
        ("CANAL+ - oglądaj za darmo", "Wybrane materiały bezpłatne, nie pełna oferta kanałów.", "https://pl.canalplus.com/ogladaj-za-darmo/"),
    ],
    "Płatne platformy (oficjalne)": [
        ("Pilot WP", "Oficjalna usługa; część pakietów jest płatna.", "https://pilot.wp.pl/tv/"),
        ("CANAL+", "Dostęp do kanałów premium wymaga odpowiedniego pakietu.", "https://pl.canalplus.com/"),
        ("MEGOGO", "Oferta bezpłatna i płatna zależnie od planu.", "https://megogo.net/pl"),
    ],
    "Radio": [
        ("Polskie Radio", "Oficjalny serwis Polskiego Radia.", "https://www.polskieradio.pl/"),
        ("Polskie Radio Dzieciom", "Oficjalna antena i materiały dla dzieci.", "https://www.polskieradio.pl/18"),
    ],
    "Dla dzieci (oficjalne)": [
        ("Kraina ABC - TVP", "Oficjalne, bezpłatne bajki, programy i TV online dla dzieci.", "https://abc.tvp.pl/"),
        ("TVP VOD - Dla dzieci", "Oficjalna kolekcja bajek i programów dla dzieci; dostępność tytułów może się zmieniać.", "https://vod.tvp.pl/"),
        ("TVP VOD - bajki i filmy familijne", "Oficjalny katalog bajek i filmów familijnych.", "https://www.tvp.pl/rozrywka/dla-dzieci/swinka-peppa-strazak-sam-i-pszczolka-maja-bajki-i-filmy-dla-dzieci,90923507"),
        ("Polskie Radio Dzieciom", "Oficjalne bajki, słuchowiska i audycje dla dzieci.", "https://www.polskieradio.pl/18"),
        ("TVP ABC - YouTube", "Oficjalny kanał TVP ABC z materiałami dla dzieci.", "https://www.youtube.com/@tvpabc"),
    ],
}

def url(**kwargs):
    return BASE + "?" + urllib.parse.urlencode(kwargs)

def folder(label, description):
    li = xbmcgui.ListItem(label=label)
    li.setInfo("video", {"title": label, "plot": description})
    xbmcplugin.addDirectoryItem(HANDLE, url(category=label), li, True)

def web_item(label, description, target):
    li = xbmcgui.ListItem(label=label)
    li.setInfo("video", {"title": label, "plot": description})
    xbmcplugin.addDirectoryItem(HANDLE, url(action="web", target=target, title=label), li, False)

def stream_item(name, group, target, description=""):
    li = xbmcgui.ListItem(label=name)
    li.setInfo("video", {"title": name, "genre": group, "plot": description})
    li.setProperty("IsPlayable", "true")
    li.setMimeType("application/vnd.apple.mpegurl")
    xbmcplugin.addDirectoryItem(HANDLE, url(action="play", target=target, title=name), li, False)

def finish():
    xbmcplugin.endOfDirectory(HANDLE, cacheToDisc=True)

def root():
    folder("Oglądaj telewizję", "Bezpośrednie, publiczne strumienie z dołączonej playlisty M3U.")
    folder("Wyszukaj polskie streamy", "Wyszukaj kanał albo zostaw pole puste, aby wyświetlić wiele polskich streamów z publicznego katalogu, także kanałów premium jeśli są dostępne.")
    for name, desc in [
        ("Darmowa telewizja online", "Oficjalne serwisy z bezpłatnymi pozycjami."),
        ("Oficjalne serwisy TVP", "Oficjalne serwisy Telewizji Polskiej."),
        ("VOD i materiały bezpłatne", "Legalne katalogi VOD."),
        ("Płatne platformy (oficjalne)", "Oficjalne usługi, wymagające odpowiedniego pakietu."),
        ("Radio", "Oficjalne stacje radiowe."),
        ("Dla dzieci (oficjalne)", "Oficjalne bajki, programy i serwisy dla dzieci."),
        ("EPG i M3U", "Adresy playlisty i przewodnika XMLTV."),
        ("Bufor i odtwarzanie", "Informacje o buforowaniu w Kodi."),
        ("Informacje i zasady", "Źródła, ograniczenia i zasady korzystania."),
    ]:
        folder(name, desc)
    finish()


def discover_polish_streams(query=""):
    """List public IPTV stream candidates for all Polish channels, or filter by query."""
    headers = {"User-Agent": "KRASNAL-ACADEMY/1.0"}
    try:
        def get_json(api, limit):
            req = urllib.request.Request(api, headers=headers)
            with urllib.request.urlopen(req, timeout=20) as response:
                return json.loads(response.read(limit).decode("utf-8"))

        channels = get_json("https://iptv-org.github.io/api/channels.json", 16 * 1024 * 1024)
        streams = get_json("https://iptv-org.github.io/api/streams.json", 32 * 1024 * 1024)
        channel_map = {}
        for channel in channels:
            if channel.get("country") == "PL" and channel.get("id"):
                channel_map[channel["id"]] = channel
        needle = (query or "").strip().casefold()
        matches = []
        seen = set()
        for stream in streams:
            channel_id = stream.get("channel")
            channel = channel_map.get(channel_id)
            target = stream.get("url") or ""
            if not channel or not target.startswith("https://"):
                continue
            name = channel.get("name") or channel_id
            network = channel.get("network") or ""
            if needle and needle not in (name + " " + network + " " + channel_id).casefold():
                continue
            key = (channel_id, target)
            if key in seen:
                continue
            seen.add(key)
            matches.append((name, network, target))
        matches.sort(key=lambda item: (item[0].casefold(), item[1].casefold()))
        return matches[:250]
    except Exception as exc:
        xbmc.log("KRASNAL stream discovery error: " + str(exc), xbmc.LOGWARNING)
        return None

def show(category):
    if category == "Oglądaj telewizję":
        for name, group, target in CHANNELS:
            stream_item(name, group, target)
    elif category == "Wyszukaj kanał":
        q = xbmcgui.Dialog().input("Nazwa kanału (puste = wszystkie polskie streamy)").strip().casefold()
        for name, group, target in CHANNELS:
            if not q or q in name.casefold():
                stream_item(name, group, target, "Wpis z playlisty dodatku.")
        matches = discover_polish_streams(q)
        if matches is None:
            xbmcgui.Dialog().notification("KRASNAL ACADEMY", "Nie udało się pobrać katalogu streamów.", xbmcgui.NOTIFICATION_WARNING, 5000)
        elif not matches:
            xbmcgui.Dialog().notification("KRASNAL ACADEMY", "Brak pasujących polskich streamów w katalogu.", xbmcgui.NOTIFICATION_INFO, 4000)
        else:
            for name, network, target in matches:
                desc = "Kandydat z publicznego katalogu IPTV-ORG. Adres, działanie i prawo do retransmisji nie są zweryfikowane. Kanały płatne pojawią się tylko wtedy, gdy katalog zawiera publiczny adres; wyszukiwarka nie omija abonamentu ani DRM."
                stream_item(name + (" (" + network + ")" if network else "") + " - STREAM NIEZWERYFIKOWANY", "Polska / publiczny katalog", target, desc)
        for group, entries in PROVIDERS.items():
            for name, desc, target in entries:
                if q and q in name.casefold():
                    web_item(name + " - " + group, desc, target)
    elif category in PROVIDERS:
        for name, desc, target in PROVIDERS[category]:
            web_item(name, desc, target)
    elif category == "EPG i M3U":
        web_item("Otwórz EPG XMLTV (5 dni)", "Publiczny polski przewodnik XMLTV.", EPG_URLS[0])
        web_item("Otwórz EPG XMLTV (10 dni)", "Wariant z archiwum.", EPG_URLS[1])
        li = xbmcgui.ListItem(label="Lokalna playlista: resources/krasnal.m3u")
        li.setInfo("video", {"title": "Playlista M3U", "plot": "Plik jest dołączony do dodatku. Dla PVR IPTV Simple Client użyj pliku z katalogu dodatku."})
        xbmcplugin.addDirectoryItem(HANDLE, url(action="info", title="EPG i M3U"), li, False)
    elif category == "Bufor i odtwarzanie":
        xbmcgui.Dialog().textviewer("Bufor i odtwarzanie",
            "Dodatek przekazuje strumień HLS do odtwarzacza Kodi. Przygotowano profil advancedsettings.xml z buforem pamięci 256 MiB, readfactor 8 i buffermode 1. Profil trzeba ręcznie skopiować do userdata/advancedsettings.xml i zrestartować Kodi. To mocny bufor, ale nie gwarantuje braku przycięć i może zwiększyć zużycie RAM. Jeśli Kodi zamyka się lub Android ubija aplikację, zmniejsz memorysize do 134217728 (128 MiB) albo 67108864 (64 MiB). Jakość zależy też od łącza i serwera.")
    else:
        xbmcgui.Dialog().textviewer("KRASNAL ACADEMY",
            "KRASNAL ACADEMY udostępnia wyłącznie publiczne źródła i oficjalne serwisy. Pozycje płatne prowadzą do operatora i wymagają legalnego dostępu. Dodatek nie omija logowania, DRM ani abonamentów.")
    finish()

def play(target, title):
    li = xbmcgui.ListItem(label=title, path=target)
    li.setMimeType("application/vnd.apple.mpegurl")
    li.setProperty("IsPlayable", "true")
    xbmcplugin.setResolvedUrl(HANDLE, True, li)

params = dict(urllib.parse.parse_qsl(urllib.parse.urlparse(sys.argv[2]).query))
action = params.get("action")
category = params.get("category")
if action == "play":
    play(params.get("target", ""), params.get("title", "Kanał"))
elif action == "web":
    target = params.get("target", "")
    if target.startswith("https://"):
        xbmc.executebuiltin("StartAndroidActivity(,android.intent.action.VIEW," + target + ")")
    else:
        xbmcgui.Dialog().ok("KRASNAL ACADEMY", "Nieprawidłowy adres.")
elif action == "info":
    xbmcgui.Dialog().textviewer("EPG i M3U", "Playlistę M3U dołączono do dodatku. XMLTV: " + EPG_URLS[0])
elif category:
    show(category)
else:
    root()
