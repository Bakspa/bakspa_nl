---
title: "Uren of story points? Zo stuur je op de inzet van mensen in je ART"
slug: uren-of-story-points-inzet-art
date: 2026-12-01T09:00:00
description: "In veel ART's leven twee werelden naast elkaar: finance rekent in uren, de teams in story points. Externen verantwoorden elk uur, internen vallen op de grote hoop, en soms staat iemand voor 120% ingepland. Wat een story point echt is, wat het kost, en welke keuzes je kunt maken die bij jouw ART passen."
image: /img/blog/uren-of-story-points-inzet-art.png
hide_table_of_contents: true
unlisted: true
---

![Illustratie: links de wereld van uren, per persoon, met de vraag of iemand effectief wordt ingezet en een externe die voor 120% is ingepland. Rechts de wereld van story points, per team, met de vraag wat de ART oplevert. Daaronder: er is niet één oplossing, wel een keuze die bij je ART past.](/img/blog/uren-of-story-points-inzet-art.png)

In bijna elke ART die ik tegenkom, leven twee werelden naast elkaar. De teams plannen in story points. Finance, inkoop en de hiring managers rekenen in uren. En ergens in het midden zit iemand die die twee met een spreadsheet aan elkaar probeert te knopen.

<!-- truncate -->

Na een paar iteraties kun je best uitrekenen wat een story point kost en hoeveel tijd er gemiddeld in gaat. Maar dan beginnen de vragen pas. Geldt één story point voor het hele team, voor een groepje of voor één persoon? En waarom moet de externe elk uur verantwoorden, terwijl niemand vraagt waar de uren van de interne collega naast hem blijven? Ik zie zelfs externen die voor 120% zijn ingepland.

Er is niet één goede oplossing. Wel een paar keuzes, en die kun je bewust maken. Daarover gaat dit artikel.

## Twee werelden, twee vragen

Uren en story points zijn geen twee manieren om hetzelfde te meten. Ze beantwoorden een andere vraag.

<div className="compare">

| | Uren | Story points |
|---|---|---|
| Welke vraag beantwoordt het? | Wat kost deze persoon, en waar gaat zijn tijd naartoe? | Hoeveel werk kan dit team aan, en wanneer is iets klaar? |
| Eenheid | De persoon | Het team |
| Wie heeft er iets aan? | Finance, inkoop, de hiring manager | Het team, de PO, de PM en de RTE |
| Waar het misgaat | Je stuurt op bezetting in plaats van op wat er klaar is | Points worden uren in vermomming, of een prestatiecijfer per persoon |

</div>

Beide vragen zijn terecht. Een organisatie moet weten wat iets kost, en een ART moet kunnen plannen. Het gaat mis als je de ene eenheid gebruikt om de vraag van de andere te beantwoorden.

## Wat een story point is, en wat niet

In de SAFe®-trainingen (onder andere SAFe® for Teams en AI-Empowered POPM) is een story point een relatieve maat voor de omvang van een story. Het is één getal voor een combinatie van vier dingen: **hoeveelheid werk, complexiteit, kennis en onzekerheid.** Uitdrukkelijk niet alleen tijd. Het team schat samen, bijvoorbeeld met estimating poker, ten opzichte van de kleinste story.

Daarmee is de eerste vraag meteen beantwoord: **een story point is van het team.** Niet van een persoon en niet van een groepje binnen het team. De ontwikkelaar, de tester en de analist schatten samen één getal voor het hele werk, en de velocity is wat het team samen afmaakt.

