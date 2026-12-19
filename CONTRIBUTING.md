# Bidra med en rettelse

Du kan bidra uten å installere utviklerverktøy. En god feilrapport er like nyttig som en ferdig rettelse.

## Meld fra

Velg [oversettelsesfeil eller teknisk feil](https://github.com/mortelil/oot-norsk/issues/new/choose). Oppgi hvem som snakker, hvor du er i spillet, om Link er barn eller voksen og hva som skjedde rett før. Ta med det korte norske utdraget som trengs og foreslå en bedre formulering. Forklar gjerne hva den endrer. Unngå personopplysninger, spillfiler og utdrag fra originalarkivet.

## Rett én tekst i nettleseren

1. Logg inn på GitHub. Søk i dette repoet etter noen særpregede norske ord i anførselstegn. Bruk et kortere utdrag hvis et linjeskift eller en kode deler opp teksten. Du kan også bla i [språkfilene](translations/nb-NO). **EventFlowMsg** inneholder mye av dialogen. **ActorMsg** inneholder blant annet gjenstander. **ChallengeMsg** inneholder oppdrag, og **LayoutMsg** inneholder menytekster.
2. Åpne filen og finn riktig tekst med Ctrl+F. Navnet til venstre er tekst-ID-en. En ID som `0000` kan forekomme i flere filer, så ta med filnavnet når du melder feil.
3. Velg **Fork → Create fork** for å lage din kopi. Åpne samme fil der og velg blyanten. GitHub kan også foreslå en fork når du prøver å redigere direkte.
4. Endre bare ordene mellom anførselstegnene til høyre. Behold ID, koder i klammer, variabler, spesialtegn, komma og rekkefølge. Ikke formater hele filen på nytt. Les [standarden](TRANSLATION_GUIDE.md) og [ordlista](docs/ORDLISTE.md).
5. Velg **Commit changes**, beskriv rettelsen og lagre på en ny gren. Velg **Contribute → Open pull request** eller gå til **Pull requests → New pull request → compare across forks**. Velg din gren som kilde og **mortelil/oot-norsk → main** som mål.
6. Les gjennom forskjellen og velg **Create pull request**. Fortell hvor teksten vises og om du har prøvd den i spillet. Det er greit å skrive at den ikke er testet.

## Ved større endringer

Diskuter navn og andre gjennomgående valg i en sak først. [Bygg og test lokalt](docs/BYGGING.md) hvis du kan. Kontroller svaralternativer, tall, farger og linjebryting i sammenheng. Ikke legg ved ZIP-filer, lokale arkiver eller engelske kildetekster. Se [rettigheter](RIGHTS.md).
