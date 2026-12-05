---
title: "Iedereen vol ingepland, en toch niets af: plannen in een team met specialisten"
slug: plannen-met-specialisten
date: 2026-12-01T12:00:00
description: "Een analist, een tester, wat front-end en wat back-end. Dus geeft iedereen zijn eigen capaciteit op en plan je het werk per persoon vol. Herkenbaar, begrijpelijk, en precies de reden dat er aan het eind van de sprint zoveel bijna af is. Wat de SAFe®-trainingen zeggen, wat ik in de praktijk zie, en hoe je wél plant."
image: /img/blog/plannen-met-specialisten.png
hide_table_of_contents: true
---

![Illustratie: links een planning per persoon, waarin de analist, de front-end- en back-endontwikkelaars en de tester elk tot of over 100% zijn volgepland; de tester staat op 120%. Rechts een planning op flow: het team plant rond de flessenhals, met ruimte om elkaar te helpen. Daaronder: plan het werk, niet de mensen.](/img/blog/plannen-met-specialisten.png)

Je herkent het beeld vast. PI Planning, dag één, team breakout. Op het bord een matrix getekend met een kolom per persoon: de analist, twee back-enders, een front-ender, de tester en verticaal de verschillende stories. Iedereen geeft zijn beschikbaarheid op, en daarna wordt het werk ingepland tot elke kolom vol zit. De analist op 100%, de back-enders op 90%, de tester op 120%. "Dat lukt wel, we zijn er nu toch.". Nu heb je een mooie matrix dat inzicht geeft in de stories die je kunt afronden en of de teamleden "vol" zitten of niet.

<!-- truncate -->

Twee weken later, aan het eind van de eerste iteratie en iedereen heeft keihard gewerkt. Er staan acht stories in Progress en zijn "bijna klaar", en twee zijn er geaccepteerd. De tester heeft overgewerkt, de analist zat de tweede week met zijn handen in het haar omdat er niets meer te analyseren was, en de PO vraagt zich af waar de velocity gebleven is.

<div className="citaat">

plan het werk, niet de mensen.

</div>

## Waarom we toch per persoon plannen

