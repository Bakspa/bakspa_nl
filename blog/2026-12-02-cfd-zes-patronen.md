---
title: "Waar loopt het vast? Zes patronen in je Cumulative Flow Diagram"
slug: cfd-zes-patronen
date: 2026-12-02T18:00:00
description: "Je bord laat zien hoe het er vandaag voor staat. Het Cumulative Flow Diagram laat de film zien: waar het werk zich opstapelt, waar straks lucht ontstaat en of je meer start dan je afmaakt. Zes patronen om te herkennen, en hoe je de grafiek zelf maakt in Jira, Azure DevOps of Excel."
image: /img/blog/cfd-lezen-zes-patronen.png
hide_table_of_contents: true
unlisted: true
---

![Illustratie: een Cumulative Flow Diagram waarin de geel gearceerde band "Ready for Test" steeds breder wordt. Bijschrift: hier stapelt het werk zich op, de stap erna is de flessenhals. Titel: Waar loopt het vast? Zes patronen in je Cumulative Flow Diagram.](/img/blog/cfd-lezen-zes-patronen.png)

Team Sync, woensdagochtend. Het bord hangt vol. Iedereen vertelt waar hij mee bezig is, en iedereen is druk. Toch knaagt er iets: loopt het nou lekker, of loopt het vast? Je ziet het niet. Een bord is een foto van vandaag. Of de stapel bij de tester groeit of krimpt, of er volgende week niets meer klaarstaat voor de ontwikkelaars, dat zie je pas als je de foto's achter elkaar legt.

Dat is precies wat een **Cumulative Flow Diagram** (CFD) doet. Het is de film van je bord.

<!-- truncate -->

Dit is het eerste deel van een korte reeks over flow zichtbaar maken. Steeds met eenvoudige metrics die je zelf kunt uitrekenen in Excel, of die je met de standaardrapporten van Jira en Azure DevOps op het scherm krijgt. Een AI-tool die gekoppeld is aan je bord is mooi, maar in de praktijk is die koppeling er lang niet altijd. Deze grafieken kan je morgen maken.

## Wat is een Cumulative Flow Diagram?

Het idee is simpel. Je telt elke dag hoeveel kaarten er in elke kolom van je bord staan. Die aantallen stapel je op elkaar, met *Done* onderop en *To Do* bovenaan. Elke kolom wordt zo een gekleurde band. Omdat wat "Done" is klaar blijft, kan de onderste lijn alleen maar stijgen.

Twee leesregels, en dan kun je hem lezen:

<div className="checks">

- **De verticale afstand** tussen de bovenkant van *Done* en de bovenkant van *In Progress* is het werk dat nu loopt. SAFe® noemt dat *flow load*. In de RTE-training en in SAFe® for Teams staat het precies zo: de flow load is de verticale afstand tussen de instroom en de uitstroom, en een oplopende flow load voorspelt dat de doorlooptijd straks gaat oplopen.
- **De horizontale afstand** tussen de bovenkant van *In Progress* (het moment van starten) en de bovenkant van *Done* is, bij benadering, de doorlooptijd: hoe lang een story erover doet. Jira en Azure DevOps noemen dat *cycle time*, SAFe® noemt het *flow time*.

</div>

![Een Cumulative Flow Diagram over drie iteraties met zes kolommen: To Do, In Progress, Ready for Test, In Test, Ready for Acceptance en Done. Een verticale pijl tussen de bovenkant van In Progress en de lijn Done heet onderhanden werk (flow load). Een horizontale pijl tussen dezelfde twee lijnen heet doorlooptijd (cycle time). Een stip op de grens tussen To Do en In Progress: hier begint de klok. De bovenste lijn is alles wat er op het bord kwam.](/img/blog/cfd-lezen/0-zo-lees-je-hem.png)

In een gezond systeem lopen alle banden ongeveer even breed met elkaar mee. Wat erin gaat, komt er in hetzelfde tempo weer uit. Dan hoef je er weinig over te zeggen. Het wordt interessant als de vorm verandert.

