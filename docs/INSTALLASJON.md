# Installer norsk bokmål

Start med en fungerende Longshot-profil og din egen kopi av spillet. Start spillet én gang og lukk det helt. Behold sikkerhetskopi av profilen før du endrer oppsettet. Bruk profilen du faktisk spiller med.

## 1. Velg riktig fil

Åpne [siste utgivelse](https://github.com/mortelil/oot-norsk/releases/latest). Under **Assets** velger du **OOT-Norsk-Longshot-v0.5.2.zip**. GitHubs «Source code» er for bidragsytere. Filen som slutter på .sha256 er en valgfri sjekksum.

Longshot kan lese ZIP-filen direkte. Du kan også høyreklikke filen og velge å pakke den ut. Da får du mappen **oot-norsk** med mod.toml, LES-MEG.txt og languages/nb-NO. Bruk i så fall banen til mappen som inneholder mod.toml i stedet for ZIP-filen i kommandoen. Modverktøyet legger filene under **mods** i valgt profil. Du trenger ikke kopiere noe inn i spillarkivet.

## 2. Legg til pakken

Eksemplene bruker Longshots eget kommandolinjeverktøy. Åpne terminalen i mappen med Longshot-programmet. Erstatt eksempelbanene med dine egne. En profilmappe kjennes igjen på filen **profile.json**. Pass på at du bruker Longshot-programmet og ikke bare startprogrammet.

### Linux og SteamOS

Testet med Linux-utgaven av Longshot 4.2.0 i en separat profil i et SteamOS-oppsett. På Steam Deck kan du bruke skrivebordsmodus og Konsole. Vis skjulte mapper med **Ctrl+H** i Dolphin. I oppsettet som ble undersøkt lå programmet under `~/.local/share/longshot/versions/<versjons-ID>/`. Velg mappen for versjonen profilen bruker. Åpne terminalen der. Hvis din profil heter noe annet enn default, eller nettleseren lagret filen et annet sted, endrer du variablene først.

```bash
profil="$HOME/.local/share/longshot/profiles/default"
pakke="$HOME/Downloads/OOT-Norsk-Longshot-v0.5.2.zip"
./Longshot.x86_64 --profile "$profil" mod add "$pakke"
./Longshot.x86_64 --profile "$profil" mod languages
```

### Windows

Eksemplet følger Longshots kommandosyntaks og er ikke testet på Windows. Åpne PowerShell i mappen med Longshot.exe. **D:\MinProfil** er et eksempel. Bruk den faktiske mappen med profile.json.

```powershell
$profil = 'D:\MinProfil'
$pakke = "$HOME\Downloads\OOT-Norsk-Longshot-v0.5.2.zip"
.\Longshot.exe --profile "$profil" mod add "$pakke"
.\Longshot.exe --profile "$profil" mod languages
```

## 3. Velg språk og kontroller resultatet

Se etter **nb-NO** og **Norsk bokmål** fra **mortelil/oot-norsk** i listen. Start spillet og åpne menyen med Insert. Bruk et tastatur hvis du mangler tasten. Under **Gameplay** velger du **Game language → Norsk bokmål**. Start spillet på nytt. Kontroller en samtale i Kokiri-skogen og se etter æ, ø og å. Valget **Menu language** styrer et annet grensesnitt.

## Oppdater, slå av eller fjern

Lukk spillet. Bruk samme terminal og variabler som over. Endre pakkevariabelen til den nye filen ved oppdatering. Velg én kommando i tabellen. Erstatt delen fra og med `mod` i installasjonskommandoen med den viste teksten. Behold programnavn og profil.

| Handling | Kommando etter profilen |
|---|---|
| Oppdater samme mod | `mod add "$pakke" --replace mortelil/oot-norsk` |
| Slå på | `mod enable mortelil/oot-norsk` |
| Slå av | `mod disable mortelil/oot-norsk` |
| Avinstaller | `mod remove mortelil/oot-norsk` |
| Vis språk | `mod languages` |

Bytt gjerne til et innebygd språk før du avinstallerer. Start på nytt etter endringer. Har du den tidligere lokale testpakken **local/norwegian**, slå den av med `mod disable local/norwegian` før du legger til denne som ny mod. Begge registrerer nb-NO.

## Hvis noe går galt

- **Programmet finnes ikke.** Kontroller at terminalen er åpnet i riktig versjonsmappe. Bruk `mod --help` for å se hvilke kommandoer din utgave støtter.
- **Norsk mangler.** Kontroller profilbanen, aktiver pakken og les språklisten igjen. Se etter andre mods som tilbyr nb-NO.
- **Spillet er fortsatt på engelsk.** Kontroller Game language og start helt på nytt. Andre mods som endrer samme tekst kan ha forrang.
- **Filen avvises.** Last ned utgivelsens ZIP på nytt. Ved utpakking skal mod.toml ligge rett i mappen du legger til.
- **Én tekst er feil.** [Meld fra](https://github.com/mortelil/oot-norsk/issues/new/choose) med versjoner og sted.

Se også [Longshots dokumentasjon om spillspråk](https://git.magicbean.dev/MagicBeanDev/Longshot/src/branch/main/docs/modding/i18n.md#game-languages).
