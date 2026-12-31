# KRASNAL ACADEMY V2

Dodatek Kodi z playlistą M3U, publicznymi transmisjami HLS, polskim EPG XMLTV i katalogiem oficjalnych usług TV/VOD.

## Pliki
- `krasnal.m3u` - publiczne strumienie testowe do odtwarzania w Kodi.
- `epg_sources.txt` - polskie źródła XMLTV: EPG.OVH.
- ZIP dodatku zawiera kopię playlisty w `resources/krasnal.m3u`.

## Ważne
Playlista zawiera obecnie tylko dwa publiczne strumienie: 4FUN TV i TVT. Ich dostępność może się zmienić; nie gwarantujemy ciągłości działania. Nie dodajemy prywatnych ani nieautoryzowanych transmisji. Kanały premium są wskazywane przez oficjalne strony operatorów i wymagają legalnego pakietu.

EPG:
- https://epg.ovh/pl.xml
- https://epg.ovh/plar.xml

Nie każdy kanał w playliście musi mieć dopasowany identyfikator w zewnętrznym EPG. Buforowanie kontroluje Kodi i serwer streamu; dodatek nie wymusza agresywnego globalnego cache na Androidzie.

## Budowanie
`python3 -m unittest discover -s tests -v`
`python3 tools/build_repo.py`