## Wanneer begint de klok?

Een vraag die ik in elke training krijg: vanaf wanneer tel je? Vanaf het moment dat de story is aangemaakt? Vanaf het moment dat je hem in de sprint sleept? Of pas als hij van *To Do* af gaat? Alle drie kan, maar je meet er iets anders mee.

![Tijdlijn van een story: 1 story aangemaakt (Created), daarna Product Backlog; 2 in de sprint gesleept, status blijft To Do; 3 van To Do naar In Progress, het team begint; dan In Progress, Ready for Test, In Test, Ready for Acceptance en Done. Eronder drie haken: lead time van aangemaakt tot Done; tijd in de sprint van sprint tot Done (geen statuswissel, tools meten dit niet vanzelf); en, in oranje, cycle time of doorlooptijd (SAFe: flow time) van In Progress tot Done: hier zie je de flessenhalzen.](/img/blog/cfd-lezen/7-wanneer-begint-de-klok.png)

<div className="checks">

- **Vanaf het aanmaken: lead time.** Van *Created* tot *Done*. Dat is wat de klant en de PO ervaren, inclusief alle tijd dat de story in de backlog lag. Azure DevOps rekent [lead time precies zo](https://learn.microsoft.com/en-us/azure/devops/report/dashboards/cycle-time-and-lead-time?view=azure-devops). Nuttig, maar het grootste deel is vaak wachten op prioriteit, en dat zegt weinig over je flessenhalzen.
- **Vanaf de sprint: tijd in de sprint.** Een story in de sprint slepen is geen statuswissel; hij blijft gewoon op *To Do* staan. Daardoor meten de standaardrapporten dit niet vanzelf. En als je bord alleen de sprint toont, springt *To Do* aan het begin van elke sprint omhoog. Dat is dan geen patroon 6, maar gewoon Sprint Planning.
- **Vanaf In Progress: cycle time.** Van het moment dat de story van *To Do* naar *In Progress* gaat tot *Done*. Azure DevOps rekent [cycle time](https://learn.microsoft.com/en-us/azure/devops/report/dashboards/cycle-time-and-lead-time?view=azure-devops) zo, en in de [Control Chart van Jira](https://confluence.atlassian.com/jirasoftwareserver/control-chart-938845628.html) kies je zelf welke kolommen meetellen. De RTE-training zegt het over flow time net zo: de klok start als het werk in ontwikkeling wordt genomen, niet als het idee ontstaat.

</div>

<div className="citaat">

Wil je flessenhalzen vinden, laat de klok dan lopen vanaf *In Progress*. Lead time vertelt hoe lang de klant wacht, cycle time vertelt waar het werk blijft hangen.

</div>

Spreek in elk geval af welke je gebruikt, en houd die vast. Twee teams die elk een ander startmoment kiezen, kun je niet vergelijken.

## Eén voorwaarde: wachtkolommen

**Je bord heeft wachtkolommen nodig.** Staat er alleen *To Do*, *In Progress* en *Done* op je bord, dan heeft je CFD ook maar drie banden, en zie je nooit wáár het werk wacht. In [Iedereen vol ingepland, en toch niets af](/blog/plannen-met-specialisten#maak-wachten-en-ruimte-zichtbaar-op-het-bord) schreef ik al over wachtkolommen na elke overdracht, zoals *Ready for Test* en *Ready for Acceptance*. In de grafieken hieronder zie je ze gearceerd terug.

## Zes patronen om te herkennen

Alle grafieken hieronder zijn gemaakt met verzonnen getallen: een team over drie iteraties van tien werkdagen. Elke kolom heeft in alle grafieken dezelfde kleur; wachtkolommen zijn gearceerd. De band waar het om draait staat in volle kleur, de rest is gedimd.

### 1. Een band wordt breder

![Patroon 1: de geel gearceerde band Ready for Test wordt in iteratie 2 en 3 steeds breder, terwijl de lijn Done vlakker gaat lopen. Bijschrift: hier stapelt het werk zich op, de stap erna (test) is de flessenhals.](/img/blog/cfd-lezen/1-band-breder.png)

**Wat je ziet:** één band wordt met de dag breder. In dit voorbeeld de wachtkolom *Ready for Test*.

**Wat het betekent:** er komt meer werk in deze kolom dan eruit gaat. Het werk stapelt zich hier op, en de flessenhals zit in de stap *erna*: het testen. Atlassian zegt het in de uitleg van het Jira-rapport ook zo: een band die verticaal breder wordt, [wijst meestal op een flessenhals](https://confluence.atlassian.com/jirasoftwareserver110/cumulative-flow-diagram-1627462288.html). De Advanced Scrum Master-training noemt het nog beeldender: zo zie je een file ontstaan.

Let op het verschil tussen een wachtkolom en een werkkolom. Wordt een *wachtkolom* breder, dan ligt er werk op iemand te wachten. Wordt een *werkkolom* breder, dan is er te veel tegelijk begonnen, of lukt het afronden niet.

**Wat je doet:** stop met nieuw bouwwerk en help eerst testen. Een WIP-limiet op *Ready for Test* maakt dat vanzelf zichtbaar. En kijk of de flessenhals structureel is: dan hoort hij in de planning, zoals in het [stuk over plannen rond de flessenhals](/blog/plannen-met-specialisten#plan-rond-de-flessenhals).

### 2. Een band wordt dunner, of verdwijnt

![Patroon 2: de blauwe band In Progress wordt steeds breder (In Progress is de flessenhals), terwijl de gearceerde band Ready for Test eronder bijna verdwijnt. Bijschrift: lege wachtkolom, lucht; de tester heeft straks niets te doen.](/img/blog/cfd-lezen/2-band-dunner.png)

**Wat je ziet:** een band wordt smaller en is op een gegeven moment bijna weg. Vaak zie je er tegelijk een andere band boven breder worden.

**Wat het betekent:** de kolom erna droogt op. In dit voorbeeld is *Ready for Test* bijna leeg, omdat het bouwen niet meer bijhoudt. De tester heeft straks niets te doen. Dit is de **lucht** waar ik eerder over schreef, en lucht ontstaat altijd net ná de flessenhals. De twee patronen horen dus bij elkaar: waar de ene band dikker wordt, wordt de band erna dunner.

Een dunne werkkolom is op zich niet erg. Werk dat snel door een stap gaat, geeft een dunne band. Het wordt pas een signaal als een band naar nul gaat terwijl de kolom ervoor groeit.

**Wat je doet:** zet de vrijgekomen tijd in bij de flessenhals, niet in nieuw werk. Een tester die meekijkt bij het bouwen, testgevallen vooraf schrijft of testautomatisering bouwt, maakt het systeem sneller. Een tester die "alvast" iets anders oppakt, maakt alleen de stapel groter.

### 3. Meer starten dan afmaken

![Patroon 3: de bovenkant van In Progress (instroom) loopt steil omhoog, de lijn Done loopt vlakker. Alle banden ertussen worden breder. Bijschrift: onderhanden werk groeit, dus de doorlooptijd ook.](/img/blog/cfd-lezen/3-meer-starten.png)

**Wat je ziet:** niet één band, maar alles tussen *To Do* en *Done* wordt breder. De lijn waar het werk begint, loopt steiler dan de lijn waar het eindigt.

**Wat het betekent:** het team start meer dan het afmaakt. Iedereen is druk, maar het werk dat loopt groeit, en daarmee groeit de doorlooptijd. Dat is geen gevoel, dat is rekenkunde. De [wet van Little](https://en.wikipedia.org/wiki/Little%27s_law) zegt het zo: de gemiddelde doorlooptijd is het onderhanden werk gedeeld door wat er per dag afkomt. Twintig stories in de lucht en twee per dag klaar? Dan doet een story er gemiddeld tien dagen over. Veertig stories in de lucht, in hetzelfde tempo? Twintig dagen.

**Wat je doet:** stop met beginnen, begin met afmaken. Spreek een WIP-limiet af voor het hele bord en loop in de Team Sync het bord van rechts naar links. De SAFe®-trainingen zetten het zichtbaar maken en beperken van onderhanden werk niet voor niets bovenaan de lijst van acht *flow accelerators*.

### 4. Done loopt in trapjes

![Patroon 4: de lijn Done loopt vlak en springt aan het eind van elke iteratie omhoog. Daarboven groeit de paars gearceerde band Ready for Acceptance elke iteratie aan en valt dan terug. Bijschrift: getest, wacht op de PO; accepteren pas bij de review.](/img/blog/cfd-lezen/4-trapjes.png)

**Wat je ziet:** de lijn *Done* loopt dagenlang vlak en maakt dan een sprong. De band erboven groeit aan als een zaagtand en valt dan ineens terug.

**Wat het betekent:** het werk wordt in één keer afgerond. Vaak is dat de PO die pas bij de review accepteert. Dan heeft het team de hele iteratie geen feedback, en komt alles wat niet goed is tegelijk terug, op het moment dat er geen tijd meer is.

Er is één uitzondering. Release je eens per iteratie naar productie, en heb je die release in je *Done*-kolom zitten, dan zijn trapjes logisch. Dan zegt de grafiek iets over je releaseritme, niet over de PO.

**Wat je doet:** spreek af dat de PO doorlopend accepteert, liefst elke dag, minstens een paar keer per iteratie. Wat vroeg wordt afgekeurd, is snel hersteld.

### 5. Alle lijnen lopen plat

![Patroon 5: in iteratie 2 lopen alle lijnen zes dagen lang horizontaal (gemarkeerd: zes dagen niets veranderd). Daarna springen ze in één keer omhoog. Bijschrift: daarna een sprong, inhalen.](/img/blog/cfd-lezen/5-alles-plat.png)

**Wat je ziet:** een paar dagen lang verandert er niets. Geen enkele lijn beweegt. En daarna, vaak, ineens een sprong.

**Wat het betekent:** één van drie dingen. Het team was er niet (vakantie, de kerstweek, een trainingsweek). Of alles zat vast, bijvoorbeeld omdat een testomgeving plat lag of iedereen op een ander team wachtte. Of, en dat komt vaker voor dan je denkt: het bord is niet bijgehouden. De sprong erna is dan het moment dat iemand alles in één keer heeft bijgewerkt.

**Wat je doet:** vraag welke van de drie het is. Bij een blokkade: geef geblokkeerde kaarten een markering, tel hoeveel dagen ze vastzaten, en zet een terugkerende oorzaak op het ROAM-bord van de ART. Bij een bord dat achterloopt: werk het bij in de Team Sync, samen. De grafiek is nooit eerlijker dan je bord.

### 6. To Do schiet omhoog

![Patroon 6: de lichtgrijze band To Do springt in iteratie 2 en 3 omhoog, terwijl alle banden eronder en de lijn Done gewoon doorlopen. Bijschrift: werk erbij gezet, zonder dat er iets af is.](/img/blog/cfd-lezen/6-te-doen-omhoog.png)

**Wat je ziet:** alleen de bovenste band springt omhoog. De rest loopt rustig door.

**Wat het betekent:** er is werk bij gekomen. Dat hoeft geen probleem te zijn. Kijk je naar de hele backlog, dan groeit *To Do* nu eenmaal na een goede refinement. Maar kijk je naar de scope van de iteratie of de PI, en springt die halverwege omhoog zonder dat er iets uit gaat, dan zie je hier dat de plannen niet meer kloppen. Het team gaat het niet sneller doen omdat er meer op het bord staat.

**Wat je doet:** vraag de PO of het echt nieuw werk is, of bestaand werk dat is opgeknipt. Bij nieuw werk: wat gaat eruit? In PI-termen: dit is een scopewijziging, en die bespreek je met de PM en, als het de PI-doelen raakt, met de Business Owners.

### De zes op een rij

![Spiekbriefje met zes kleine CFD's: 1 een band wordt breder (de stap erna is de flessenhals), 2 een band wordt dunner (lucht, net na de flessenhals), 3 meer starten dan afmaken (doorlooptijd gaat oplopen), 4 klaar loopt in trapjes (accepteren in één batch), 5 alles loopt plat (blokkade, of bord niet bijgewerkt), 6 te doen schiet omhoog (werk erbij, niets eruit).](/img/blog/cfd-lezen/zes-patronen.png)

## Zo maak je hem zelf

Je hebt er geen dure tool voor nodig.

<div className="checks">

- **Jira:** open je board, kies *Reports* en dan *Cumulative Flow Diagram*. De grafiek volgt [de kolommen van je board](https://support.atlassian.com/jira-software-cloud/docs/view-and-understand-the-cumulative-flow-diagram/), dus wachtkolommen die je als kolom op het board zet, komen er vanzelf in. Met *Refine report* kun je kolommen weglaten, bijvoorbeeld een enorme backlog die de rest platdrukt.
- **Azure DevOps:** er zit een CFD bij je backlog en board, en je kunt de widget *Cumulative Flow Diagram* [op een teamdashboard zetten](https://learn.microsoft.com/azure/devops/report/dashboards/cumulative-flow). Microsoft heeft er ook een [handleiding bij met hoe je hem leest](https://learn.microsoft.com/en-us/azure/devops/report/dashboards/cumulative-flow-cycle-lead-time-guidance?view=azure-devops).
- **Excel, met de hand:** zet elke dag in de Team Sync één regel in een tabel: de datum en het aantal kaarten per kolom. Dat kost een minuut. Maak er een grafiek van het type *gestapeld vlak* van, met *Done* als eerste reeks, zodat die onderop ligt. Na twee iteraties heb je een CFD die je zelf begrijpt.
- **Excel, uit een export:** heb je per story alleen een startdatum (het moment van *To Do* naar *In Progress*) en een einddatum (*Done*)? Tel dan per dag hoeveel stories er gestart en hoeveel er klaar zijn, met `AANTALLEN.ALS`. Dat geeft een CFD met drie banden: To Do, In Progress en Done. Grof, maar patroon 3 zie je er al prima in.

</div>

Bij de handmatige versie één belangrijk detail: *Done* moet blijven optellen. Haal je na elke iteratie de kaarten van het bord, tel dan in je tabel door. Anders zakt je onderste band elke twee weken in en lees je spoken.

<div className="compare">

| Datum | To Do | In Progress | Ready for Test | In Test | Ready for Acceptance | Done (totaal) |
|---|---|---|---|---|---|---|
| ma 7 dec | 18 | 6 | 2 | 3 | 1 | 0 |
| di 8 dec | 18 | 6 | 3 | 3 | 1 | 1 |
| wo 9 dec | 17 | 7 | 4 | 3 | 0 | 3 |
| do 10 dec | 18 | 6 | 5 | 3 | 1 | 4 |

</div>

Zie je *Ready for Test* al oplopen? Dat is patroon 1, op dag vier.

## Vijf leesregels

<div className="checks">

- **Kijk naar de vorm, niet naar één dag.** Eén drukke dag zegt niets. Een band die twee weken lang breder wordt, wel.
- **De grafiek is zo eerlijk als je bord.** Kaarten die in de verkeerde kolom staan of pas aan het eind van de week worden verschoven, geven een plaatje dat niet klopt.
- **Zonder wachtkolommen zie je niet waar het wacht.** Begin daar als je CFD één grote grijze band "In Progress" is.
- **Een signaal is geen oordeel.** De Advanced Scrum Master-training noemt flow metrics een diagnosemiddel voor het team, geen rapportcijfer. En waarschuwt erbij: wie op een metric gaat sturen, krijgt gedrag dat de metric mooi maakt in plaats van het werk beter. Gebruik de grafiek om het gesprek te beginnen.
- **Teamniveau, nooit per persoon.** Een brede band bij *In Test* zegt iets over het systeem, niet over de tester.

</div>

Op ART-niveau werkt het precies hetzelfde, maar dan met features op de ART-kanban: *Funnel*, *Analyzing*, *Ready*, *Implementing*, *Done*. De RTE-training gebruikt juist dat voorbeeld om flow load uit te leggen. Wordt de band *Implementing* elke PI breder, dan start de ART meer features dan hij afmaakt, en dat merk je een PI later in de voorspelbaarheid.

En ja, een AI-tool kan deze grafiek straks voor je tekenen en er een samenvatting bij schrijven. Maar het gesprek over wat je eraan doet, blijft van het team.

## Tot slot

Een bord vertelt je wie er druk is. Een Cumulative Flow Diagram vertelt je of het werk stroomt. Je hebt geen dashboardproject nodig om hem te maken: één regel per dag in Excel, of het rapport dat al in Jira of Azure DevOps zit, is genoeg om de zes patronen te leren herkennen. De volgende keer kijk ik naar een tweede, net zo eenvoudige metric: hoe oud is het werk dat nu loopt?

Welke van de zes patronen zie jij terug in je eigen bord?

<Cta titel="Flow meten met jullie eigen bord?">

In de AI-Empowered SAFe® Advanced Scrum Master-training lezen we een CFD en zoeken we samen de flessenhals, en kies je de *flow accelerator* die erbij past. In de AI-Empowered SAFe® Release Train Engineer-training doen we hetzelfde op ART-niveau, met de zes flow metrics van SAFe®. En in SAFe® for Teams leer je het bord inrichten waar de grafiek op draait. In-house of privé, met jullie eigen bord en cijfers als casus.

</Cta>

<DeelOpLinkedIn tekst="Nuttig?" />

*Lees ook:* [Iedereen vol ingepland, en toch niets af: plannen in een team met specialisten](/blog/plannen-met-specialisten) · [Een ART zonder Scrum Masters, maar met AI](/blog/art-zonder-scrum-masters-ai)

## Bronnen

- Scaled Agile, Inc. – AI-Empowered SAFe® Release Train Engineer, SAFe® for Teams en AI-Empowered SAFe® Advanced Scrum Master (cursusmateriaal: de zes flow metrics, flow load en de CFD, CFD-oefening, flow accelerators, metrics als diagnosemiddel)
- [Scaled Agile Framework – Accelerating Flow with SAFe (de zes flow metrics)](https://framework.scaledagile.com/accelerating-flow-with-safe)
- [Atlassian – View and understand the cumulative flow diagram (Jira Cloud)](https://support.atlassian.com/jira-software-cloud/docs/view-and-understand-the-cumulative-flow-diagram/)
- [Atlassian – Cumulative Flow Diagram (Jira Software Data Center)](https://confluence.atlassian.com/jirasoftwareserver110/cumulative-flow-diagram-1627462288.html)
- [Microsoft Learn – View and configure a cumulative flow diagram (Azure DevOps)](https://learn.microsoft.com/azure/devops/report/dashboards/cumulative-flow)
- [Microsoft Learn – Cumulative flow, lead time, and cycle time guidance](https://learn.microsoft.com/en-us/azure/devops/report/dashboards/cumulative-flow-cycle-lead-time-guidance?view=azure-devops)
- [Wikipedia – Little's law](https://en.wikipedia.org/wiki/Little%27s_law)
- Mik Kersten – *Project to Product* (2018), de basis van de flow metrics in SAFe®
