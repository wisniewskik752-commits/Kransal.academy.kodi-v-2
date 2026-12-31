# KRASNAL ACADEMY V2

Dodatek Kodi katalogujący oficjalne polskie źródła telewizji, VOD i radia.

## Dostępne sekcje
- **Telewizja Polska** – oficjalne serwisy TVP: TVP VOD na żywo, TVP Sport, TVP Info i TVP Polonia.
- **VOD** – TVP VOD oraz Ninateka.
- **Radio** – Polskie Radio, podcasty i Polskie Radio Dzieciom.
- **EPG i playlisty** – informacja o obsłudze M3U/XMLTV.

Linki otwierają oficjalne strony nadawców. Dodatek nie hostuje transmisji i nie wyciąga prywatnych adresów strumieni.

## Ważne ograniczenie
W repozytorium nie ma jeszcze własnej playlisty M3U ani przewodnika XMLTV. Nie tworzymy fikcyjnych playlist: adres strony WWW nie jest adresem strumienia IPTV. M3U i EPG zostaną dodane po potwierdzeniu legalnego, publicznego źródła danych i zgodności z warunkami nadawcy.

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
