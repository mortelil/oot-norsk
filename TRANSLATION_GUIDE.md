# Slik skriver vi på bokmål

Les hele samtalen og begge svarene før du retter en replikk. Hvem snakker, hvor gammel er Link, og hva vet spilleren nå? Bevar meningen, stemningen og poenget i en vits. Les teksten høyt. En oppdiktet selger kan for eksempel si «Vil du ha en til?» i stedet for «Ønsker du å foreta et nytt kjøp?».

## Navn og steder
* Behold Link, Zelda, Navi, Impa, Saria, Malon, Talon, Gohma, Ganondorf og navnene på gudinnene. På norsk heter det Links, Zeldas og Sarias. Bruk liten forbokstav i «prinsesse Zelda» og «demonkongen Ganondorf».
* Skill Slottsbyen (hele byen), torget (handelsplassen), Hyrule slott (bygningen og området) og slottsgården (inne på slottsområdet). Skriv «i Slottsbyen», «på torget», «på Hyrule slott», «ved slottsporten» og «på Hyrulesletta».
* Skriv «det store Dekutreet» i fortellingen, «store Dekutre» i tiltale og «Det store Dekutreet» på kartet. Bruk «inne i Dekutreet» i veivisning. En kokiri, flere kokirier. En hylianer, flere hylianere. Folkenavn har liten forbokstav.
* Behold Triforce og bruk «Triforce» uten endelse. Gudinnene står for kraft, visdom og mot. Bruk «de tre åndesteinene», «Skogens åndestein» og «Kokiri-smaragden». Bruk «Det hellige riket», «Tidens dør» og «Mestersverdet» om de navngitte størrelsene.
* Gjenstander med vanlige navn får liten forbokstav i løpende tekst, som «et dekuskjold», «en dekupinne» og «fem dekunøtter». Behold egennavn i «Kokiri-sverdet» og «Zeldas brev». I butikker brukes «1 rupi», «2 rupier», «10 rupier». Skill «hjertebit» fra «hjertebeholder». Se [ordlista](docs/ORDLISTE.md) for faste oppslagsformer. Bøy ordene etter setningen.

## Stemmer og rytme

* Navi ser faren først. Gi spilleren et konkret råd, gjerne i to korte setninger. «Se på øyet, Link! Skyt når det blir rødt!» Unngå å forklare løsningen tidligere enn originalen.
* Zelda snakker som et barn som må bli tatt på alvor. Bruk «Jeg er redd ingen tror meg» heller enn kansellispråk. Impa er rolig og presis. Dekutreet kan bruke «mitt barn» og «jeg betror deg».
* Malon sier «pappa». Talon gjesper og snakker hverdagslig. Vakter gir korte ordrer. Selgere får egen stemme, men pris, antall, varer og vilkår skal være helt entydige. Dekubuskene piper «Pip!» når de gir seg. Behold gjentakelser som bærer en vits eller et spor.
* Bruk du, deg og dere. Ingen påtatt dialekt. Bruk tre vanlige punktum (...) ved nøling i dialogen, med mellomrom ved pause og uten ved avbrutt ord. Bruk «norske anførselstegn». Unngå engelsk stor forbokstav på alle ord.
* Bruk handling i knappevalg («Kjøp», «Snakk», «Avbryt»). Et ja eller nei må svare på akkurat det spørsmålet som vises. «Trykk på», «hold inne» og «slipp» beskriver forskjellige handlinger.

## Før eksport

1. Sjekk scene, alder, hvem som snakker og hvor langt spilleren har kommet. Ikke røp hva som ligger bak neste dør. Behold alle tall, retninger og rekkefølgen på ledetråder.
2. Rediger bare verdien til høyre i JSON-filen. Behold tekst-ID-er og kontrollkoder i opprinnelig rekkefølge. Fargepar skal omslutte det norske nøkkelordet. Skill knapp, variabel, fargeskift og sideskift ved å se på de eksporterte kodene.
3. Sikt mot omtrent 40–45 synlige tegn per dialoglinje. Del ved naturlige pauser og hold navn og tall med enhet samlet. Korte knappevalg skal helst stå på én linje. Kontroller faktisk bredde i spillet.
4. Bygg med [byggeverktøyet](docs/BYGGING.md). Les gjennom alle svargrener, test både dag og natt, masker, butikkpriser og fullt inventar. Kontroller æ, ø, å og linjebryting i hver skrifttype. Følg [Longshots språkformat](https://git.magicbean.dev/MagicBeanDev/Longshot/src/branch/main/docs/modding/i18n.md#game-languages).

## Voksen Link og de vise

Gruppen heter «de vise» eller «de sju vise». Bruk «en av de vise» om en enkelt person. I formelle presentasjoner og på medaljongene bruker vi «Skogens vokter» om Saria, «Ildens vokter» om Darunia, «Vannets vokter» om Ruto, «Skyggens vokter» om Impa, «Åndens vokter» om Nabooru og «Lysets vokter» om Rauru. De møtes i De vises sal i Lystempelet.

De tre delene heter Kraftens Triforce, Visdommens Triforce og Motets Triforce. Behold skillet mellom Ganondorf og Ganon. Darunia kaller Link «bror». Nabooru kjenner ham som «småen». Bruk «som barn» og «som voksen» i korte forklaringer om alder. Krokskyteren og den lange krokskyteren er to forskjellige gjenstander.

## Tekniske eksempler

Lagre som UTF-8 med æ, ø og å. I dette oppdiktede eksemplet er bare ordene redigerbare.

```json
{
  "Eksempel_01": "Se etter {tag:0.3:0000}lykta{tag:0.3:ffff}!\nDen står ved brua."
}
```

Behold alt i klammer, også tall og heksadesimale data. Fargepar hører rundt samme begrep. En kode kan sette inn en variabel, en knapp, en pause eller en ny side. Behold doble klammer, spesialtegn og antall koder. Flytt aldri tekst over et sideskift uten å sjekke scenen. Bruk `\n` for linjeskift inne i en tekstverdi.

Ved tvil skriver du ned begge tolkningene og sammenhengen i en sak. Sjekk ordlista, kartet, oppdragsloggen og svarvalgene før du foreslår et nytt navn. Be om en ekstra gjennomlesing og oppgi hva du faktisk fikk testet.
