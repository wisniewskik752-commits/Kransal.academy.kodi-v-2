# -*- coding: utf-8 -*-
import sys
import urllib.parse
import xbmcplugin
import xbmcgui

HANDLE = int(sys.argv[1])
BASE = sys.argv[0]

def add_item(label, description):
    item = xbmcgui.ListItem(label=label)
    item.setInfo("video", {"title": label, "plot": description})
    url = BASE + "?" + urllib.parse.urlencode({"category": label})
    xbmcplugin.addDirectoryItem(HANDLE, url, item, isFolder=True)

def show_root():
    add_item("Telewizja Polska", "Katalog legalnych, publicznie dostępnych kanałów i nadawców.")
    add_item("VOD", "Oficjalne serwisy VOD i ich katalogi.")
    add_item("Radio", "Legalne strony i streamy radiowe nadawców.")
    add_item("EPG i playlisty", "Informacje o obsłudze M3U i XMLTV przez IPTV Simple Client.")
    add_item("Informacje i zasady", "Źródła płatne wymagają oficjalnego abonamentu i autoryzacji.")
    xbmcplugin.endOfDirectory(HANDLE)

def show_category(category):
    messages = {
        "Informacje i zasady": "Dodatek będzie zawierał wyłącznie legalne źródła. Nie omija DRM, logowania ani płatnych zabezpieczeń.",
        "EPG i playlisty": "Obsługa M3U/XMLTV jest planowana. Do playlist w Kodi można użyć oficjalnego dodatku PVR IPTV Simple Client."
    }
    message = messages.get(category, "Katalog tej sekcji jest jeszcze przygotowywany. Źródła zostaną dodane po weryfikacji legalności i dostępności.")
    xbmcgui.Dialog().ok("KRASNAL ACADEMY", message)
    xbmcplugin.endOfDirectory(HANDLE)

params = dict(urllib.parse.parse_qsl(urllib.parse.urlparse(sys.argv[2]).query))
category = params.get("category")
show_category(category) if category else show_root()
