# Tokenprint-faktorer

Klimatfaktorerna som appen [Tokenprint](https://emarkensten.github.io/tokenprint-factors/) räknar med: energi per token, PUE, elnät och källor. Appen hämtar `v1/factors.json` härifrån högst en gång per dygn, kontrollerar den och räknar om hela sin historik. Bara siffror, aldrig kod.

Sidan med siffrorna och källorna: https://emarkensten.github.io/tokenprint-factors/

## Uppdatera

1. Ändra `v1/factors.json`: höj `version` med 1, sätt `published` till dagens datum (`yyyy-MM-dd`) och skriv en rad i `note` om vad som ändrats och varför.
2. Öppna en PR. `check-factors.py` kör samma kontroller som appen (låg ≤ medel ≤ hög, rimliga gränser, https-källor) och stoppar ändrade siffror utan högre `version`.
3. Slå ihop till `main`. Arbetsflödet publicerar på GitHub Pages, och inom ett dygn räknar alla appar med de nya siffrorna.

En lägre version tar appen aldrig emot. För att ta tillbaka en ändring: publicera de gamla siffrorna med en högre version. Byter ett fält namn eller betydelse läggs den nya formen i `v2/` bredvid `v1/`.
