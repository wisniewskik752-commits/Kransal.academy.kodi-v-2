# KRASNAL ACADEMY V2

Dodatek Kodi z playlistą M3U, publicznymi transmisjami testowymi, polskim EPG XMLTV i katalogiem oficjalnych usług TV/VOD.

## Pliki
- `krasnal.m3u` - playlista do odtwarzania w Kodi.
- `plugin.video.krasnalacademy/resources/krasnal.m3u` - kopia playlisty używana przez dodatek.
- `epg_sources.txt` - polskie źródła XMLTV: EPG.OVH.

## Kanały dla dzieci - oficjalne źródła oglądania

Poniższe odnośniki prowadzą do oficjalnych stron nadawców lub operatorów. To strony/aplikacje do oglądania, a nie adresy M3U do wklejenia w publiczną playlistę. Dostęp do części kanałów wymaga konta lub odpowiedniego pakietu.

- **TVP ABC na żywo:** https://vod.tvp.pl/live,1/tvp-abc,399704
- **TVP ABC / TVP ABC 2:** oficjalna aplikacja Kraina ABC: https://play.google.com/store/apps/details?id=pl.tvp.krainaAbc
- **Disney Junior:** https://sweet.tv/pl-pl/tv/946-disney-junior
- **Kanały dziecięce SWEET.TV:** https://sweet.tv/pl-pl/tv/dzieci-pl
- **Lista kanałów TV Smart:** https://www.tvsmart.pl/pl/kanaly
- **Lista kanałów Magenta TV:** https://www.t-mobile.pl/MagentaTV/pakiety-telewizyjne-lista-kanalow

## Status playlisty

W M3U znajdują się publiczne wpisy 4FUN TV i TVT oraz wpis Disney Junior oznaczony jako **NIEZWERYFIKOWANY STREAM**. Dodatkowe kanały dziecięce są na razie wpisami katalogowymi bez adresów M3U. Nie należy traktować ich jako działających transmisji.

Kanały premium można oglądać przez oficjalne usługi operatorów po zalogowaniu i w ramach posiadanego pakietu. Nie publikujemy prywatnych adresów sesyjnych ani transmisji, których warunki nie zezwalają na dalsze publiczne udostępnianie.

## EPG
- https://epg.ovh/pl.xml
- https://epg.ovh/plar.xml

Nie każdy kanał w playliście musi mieć dopasowany identyfikator w zewnętrznym EPG. Buforowanie kontroluje Kodi i serwer streamu; dodatek nie wymusza agresywnego globalnego cache na Androidzie.

## Budowanie
`python3 -m unittest discover -s tests -v`
`python3 tools/build_repo.py`

## Automatyczny monitoring streamów

GitHub Actions uruchamia `Monitor public streams` codziennie o 07:23 UTC oraz ręcznie z zakładki Actions. Skrypt `tools/check_streams.py` sprawdza adresy HTTP już znajdujące się w obu playlistach i publikuje raport `stream-status.json`.

Status `ODPOWIADA - HLS` oznacza jedynie, że serwer odpowiedział i zwrócił sygnaturę HLS. Nie gwarantuje obrazu, dźwięku, stałej dostępności ani prawa do publicznej redystrybucji. System nie wyciąga adresów z płatnych aplikacji i nie dopisuje automatycznie nowych kanałów do M3U.

## Wyszukiwarka polskich kanałów

W dodatku wybierz **Wyszukaj kanał** i wpisz nazwę. Wyszukiwarka pobiera aktualny katalog metadanych publicznych IPTV-ORG i filtruje kanały oznaczone jako Polska. Obejmuje nazwy kanałów bezpłatnych i premium, jeśli występują w katalogu. Wynik otwiera stronę nadawcy. Nie kopiuje automatycznie znalezionych adresów streamów do publicznej playlisty, ponieważ sam wpis w katalogu społecznościowym nie potwierdza prawa do dalszej redystrybucji.

## Mocniejszy bufor Kodi

Plik `docs/advancedsettings.xml` ustawia mocny bufor pamięci 256 MiB, `readfactor=8` i `buffermode=1`. Skopiuj go na urządzeniu do folderu profilu Kodi jako `userdata/advancedsettings.xml` (zachowaj nazwę) i uruchom Kodi ponownie. Duży bufor może pomóc przy krótkich wahaniach transferu, ale nie naprawi przeciążonego serwera ani wolnego łącza. Jeśli Kodi zacznie zamykać się z braku pamięci lub Android będzie ubijał aplikację, zmniejsz `memorysize` do 128 MiB (`134217728`), a w razie potrzeby do 64 MiB (`67108864`).
