# Bygg og test

Kilden ligger i [translations/nb-NO](../translations/nb-NO). Hver UTF-8-fil er et JSON-objekt med én verdi per tekst-ID. Filene brukes direkte av Longshot. Du trenger verken spillet, nettverk eller tredjepartsbiblioteker for å bygge.

1. Last ned en kopi av kildekoden eller klon repoet. Åpne en terminal i mappen som inneholder mod.toml.
2. Bruk Python 3.11 eller nyere. Kjør `python3 tools/bygg.py` på Linux eller `py -3 tools/bygg.py` på Windows.
3. Skriptet kontrollerer fillisten, duplikater, tekst-ID-er, tegn og rekkefølgen på kontrollkodene. Ved feil retter du den aktuelle språkfilen. Ikke endre **tools/struktur.json** for å skjule et avvik. Den inneholder kontrollsummer av ID-er og kodefølger, uten dialog.
4. Hent ZIP-filen og SHA-256-filen i **dist**. Sjekk med `sha256sum -c OOT-Norsk-Longshot-v0.6.0.zip.sha256` i dist på Linux. På Windows kan du sammenligne resultatet fra `Get-FileHash .\OOT-Norsk-Longshot-v0.6.0.zip` med teksten i sjekksumfilen.
5. Pakk ut ZIP-filen. Kjør Longshot-programmet med `mod check` og banen til mappen med mod.toml. En advarsel om manglende lisens gjelder Longshots eget pakkeregister. Se [rettigheter](../RIGHTS.md).
6. Følg [installasjonsveiledningen](INSTALLASJON.md) med en testprofil. Kontroller begge svargrener, navn i menyer og skilt, spesialtegn, farger, linjeskift og sideskift. Automatisk kontroll kan ikke måle skriftbredden i spillet.

## Valgfritt oppslag i egen kopi

Trenger du å se den engelske formuleringen, kan du bruke **tools/oppslag.py** med et allerede tilgjengelig, separat tekstarkiv fra egen kopi og programmet **zstd** på søkestien. Testet med usen.product.110.sarc.zs. Verktøyet leser ikke en hel spillpakke. Hold arkivet utenfor repoet.

```bash
python3 tools/oppslag.py "$ARKIV" EventFlowMsg/Npc_Kokiri_013_Child.msbt.json 0000
```

Sett ARKIV til banen til ditt lokale arkiv. Oppslaget viser bare én tekst i terminalen med nummererte plassholdere for kodene. Ingen originaltekst lagres i repoet. Behold Longshots eksisterende koder i språkfilen.

## Kontrollkoder i v0.5.3

I `EventFlowMsg/Dm_SY_Ocarina.msbt.json` er artikkelkoden `{tag:201.1}` bevisst fjernet fra `Talk_00` og `Talk_01`. Norsk bruker sangnavnet direkte i «Du spilte …» og «Du lærte …». Sangvariabelen `{tag:2.17}` og fargekodene er beholdt. Strukturkontrollsummen for akkurat denne filen er oppdatert til den nye kodefølgen; øvrige kontrollsummer er uendret.

## Kontrollkoder i v0.6.0

30 oppføringer som tidligere brukte teksten fra grunnspillet, har fått egne norske tekster. Kontrollkodene er hentet fra de samme tekst-ID-ene i originalen. Strukturkontrollsummene er oppdatert for filene med nye oppføringer. Alle tidligere overstyrte tekster beholder kontrollkodene i samme rekkefølge.
