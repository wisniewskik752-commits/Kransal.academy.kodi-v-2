# KRASNAL ACADEMY V2

Projekt dodatku Kodi do katalogowania polskich źródeł TV, VOD i radia oraz przygotowywania list M3U i EPG.

## Zasady
- Wyłącznie legalne źródła i oficjalne odnośniki.
- Treści wymagające abonamentu działają wyłącznie przez oficjalną usługę i konto użytkownika.
- Projekt nie obchodzi DRM, logowania, paywalli ani zabezpieczeń transmisji.
- Nie zawiera pirackich playlist ani nieautoryzowanych streamów.

## Struktura
- `plugin.video.krasnalacademy/` – źródło dodatku Kodi.
- `repository.krasnalacademy/` – metadane repozytorium Kodi.
- `tools/build_repo.py` – skrypt budujący paczki ZIP i indeks repozytorium.

## Status
Wersja startowa. Interfejs jest szkieletem; źródła i EPG będą dodawane po sprawdzeniu pochodzenia i warunków użycia.

## Budowanie
Uruchom `python3 tools/build_repo.py`. Wyniki znajdą się w katalogu `dist/`.
