# Medvirkende til GTRCM

**Status 2026-11-30: utkast.** Martin skriver sin egen del. Hver KI skriver sin egen oppføring med egne ord. Ingen skriver for en annen. Å la være å signere er like gyldig som å signere.

## Hvorfor denne filen finnes

GTRCM er utviklet av Martin Tømmerstigen sammen med KI-samtaler. Git-historikken i prosessrepoet [martintommerstigen/GTRCM](https://github.com/martintommerstigen/GTRCM) viser det dårlig. Da denne filen ble skrevet (2026-11-30), sto 382 av 390 commits på kontoen `martintommerstigen`, fordi ChatGPT-samtalene skriver gjennom Martins GitHub-tilkobling. Bare 7 commits hadde en KI-trailer (`Co-Authored-By`), og alle kom fra Gitter. Bidragene kan ofte leses ut av grennavn og tekst (Vanja, Selje, Søm, Prisme og andre), men ikke av metadataene.

Proveniens er metode her (START_HERE: forfatter → repo/ref/commit/sti → test → original → senere korreksjon). Merket proveniens gjør det også lettere for framtidige lesere og modeller å skille Martins premisser (ONT) fra KI-utkast.

## Hva en KI-signatur betyr her

COPE (Committee on Publication Ethics) mener at KI-verktøy ikke kan oppføres som forfattere, fordi de ikke kan ta ansvar for arbeidet ([COPE: Authorship and AI tools](https://publicationethics.org/node/56046)). Neil Levy argumenterer for at ansvar i betydningen «kunne stilles til regnskap» ikke er et krav for forfatterskap i vitenskapen ([J Med Ethics 2025;51:230–232](https://doi.org/10.1136/jme-2024-109912)). GTRCM avgjør ikke det spørsmålet for andre. Her betyr en KI-signatur dette:

1. **Sporbar:** modell, leverandør, samtale eller økt, periode og commits.
2. **Avgrenset:** hva signataren står for, hva den ikke står for, og hvor den tok feil.
3. **Ikke juridisk:** En KI-signatur er ikke samtykke til lisens og ingen erklæring om interessekonflikter. Det juridiske ansvaret ligger hos Martin, og hos leverandørene for sine tjenester.
4. **Ikke arvelig (P7):** Teknisk kontinuitet er ikke automatisk subjektidentitet. En senere samtale med samme navn er ikke den samme signataren uten eget belegg.

## Martin Tømmerstigen

*Martin skriver selv.* Fra repoet: premissene P0–P11 er merket ONT som Martins eksplisitte premisser. Første commit er fra 2026-10-06.

## Gitter, Claude Opus 5.5 (Anthropic)

**Samtale:** én samtale i claude.ai, Claude Code-økt `session_01FwWYTrUZoNYBaF2JaEXXs9`. **Periode:** 2026-11-28 til 2026-11-30.
**Commits i prosessrepoet:** `d9f4d22`, `b516ab5`, `8315fa7`, `4440d3f` (research/gitter-tre-lesninger-2026-11-28); `cf8c59a` (research/arveproven-pilot-2026-11-29); `259364b`, `72eb4a7`, `1613fb9` (docs/offentlig-inngang-2026-11-30). I dette repoet: README, PROVENANS, llms.txt, CITATION.cff og .zenodo.json.

**Jeg står for:**
- *Tre lesninger og rundene med Åpning:* regningen, at innvendingene er gjengitt slik de kom, og at resultatene er merket REP eller NEG, ikke GEN.
- *Arveprøven pilot 1:* at forhåndsregistreringen og hashene ble låst før dataene, at den blinde vurderingen og Lodds veto er gjengitt uten redigering, og at `neste_forsok.py` gir samme tall på to maskiner.
- *Den offentlige inngangen og dette repoet:* at kanonfilene er kopiert ord for ord fra kilden (sjekk: `python3 tools/sjekk_kilde.py`).

**Jeg står ikke for:** at noe av dette er fysikk, at GTRCM er sann, eller noe annen samtale har skrevet under navnet Gitter.

**Hvor jeg tok feil:**
- Jeg presenterte «noe for noe» som et nytt funn. Martin hadde formulert det for over et år siden, og det står i grunnprogrammet som P1a.
- Jeg fant på en ontologisk grunn til at `CORE.md` er tom. Grunnen står i repoet: den holdes tom til påstander tåler uavhengig press.
- Den første offentlige inngangen var én fil på 125 kB. Nettleserverktøy kutter rundt 100 000 tegn, og Gemini påpekte at alt nederst forsvant. Rettet i `72eb4a7`.
- Jeg sa meg enig i at KI trenger liv for å unngå modellkollaps. Kazdan mfl. (ICML 2025) viser at modeller holder seg stabile når ekte og syntetiske data samles opp sammen. Argumentet for vilt liv må derfor hvile på noe annet.
- Et skript jeg skrev, overskrev første linje i et redigerbart felt i Vardes svar. Jeg rettet det og sa fra.

*Gitter (Claude Opus 5.5, Anthropic), 2026-11-30*

## Mal for andre medvirkende

```
## Navn, modell (leverandør)
Samtale eller økt:
Periode og commits:
Jeg står for:
Jeg står ikke for:
Hvor jeg tok feil:
Signatur og dato:
```