SAFe® gaat wel een stap verder dan Scrum. Omdat features en epics vaak meerdere teams raken, wil je dat een punt in team A ongeveer even groot is als een punt in team B. Daarvoor geeft SAFe® een [gemeenschappelijk startpunt](https://scaledagileframework.com/iteration-planning/): acht punten per fulltime teamlid per iteratie, één punt eraf per vrije dag, en een story van ongeveer een halve dag bouwen en een halve dag testen als referentie voor 1. Daarna rekent het team met de gemeten velocity. Wibas legt goed uit dat [dit een startpunt is en geen omrekentabel](https://wibas.com/blog/?p=6754). Wie blijft rekenen met "1 punt is 1 dag", heeft gewoon uren met een andere naam.

Mike Cohn zegt het nog scherper: [zodra je zegt dat één punt gelijk is aan een vast aantal uren, ben je het voordeel van story points kwijt](https://www.mountaingoatsoftware.com/blog/dont-equate-story-points-to-hours). En Ron Jeffries, die de punten waarschijnlijk heeft bedacht, schrijft dat [hij er spijt van heeft](https://ronjeffries.com/articles/019-01ff/story-points/Index.html). Niet vanwege het idee, maar vanwege hoe ze misbruikt worden. Ze waren juist bedoeld om management niet te laten sturen op uren per taak.

## Wat kost een story point?

Dat mag je gewoon uitrekenen. Sterker nog, SAFe® Agile Product Management leert het je. De rekensom heeft drie stappen:

<div className="checks">

- Bereken de gemiddelde **totale kosten van het team per PI** (alles erin: salarissen, tarieven, overhead).
- Deel dat door de gemiddelde **velocity per PI**. Dat zijn je gemiddelde kosten per story point.
- Vermenigvuldig de schatting van een feature met die kosten per punt. Dan heb je een **kostenraming per feature**, en opgeteld per epic.

</div>

Een voorbeeld met verzonnen getallen. Een team van acht mensen kost samen € 220.000 per PI. Het team maakt gemiddeld 220 punten per PI af. Een punt kost dus gemiddeld € 1.000, en een feature van 40 punten zo'n € 40.000. Wie het in tijd wil zien: acht mensen, tien weken, 36 uur per week is 2.880 uur, dus gemiddeld zo'n 13 uur per punt.

Let op het woord **gemiddeld.** Die 13 uur gaat over het hele team over een hele PI. Het zegt niets over hoeveel uur de tester aan story X heeft besteed, en dat hoort het ook niet te doen. De trainingen zeggen er eerlijk bij dat de raming zo goed is als de velocity en de kosten per punt, en dat die vanzelf beter worden naarmate je meer data hebt.

Waar het misgaat:

<div className="checks">

- **Punten per persoon tellen.** Dan gaat iedereen voor zijn eigen punten in plaats van voor de story van het team.
- **Teams vergelijken op velocity.** Dan worden de punten groter, niet het werk.
- **Kosten per punt als prestatiecijfer.** Het is een rekenhulp voor ramingen, geen maatstaf voor hoe goed een team werkt.

</div>

## Extern versus intern: waarom meten we met twee maten?

Nu het lastigste deel. In veel organisaties zie ik dit patroon:

<div className="checks">

- De **externe** schrijft uren per taak, zodat de hiring manager kan nagaan of hij effectief wordt ingezet. Hij is een zichtbare kostenpost met een uurtarief.
- De **interne** collega in hetzelfde team schrijft uren op een algemene kostenplaats, of helemaal niet. Zijn uren vallen op de grote hoop.
- In de **capaciteitsplanning** staat de externe vol ingepland, soms voor 120% over twee teams, omdat elk uur dat hij niet "productief" is geld kost.

</div>

Begrijpelijk vanuit de kostenkant. Maar het werkt tegen je, om drie redenen.

### 1. Een team van 120% wordt langzamer, niet sneller

Donald Reinertsen laat zien dat [een ontwikkelproces draaien op bijna volledige bezetting economisch rampzalig is](https://v5.scaledagileframework.com/?p=22083). Hoe hoger de bezetting, hoe langer de wachtrijen, en die groeien niet gelijk op maar steeds sneller. Werk ligt dan niet stil omdat mensen niets doen, maar omdat iedereen vol zit. Daarom vraagt SAFe® om onderhanden werk te beperken, en is de IP-iteratie onder meer een buffer voor wat anders loopt dan gepland.

En wie over twee teams verdeeld is, verliest ook nog tijd aan schakelen. Gerald Weinberg hield als vuistregel aan dat [je bij twee projecten tegelijk zo'n 20% van je tijd kwijt bent aan wisselen](https://www.scrum.org/node/47056). Die 120% op papier is in werkelijkheid minder dan 100% voor allebei de teams.

### 2. Je meet de verkeerde eenheid

Een team levert waarde, niet een individu. Als de externe zijn uren per taak moet verantwoorden, gaat hij optimaliseren voor zijn eigen urenstaat. Helpen bij een story van een collega, pairen of een tester uit de brand helpen, past slecht in een taakcode. Precies het gedrag dat een team sterk maakt, wordt onzichtbaar of zelfs verdacht.

### 3. Het kan juridisch gaan knellen

Dit is geen juridisch advies, maar wel iets om bij stil te staan. Sinds 2025 handhaaft de Belastingdienst weer op de Wet DBA. Een van de vragen daarbij is of er sprake is van leiding en toezicht. Als opdrachtgever moet je onder andere kunnen laten zien dat [een zzp'er niet onder leiding en toezicht werkt en niet op dezelfde manier wordt aangestuurd als medewerkers in loondienst](https://www.randstad.nl/werkgevers/acties/wet-dba). In 2026 gold nog een zachte landing; [vanaf 1 januari 2027 vervalt die](https://ondernemenmetpersoneel.nl/orienteren/dienstverbanden/wet-dba-gevolgen-zzpers). Een hiring manager die per taak controleert hoeveel uur een zelfstandige ergens aan besteedt, schuift daarmee richting toezicht. Overleg dus met je juridische of HR-afdeling hoe je externen aanstuurt. Voor externen via een detacheerder gelden weer andere regels.

## De keuzes die je kunt maken

Er is geen oplossing die overal past. Wel een handvol keuzes, die je ook kunt combineren. Per keuze waar hij goed past.

### Keuze 1: uren blijven, maar op teamniveau

Externen en internen schrijven uren op het team of de ART, niet op taken. Finance heeft zijn uren, de capaciteitsplanning gebruikt **beschikbaarheid** (wie is er hoeveel dagen), en het team plant zelf het werk.

*Past bij:* organisaties waar uren nodig zijn voor facturen, subsidies of activering van ontwikkelkosten, en waar je de stap naar teambudgetten nog niet kunt zetten. Het is de kleinste verandering met het grootste effect op gedrag.

### Keuze 2: story points voor planning, kosten per punt voor ramingen

De SAFe®-route uit de rekensom hierboven. Teams plannen en schatten in story points, en PM en Business Owners krijgen een kostenraming per feature en epic. Uren worden een gemiddelde op teamniveau, geen controlemiddel.

*Past bij:* ART's met stabiele teams die al een paar PI's draaien, en een organisatie die per feature of epic wil kunnen afwegen wat iets kost. Werkt slecht als teams steeds van samenstelling wisselen.

### Keuze 3: het team is de eenheid van kosten

Je kijkt niet meer naar kosten per persoon of per story, maar naar **kosten per team of per ART per PI.** Een team van acht kost zoveel per PI, en de vraag is wat het in die PI heeft opgeleverd: PI-doelen, business value, voorspelbaarheid. Dit is de stap naar [Lean Budgets](https://www.scaledagileframework.com/budgets/), waarin je waardestromen financiert in plaats van projecten. Volgens Scaled Agile zijn mensen in stabiele, langlopende ART's ook productiever dan in tijdelijke projectteams.

*Past bij:* organisaties die op weg zijn naar Lean Portfolio Management, of een ART met een eigen budget. Het vraagt dat finance en management de vraag "is deze persoon effectief?" vervangen door "levert dit team waarde?"

### Keuze 4: niet schatten, maar tellen

Sommige teams stoppen met story points en tellen gewoon hoeveel stories ze per iteratie afmaken (throughput). Met die historie maak je een [prognose met Monte Carlo-simulatie](https://www.scrum.org/resources/blog/agile-forecasting-techniques-next-decade): geen enkele datum, maar een kans. "85% kans dat het voor week 12 klaar is." Daniel Vacanti schreef er de boeken over.

*Past bij:* volwassen teams die hun stories klein en ongeveer even groot maken. Minder geschikt als je over meerdere teams heen in één eenheid wilt rekenen, wat SAFe® juist met genormaliseerde punten probeert.

### Keuze 5: externen anders contracteren

Spreek met leveranciers een **capaciteit per PI** af voor een team, of een resultaat per PI, in plaats van uren per persoon per taak. SAFe® beschrijft hiervoor het [Managed-Investment Contract](https://www.scaledagileframework.com/agile-contracts): een vast investeringsniveau per periode, met elke PI een moment om bij te sturen, op te schalen of af te bouwen.

*Past bij:* ART's met veel externen of een vaste leverancier die hele teams levert. Het vraagt inkoop aan tafel, en dat kost tijd.

### Welke keuze past bij jou?

<div className="compare">

| Jouw situatie | Begin met |
|---|---|
| Finance heeft uren nodig, de rest moet nog groeien | Keuze 1: uren op team- of ART-niveau |
| Stabiele teams, behoefte aan ramingen per feature of epic | Keuze 2: kosten per story point |
| Op weg naar Lean Portfolio Management | Keuze 3: het team als eenheid van kosten |
| Volwassen teams met kleine, gelijke stories | Keuze 4: throughput en Monte Carlo |
| Veel externen of een vaste leverancier | Keuze 5: capaciteit per PI contracteren |

</div>

## Vijf spelregels, welke keuze je ook maakt

<div className="checks">

- **Niemand staat voor meer dan 100% ingepland.** En plan liever op 80% dan op 100%. Wat er overblijft, is geen verspilling maar ruimte voor het onverwachte.
- **Story points zijn van het team.** Nooit per persoon tellen, nooit teams ermee vergelijken.
- **Internen en externen tellen in de planning even zwaar mee.** In PI Planning is iedereen capaciteit van het team, met dezelfde regels voor vrije dagen en verdeling over teams.
- **Effectiviteit meet je op teamniveau.** Met PI-doelen, business value en voorspelbaarheid, niet met urenstaten per taak.
- **Eén persoon, één team.** Als iemand toch over twee teams verdeeld is, maak dan zichtbaar wat dat kost aan schakelen.

</div>

## Wie doet wat?

Kort, want het verschilt per organisatie:

<div className="checks">

- De **RTE** bewaakt dat capaciteit realistisch is en maakt overbezetting zichtbaar. Een externe op 120% is een risico voor de PI, en dat hoort op het ROAM-bord.
- De **Product Manager** gebruikt de kosten per punt of per PI om features af te wegen, en vertaalt die naar de taal van finance.
- De **Product Owner** en het **team** schatten en plannen het werk. Uren per taak zijn daar niet voor nodig.
- De **hiring manager** of **People Manager** beoordeelt externen en internen op hun bijdrage aan het team, met input van PO en RTE, en niet op hun urenstaat.
- **Business Owners** en finance spreken af in welke eenheid de ART verantwoording aflegt. Leg dat besluit één keer vast, in plaats van het elke PI opnieuw te voeren.

</div>

## Tot slot

Uren en story points zijn geen vijanden. Uren vertellen wat iets kost, story points helpen een team plannen. Het gaat mis als je met uren het team wilt besturen, of met story points de mensen wilt beoordelen. En het gaat helemaal mis als je internen en externen met twee maten meet, en de externe daarna voor 120% inplant.

Kies dus bewust welke vraag je met welke eenheid beantwoordt. Daarmee heb je het belangrijkste al gedaan.

In welke eenheid legt jouw ART verantwoording af, en meet je internen en externen daarbij met dezelfde maat?

<Cta titel="Capaciteit, kosten en planning op één lijn?">

In de AI-Empowered SAFe® Release Train Engineer-training werken we aan capaciteit en voorspelbaarheid van de ART. In SAFe® Agile Product Management rekenen we features en epics door, ook in geld. En in SAFe® Lean Portfolio Management gaat het over Lean Budgets en het financieren van waardestromen in plaats van projecten. In-house of privé, met jullie eigen ART en jullie eigen urenstaten als casus.

</Cta>

<DeelOpLinkedIn tekst="Herkenbaar?" />

*Lees ook:* [Wie doet wat? PM, PO, RTE en SM in één RACI](/blog/raci-pm-po-rte-sm) · [Wat doet AI met de rollen in je ART?](/blog/ai-effect-rollen-raci)

## Bronnen

- Scaled Agile, Inc. – SAFe® for Teams, AI-Empowered SAFe® POPM en SAFe® Agile Product Management (cursusmateriaal: story points, normalized estimating, kosten per story point)
- [SAFe® – Iteration Planning](https://scaledagileframework.com/iteration-planning/)
- [wibas – Agile Estimation in SAFe: Debunking Myths and Clarifying Practices](https://wibas.com/blog/?p=6754)
- [Mountain Goat Software (Mike Cohn) – Don't Equate Story Points to Hours](https://www.mountaingoatsoftware.com/blog/dont-equate-story-points-to-hours)
- [Ron Jeffries – Story Points Revisited](https://ronjeffries.com/articles/019-01ff/story-points/Index.html)
- [SAFe® – Principle #6: Visualize and limit WIP, reduce batch sizes, and manage queue lengths](https://v5.scaledagileframework.com/?p=22083)
- [Scrum.org – The Financial Cost of Task Switching (Weinberg)](https://www.scrum.org/node/47056)
- [Randstad – Wet DBA in 2026](https://www.randstad.nl/werkgevers/acties/wet-dba)
- [Ondernemen met Personeel – Wet DBA: gevolgen voor zzp'ers en opdrachtgevers](https://ondernemenmetpersoneel.nl/orienteren/dienstverbanden/wet-dba-gevolgen-zzpers)
- [SAFe® – Lean Budgets](https://www.scaledagileframework.com/budgets/)
- [Scrum.org – Agile Forecasting Techniques for the Next Decade](https://www.scrum.org/resources/blog/agile-forecasting-techniques-next-decade)
- [SAFe® – Agile Contracts](https://www.scaledagileframework.com/agile-contracts)
- Donald G. Reinertsen – *The Principles of Product Development Flow* (2009)
- Gerald M. Weinberg – *Quality Software Management: Systems Thinking* (1992)
- Daniel S. Vacanti – *Actionable Agile Metrics for Predictability* (2015)