Ik zal eerlijk zijn.... Ja, ik heb dit ook zo gedaan en dat gaf een goed gevoel van een mooie volle bezetting, maar effectief was het niet. Immers specialisten bestaan. Een back-ender test niet zomaar een release, en een tester bouwt niet even een API. Mike Cohn zegt het ook: [cross-functioneel betekent niet dat iedereen alles kan; op elk team zitten specialisten](https://www.mountaingoatsoftware.com/scrum-team).

Daarbij voelt plannen per persoon veilig. Je ziet in één oogopslag of iedereen "genoeg" te doen heeft. Voor een manager of hiring manager is dat geruststellend. En dan is de stap naar "iedereen vol" snel gezet.

Maar een team is geen verzameling agenda's. Een story is pas waarde als hij geanalyseerd, gebouwd, getest en geaccepteerd is. Het maakt niet uit hoe druk de analist was als de tester de flessenhals is.

## Wat de trainingen zeggen

De SAFe®-trainingen zijn hier opvallend helder, al lezen veel mensen eroverheen.

<div className="checks">

- **Iedereen geeft zijn beschikbaarheid op.** In Iteration Planning bepaalt elk teamlid zijn beschikbaarheid: vakantie, andere taken, vaste verplichtingen zoals onderhoud. Dat is capaciteit per persoon, en dat hoort er gewoon bij.
- **Maar de velocity van het team is het startpunt.** De gemiddelde velocity van de laatste iteraties, bijgesteld met die beschikbaarheid. Het team trekt stories tot de *gezamenlijke* capaciteit bereikt is, en daarna niet meer.
- **Een skill-check mag.** SAFe® for Teams noemt het letterlijk: sommige teams breken stories op in taken met uren, *om te controleren of ze de capaciteit én de vaardigheden hebben*. Een controle dus, geen verdeelsleutel.
- **Het hele team committeert zich.** Niet de tester aan zijn testwerk en de analist aan zijn analyses, maar het team aan de iteratiedoelen.
- **T-shaped skills en collectief eigenaarschap** zijn een bewezen werkwijze: diepe kennis in één vak, en brede vaardigheden daarnaast, zodat iedereen aan elk onderdeel kan werken.
- **Een flessenhals is vaak een schaars vak.** De RTE-training noemt als voorbeeld letterlijk een tekort aan een specialistische vaardigheid, zoals een data scientist. Werk stapelt zich daar op, en de rest van het systeem staat te wachten.
- **Overdrachten tussen teamleden zijn ook afhankelijkheden.** Ook als het team alle vaardigheden heeft, kan een reeks overdrachten van persoon naar persoon de flow ongezond maken.

</div>

De Advanced Scrum Master-training heeft er zelfs een examenvraag over: de "Sarah-flessenhals". Sarah is de enige die de oude logica kent, ze is met verlof en het team staat stil. De vraag aan de cursisten: hoe had collectief eigenaarschap dit voorkomen? Het antwoord: Pairing en peer review gaan volgens dezelfde training niet alleen over fouten vinden, maar over kennis delen en het risico verkleinen dat één persoon de flessenhals wordt.

De Scrum Guide is nog strenger: [binnen een Scrum Team zijn er geen subteams of hiërarchieën](https://www.scrumguides.org/scrum-guide.html), en het team beslist zelf wie wat doet, wanneer en hoe. Een kolom per specialisme op het bord is, eerlijk gezegd, een subteam in vermomming.

## Wat er misgaat als je iedereen volplant

<div className="compare">

| | Plannen op mensen | Plannen op flow |
|---|---|---|
| De vraag | Heeft iedereen genoeg te doen? | Wat krijgen we deze iteratie áf? |
| Wat je meet | Bezetting per persoon | Geaccepteerde stories, flow time |
| Wie bepaalt het tempo | Iedereen apart | De flessenhals |
| Lucht in de planning | Verspilling | Ruimte om te helpen en te leren |
| Aan het eind van de sprint | Veel bijna af | Minder gestart, meer klaar |

</div>

Niklas Modig en Pär Åhlström noemen dit de efficiëntieparadox. Ze onderscheiden [*resource efficiency*, zo goed mogelijk benutten van mensen en middelen, en *flow efficiency*, het werk zo snel en soepel mogelijk door het proces krijgen](https://www.shortform.com/summary/this-is-lean-summary-niklas-modig-and-par-ahlstrom). Hun waarschuwing: [wie te veel stuurt op benutting, krijgt flessenhalzen en minder output van het hele systeem](https://www.shortform.com/summary/this-is-lean-summary-niklas-modig-and-par-ahlstrom).

In de praktijk zie ik regelmatig de volgende vier patronen:

<div className="checks">

- **De tester als vuilnisbak van de sprint.** Alles komt in week twee tegelijk binnen. Wat niet getest is, rolt door, en de volgende sprint begint met een achterstand.
- **Iedereen begint, niemand maakt af.** Wie klaar is met zijn deel, pakt het volgende eigen taakje in plaats van een collega te helpen. Het bord loopt vol in de middelste kolommen.
- **De schaarse specialist wordt een wachtrij.** Hoe voller hij gepland staat, hoe langer het werk op hem wacht. Dat is geen gebrek aan inzet, dat is wachtrijtheorie.
- **Minder werk voelt als falen.** Een back-ender met twee dagen "lucht" krijgt er snel iets bij, terwijl die twee dagen precies nodig waren om de tester te ontlasten.

</div>

## Plan rond de flessenhals

Eliyahu Goldratt gaf met de Theory of Constraints een eenvoudig recept, de vijf focusstappen: [vind de beperking, haal er het maximale uit, stem al het andere daarop af, vergroot de capaciteit, en begin opnieuw](https://en.wikipedia.org/wiki/Theory_of_constraints). Vertaald naar een team met specialisten:

<div className="checks">

- **Vind de schaarste.** Kijk na de eerste ronde plannen per vak: waar zit de meeste vraag ten opzichte van de capaciteit? Meestal weet het team het antwoord al. Vaak is het testen of analyse, soms één persoon met unieke kennis.
- **Haal er het maximale uit.** Laat de specialist alleen doen wat alleen hij kan. Geen vergaderingen die anderen ook kunnen bijwonen, geen werk dat een collega kan voorbereiden.
- **Stem de rest daarop af.** Plan niet meer werk dan de flessenhals aankan, ook al hebben anderen nog ruimte. Gebruik die ruimte om de flessenhals te helpen: testgevallen voorbereiden, testautomatisering bouwen, alvast analyseren met de PO.
- **Vergroot de capaciteit.** Pairing, kennis delen, iemand erbij die het vak leert. Dit is waar T-shaping vandaan komt: niet als ideaal, maar als oplossing voor een concrete flessenhals.
- **Begin opnieuw.** Als de flessenhals verschuift, verschuift je aandacht mee.

</div>

## Hoe plan je een iteratie (of PI) met specialisten

<div className="selftest">

1. **Bepaal de teamcapaciteit** uit de gemiddelde velocity, bijgesteld met de beschikbaarheid van iedereen. Per persoon dus alleen: hoeveel dagen ben je er?
2. **Trek werk tot die teamcapaciteit**, in volgorde van de PO, met kleine stories die elk iets werkends opleveren.
3. **Doe één skill-check per vak**, grof: analyse, front-end, back-end, test. Zit een vak boven de 80%? Dan is dat je flessenhals voor deze iteratie.
4. **Plan rond de flessenhals.** Zet de stories zo op volgorde dat het werk gespreid bij de flessenhals aankomt, niet allemaal in week twee. Spreek af wie helpt: wie test mee, wie pakt de voorbereiding van de analist op.
5. **Laat bewust lucht bij de andere vakken.** Die lucht is niet voor nieuw werk, maar om de flessenhals te ontlasten en het vak van een ander te leren.
6. **Committeer als team** op de iteratie- of PI-doelen. Niet per persoon.

</div>

In PI Planning is het hetzelfde, maar dan over vijf iteraties. Zit een specialisme over meerdere teams heen krap, bijvoorbeeld één security-expert voor de hele ART, dan is dat een risico voor het ART-bord. ROAM het, en bespreek het in de management review. Daar mag je volgens de trainingen vier dingen doen: prioriteiten veranderen, de visie aanpassen, scope veranderen en *mensen verschuiven*.

## Maak wachten en ruimte zichtbaar op het bord

Plannen is één ding. Zien wat er tijdens de iteratie gebeurt, is iets anders. En daar schiet het standaardbord tekort.

Een bord met *To Do*, *In Progress* en *Done* laat vooral zien dat er veel "in progress" staat. Maar het vertelt niet of er aan die stories gewerkt wordt, of dat ze liggen te wachten. Een story die al drie dagen op de tester wacht, ziet er precies hetzelfde uit als een story waar de tester nu hard aan werkt. En de ontwikkelaar die eigenlijk niets te doen heeft, zie je helemaal niet.

De oplossing: **geef wachten een eigen plek op het bord.** Na elke overdracht van het ene vak naar het andere komt een wachtkolom. Bijvoorbeeld:

<div className="compare">

| Kolom | Soort | Wat het je vertelt |
|---|---|---|
| To Do | | Wat er klaarstaat voor de iteratie |
| In Analysis | werk | Waar de analist nu mee bezig is |
| **Ready for Development** | **wachten** | Vol = de ontwikkelaars kunnen door. Leeg = over een paar dagen zit het team zonder werk |
| In Progress | werk | Waar de ontwikkelaars nu mee bezig zijn |
| **Ready for Test** | **wachten** | Vol = de tester is de flessenhals. Hier stapelt het werk zich op |
| In Test | werk | Waar de tester nu mee bezig is |
| **Ready for Acceptance** | **wachten** | Vol = de PO komt niet aan accepteren toe |
| Done | | Geaccepteerd door de PO |

</div>

Met zo'n bord zie je in de Team Sync in één oogopslag twee dingen: **vertraging** (een volle wachtkolom) en **ruimte die eraan komt** (een lege wachtkolom vóór iemand). En dat zie je dagen voordat het misgaat, niet pas bij de review.

Een paar aanvullingen die je in de praktijk kunt gebruiken:

<div className="checks">

- **Een stip per dag.** Zet elke ochtend een stip op elke kaart die niet af is. Een kaart met zes stippen in *Ready for Test* hoeft niemand uit te leggen. Het is ook de eenvoudigste manier om flow time te meten.
- **Een geblokkeerd-markering.** Een rode sticker of vlag op een kaart die vastzit, met de datum erbij. Tel aan het eind van de iteratie hoeveel dagen kaarten geblokkeerd waren, en waarop.
- **Een magneet of avatar per persoon.** Iedereen heeft er één of twee, en plakt die op de kaart waar hij aan werkt. Wie geen kaart heeft, zet zijn magneet in het vak **"vrij om te helpen"**. Dan is lucht geen geheim meer, maar een uitnodiging: kijk rechts op het bord waar je kunt helpen.
- **WIP-limieten op de wachtkolommen.** Zit *Ready for Test* vol, dan begint niemand aan nieuwe bouw, maar helpt iedereen eerst testen. De SAFe®-trainingen noemen zichtbaar maken en beperken van onderhanden werk niet voor niets als eerste van de acht *flow accelerators*.

</div>

Werk je met een digitaal bord, dan kan het allemaal ook: extra kolommen, een markering voor geblokkeerd, en de meeste tools laten de "leeftijd" van een kaart zien. Maar begin desnoods met een fysiek bord of een whiteboard. **Het gaat om het gesprek dat het oplevert, niet om de tool**.

## Tips en trucs uit de praktijk

<div className="checks">

- **Loop het bord van rechts naar links** in de Team Sync. Begin bij wat bijna af is: wat is er nodig om dit vandaag klaar te krijgen? Niet: wat heb jij gisteren gedaan?
- **Stop met beginnen, begin met afmaken.** Een WIP-limiet op de kolom *In Test* maakt de flessenhals zichtbaar, en dwingt anderen om te helpen in plaats van iets nieuws te starten.
- **Haal de tester naar voren.** Laat analist, ontwikkelaar en tester samen de acceptatiecriteria maken vóórdat er gebouwd wordt. Wat je vooraf bespreekt, hoef je achteraf niet af te keuren.
- **Knip stories op naar functionaliteit, niet naar vak.** Eén story bevat het werk van iedereen (analyse, front-end, back-end, test) en levert iets op wat een gebruiker kan gebruiken, bijvoorbeeld "als klant wil ik mijn bestelling annuleren". Taken per vak binnen de story zijn prima. Maar een story "back-end voor X" en een story "front-end voor X" zijn geen stories: het zijn taken met een overdracht ertussen, en niemand heeft er iets aan tot alle delen klaar zijn.
- **Maak een skills matrix.** Teamleden en hun vaardigheden, met per vak een niveau. Een simpele regel helpt: [voor elk onderdeel minstens twee mensen die het kunnen](https://scandiweb.com/blog/scrum-team-skill-matrix/). Vraag ook wie wat wil leren; dat [maakt de matrix pas echt bruikbaar](https://www.infoq.com/news/2016/12/skill-matrix-teams).
- **Pair op de flessenhals.** De specialist werkt samen met iemand die het vak wil leren. Dat lijkt in de eerste iteratie duur, maar het is goedkoper dan een team dat stilstaat als de specialist op vakantie is.
- **Gebruik AI als extra handen bij de flessenhals.** Een eerste versie van testgevallen, een samenvatting van eisen, een opzet voor acceptatiecriteria. De specialist controleert, maar hoeft niet bij nul te beginnen.
- **Meet wat er af is, niet hoe druk iedereen was.** Geaccepteerde stories, flow time en iteratiedoelen. Bezetting per persoon zegt niets over waarde.

</div>

## Tot slot

Plannen per persoon voelt efficiënt, omdat je ziet dat iedereen bezig is. Maar druk is geen opbrengst. Een team met specialisten levert het meest als het plant rond zijn schaarste, elkaar helpt in plaats van eigen kolommen vol te maken, en die schaarste stap voor stap kleiner maakt.

Dat betekent: soms bewust iemand niet vol inplannen. Dat is geen verspilling. Dat is de prijs van flow, en die betaalt zich terug in wat er aan het eind van de iteratie echt af is.

Waar zit in jouw team de flessenhals, en wie helpt er als het daar vastloopt?

<Cta titel="Beter plannen met jullie eigen teams?">

In SAFe® for Teams oefenen we Iteration Planning en PI Planning met echte capaciteit en echte afhankelijkheden. In de AI-Empowered SAFe® Advanced Scrum Master-training gaat het over flow, flessenhalzen en high-performing teams, en in AI-Empowered SAFe® POPM over het snijden en ordenen van stories zodat het werk kan stromen. In-house of privé, met jullie eigen team en bord als casus.

</Cta>

<DeelOpLinkedIn tekst="Herkenbaar?" />

*Lees ook:* [Teaming: vorm teams rond het werk](/blog/teaming-teams-rond-het-werk) · [Waar loopt het vast? Zes patronen in je Cumulative Flow Diagram](/blog/cfd-zes-patronen) · [Wie doet wat? PM, PO, RTE en SM in één RACI](/blog/raci-pm-po-rte-sm) · [Een ART zonder Scrum Masters, maar met AI](/blog/art-zonder-scrum-masters-ai)

## Bronnen

- Scaled Agile, Inc. – SAFe® for Teams, AI-Empowered SAFe® POPM, AI-Empowered SAFe® Advanced Scrum Master en AI-Empowered SAFe® Release Train Engineer (cursusmateriaal: Iteration Planning, capaciteit, T-shaped skills, flessenhalzen, overdrachten, WIP en flow accelerators, management review)
- [The Scrum Guide (2020)](https://www.scrumguides.org/scrum-guide.html)
- [Mountain Goat Software – The Scrum Team](https://www.mountaingoatsoftware.com/scrum-team)
- [Shortform – Samenvatting van *This is Lean* (Modig en Åhlström)](https://www.shortform.com/summary/this-is-lean-summary-niklas-modig-and-par-ahlstrom)
- [Wikipedia – Theory of constraints (vijf focusstappen)](https://en.wikipedia.org/wiki/Theory_of_constraints)
- [InfoQ – Four levels of the skill matrix](https://www.infoq.com/news/2016/12/skill-matrix-teams)
- [scandiweb – Scrum team skill matrix](https://scandiweb.com/blog/scrum-team-skill-matrix/)
- Niklas Modig en Pär Åhlström – *This is Lean: Resolving the Efficiency Paradox* (2012)
- Eliyahu M. Goldratt – *The Goal* (1984)
