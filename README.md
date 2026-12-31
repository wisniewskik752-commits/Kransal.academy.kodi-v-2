# KRASNAL ACADEMY V2

Dodatek Kodi katalogujący oficjalne polskie źródła telewizji, VOD i radia.

## Dostępne sekcje
- **Telewizja Polska** – oficjalne serwisy TVP: TVP VOD na żywo, TVP Sport, TVP Info i TVP Polonia.
- **VOD** – TVP VOD oraz Ninateka.
- **Radio** – Polskie Radio, podcasty i Polskie Radio Dzieciom.
- **EPG i playlisty** – publiczny polski przewodnik XMLTV z EPG.OVH: 5 dni (`https://epg.ovh/pl.xml`) lub 10 dni z archiwum (`https://epg.ovh/plar.xml`).

Linki otwierają oficjalne strony nadawców. Dodatek nie hostuje transmisji i nie wyciąga prywatnych adresów strumieni.

## Ważne ograniczenie
KRASNAL ACADEMY udostępnia odnośniki do publicznego EPG XMLTV EPG.OVH. Przewodnik nie zawiera transmisji ani playlisty M3U. Aby użyć go w Kodi, skonfiguruj adres XMLTV w dodatku PVR IPTV Simple Client i dopasuj identyfikatory kanałów do swojej legalnej playlisty. Sprawdź warunki korzystania z zewnętrznego źródła.

TVP VOD zawiera zarówno materiały bezpłatne, jak i płatne; dostępność kanałów może zależeć od logowania, lokalizacji lub pakietu. Ninateka deklaruje bezpłatny dostęp do swoich materiałów.

## Zasady
- Wyłącznie oficjalne strony i legalne źródła.
- Treści wymagające abonamentu są dostępne wyłącznie w oficjalnej usłudze i na warunkach dostawcy.
- Brak obchodzenia DRM, logowania, paywalli i zabezpieczeń.
- Brak nieautoryzowanych playlist i streamów.

## Budowanie i testy
```bash
python3 -m unittest discover -s tests -v
python3 tools/build_repo.py
```
