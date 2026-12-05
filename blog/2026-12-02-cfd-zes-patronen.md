---
title: "Waar loopt het vast? Zes patronen in je Cumulative Flow Diagram"
slug: cfd-zes-patronen
date: 2026-12-02T18:00:00
description: "Je bord laat zien hoe het er vandaag voor staat. Het Cumulative Flow Diagram laat de film zien: waar het werk zich opstapelt, waar straks lucht ontstaat en of je meer start dan je afmaakt. Zes patronen om bottlenecks te herkennen in het standaardrapport van Jira of Azure DevOps."
image: /img/blog/cfd-lezen-zes-patronen.png
hide_table_of_contents: true
unlisted: true
---

![Illustratie: een Cumulative Flow Diagram waarin de geel gearceerde band "Ready for Test" steeds breder wordt. Bijschrift: hier stapelt het werk zich op, de stap erna is de bottleneck. Titel: Waar loopt het vast? Zes patronen in je Cumulative Flow Diagram.](/img/blog/cfd-lezen-zes-patronen.png)

Team Sync, woensdagochtend. Het bord hangt vol. Iedereen vertelt waar hij mee bezig is, en iedereen is druk. Toch knaagt er iets: loopt het nou lekker, of loopt het vast? Je ziet het niet. Een bord is een foto van vandaag. Of de stapel bij de tester groeit of krimpt, of er volgende week niets meer klaarstaat voor de ontwikkelaars, dat zie je pas als je de foto's achter elkaar legt.

Dat is precies wat een **Cumulative Flow Diagram** (CFD) doet. Het is de film van je bord.

<!-- truncate -->

Dit is het eerste deel van een korte reeks over bottleneckanalyse met eenvoudige metrics. Steeds met de grafieken die Jira en Azure DevOps standaard al leveren. Een AI-tool die aan je bord gekoppeld is, is mooi, maar in de praktijk is die koppeling er lang niet altijd. Deze grafieken heb je morgen op je scherm.

## Wat is een Cumulative Flow Diagram?

Een CFD telt elke dag hoeveel kaarten er in elke kolom van je bord staan, en stapelt die aantallen op elkaar: *Done* onderop, *To Do* bovenaan. **Elke kolom van je bord wordt zo een band in de grafiek.** Omdat wat *Done* is ook *Done* blijft, kan de onderste lijn alleen maar stijgen.

Je hoeft hem niet zelf te maken. In Jira vind je hem op je board onder *Reports → Cumulative Flow Diagram*, en hij volgt [de kolommen van je board](https://support.atlassian.com/jira-software-cloud/docs/view-and-understand-the-cumulative-flow-diagram/). In Azure DevOps zit hij bij je backlog en board, en kun je hem als widget [op een dashboard zetten](https://learn.microsoft.com/azure/devops/report/dashboards/cumulative-flow).

Twee leesregels:

<div className="checks">

- **Verticaal** is het werk dat nu loopt: de afstand tussen de bovenkant van *Done* en de bovenkant van *In Progress*. SAFe® noemt dat *flow load*. Volgens de RTE-training en SAFe® for Teams voorspelt een oplopende flow load dat de doorlooptijd straks gaat oplopen.
- **Horizontaal** is, bij benadering, de doorlooptijd: hoe lang een story erover doet van *In Progress* tot *Done*. Jira en Azure DevOps noemen dat *cycle time*, SAFe® noemt het *flow time*.

</div>

![Een Cumulative Flow Diagram over drie iteraties met zes banden: To Do, In Progress, Ready for Test, In Test, Ready for Acceptance en Done. Een verticale pijl tussen de bovenkant van In Progress en de bovenkant van Done heet onderhanden werk (flow load). Een horizontale pijl tussen dezelfde twee lijnen heet doorlooptijd (cycle time). Een stip op de grens tussen To Do en In Progress: hier begint de klok. De bovenste lijn is alles wat er op het bord kwam.](/img/blog/cfd-lezen/0-zo-lees-je-hem.png)

In een gezond systeem lopen alle banden ongeveer even breed met elkaar mee. Het wordt interessant als de vorm verandert.

## Wanneer begint de klok?

Tel je vanaf het moment dat de story is aangemaakt, vanaf het moment dat je hem in de sprint sleept, of pas als hij van *To Do* af gaat? Alle drie kan, maar je meet er iets anders mee.

![Tijdlijn van een story: 1 story aangemaakt (Created), daarna Product Backlog; 2 in de sprint gesleept, status blijft To Do; 3 van To Do naar In Progress, het team begint; dan In Progress, Ready for Test, In Test, Ready for Acceptance en Done. Eronder drie haken: lead time van aangemaakt tot Done; tijd in de sprint van sprint tot Done (geen statuswissel, tools meten dit niet vanzelf); en, in oranje, cycle time of doorlooptijd (SAFe: flow time) van In Progress tot Done: hier zie je de bottlenecks.](/img/blog/cfd-lezen/7-wanneer-begint-de-klok.png)

<div className="checks">

- **Vanaf het aanmaken: lead time.** Van *Created* tot *Done*, zoals Azure DevOps [lead time](https://learn.microsoft.com/en-us/azure/devops/report/dashboards/cycle-time-and-lead-time?view=azure-devops) rekent. Dat is wat de klant ervaart, maar het grootste deel is vaak wachten op prioriteit in de backlog.
- **Vanaf de sprint.** In de sprint slepen is geen statuswissel: de story blijft op *To Do* staan, dus de standaardrapporten meten dit niet. Toont je bord alleen de sprint, dan springt *To Do* bij elke Sprint Planning omhoog. Dat is dan gewoon de planning.
- **Vanaf In Progress: cycle time.** Van *To Do* naar *In Progress* tot *Done*. Zo rekent Azure DevOps [cycle time](https://learn.microsoft.com/en-us/azure/devops/report/dashboards/cycle-time-and-lead-time?view=azure-devops), en in de [Control Chart van Jira](https://confluence.atlassian.com/jirasoftwareserver/control-chart-938845628.html) kies je zelf welke kolommen meetellen. Ook SAFe® laat flow time pas starten als het werk in ontwikkeling wordt genomen.

</div>

<div className="citaat">

Zoek je bottlenecks, laat de klok dan lopen vanaf *In Progress*. Lead time vertelt hoe lang de klant wacht, cycle time vertelt waar het werk blijft hangen.

</div>

## Werkkolommen en wachtkolommen

Op je bord heb je twee soorten kolommen. In een **werkkolom** wordt aan de story gewerkt: *In Progress*, *In Test*. In een **wachtkolom** is een stap af en wacht de story op de volgende: *Ready for Test*, *Ready for Acceptance*.

In de grafiek zie je geen kolommen, maar banden. Elke kolom wordt één band, dus een wachtkolom wordt een band waarin werk ligt te wachten. In de grafieken in dit artikel zijn die banden gearceerd, zodat je ze herkent. Jira en Azure DevOps arceren niet: daar herken je ze aan de naam.

Staat er alleen *To Do*, *In Progress* en *Done* op je bord, dan heeft je CFD ook maar drie banden en zie je nooit wáár het werk wacht. Daarom schreef ik in [Iedereen vol ingepland, en toch niets af](/blog/plannen-met-specialisten#maak-wachten-en-ruimte-zichtbaar-op-het-bord) al: zet na elke overdracht een wachtkolom op je bord.

## Zes patronen om te herkennen

De grafieken zijn gemaakt met verzonnen getallen: een team over drie iteraties van tien werkdagen. Elke band heeft steeds dezelfde kleur. De band waar het om draait staat in volle kleur, de rest is gedimd.

### 1. Een band wordt breder

![Patroon 1: de geel gearceerde band Ready for Test wordt in iteratie 2 en 3 steeds breder, terwijl de bovenkant van Done vlakker gaat lopen. Bijschrift: hier stapelt het werk zich op, de stap erna (test) is de bottleneck.](/img/blog/cfd-lezen/1-band-breder.png)

**Wat je ziet:** één band wordt met de dag breder, hier de band van *Ready for Test*.

**Wat het betekent:** er komt meer werk in dan eruit gaat. De bottleneck zit in de stap *erna*: het testen. Atlassian zegt het ook: een band die breder wordt, [wijst meestal op een bottleneck](https://confluence.atlassian.com/jirasoftwareserver110/cumulative-flow-diagram-1627462288.html). Is het de band van een wachtkolom, dan ligt er werk op iemand te wachten. Is het de band van een werkkolom, dan is er te veel tegelijk begonnen.

**Wat je doet:** stop met nieuw bouwwerk en help eerst testen. Een WIP-limiet op *Ready for Test* maakt dat vanzelf zichtbaar. Is de bottleneck structureel, dan hoort hij in de planning, zoals in [plannen rond de bottleneck](/blog/plannen-met-specialisten#plan-rond-de-flessenhals).

### 2. Een band wordt dunner, of verdwijnt

![Patroon 2: de blauwe band In Progress wordt steeds breder (hier zit de bottleneck), terwijl de gearceerde band Ready for Test eronder bijna verdwijnt. Bijschrift: lege wachtkolom, lucht; de tester heeft straks niets te doen.](/img/blog/cfd-lezen/2-band-dunner.png)

**Wat je ziet:** een band wordt smaller en is bijna weg, terwijl de band erboven breder wordt.

**Wat het betekent:** de stap erna droogt op. Hier is *Ready for Test* bijna leeg, omdat het bouwen niet meer bijhoudt. De tester heeft straks niets te doen. Die **lucht** ontstaat altijd net ná de bottleneck. Een dunne band is op zich niet erg; het wordt pas een signaal als hij naar nul gaat terwijl de band ervoor groeit.

**Wat je doet:** zet de vrijgekomen tijd in bij de bottleneck, niet in nieuw werk. Een tester die meekijkt bij het bouwen of testgevallen vooraf schrijft, maakt het systeem sneller. Een tester die "alvast" iets anders oppakt, maakt alleen de stapel groter.

### 3. Meer starten dan afmaken

![Patroon 3: de bovenkant van In Progress loopt steil omhoog, de bovenkant van Done loopt vlakker. Alle banden ertussen worden breder. Bijschrift: onderhanden werk groeit, dus de doorlooptijd ook.](/img/blog/cfd-lezen/3-meer-starten.png)

**Wat je ziet:** alles tussen *To Do* en *Done* wordt breder. Er gaat meer werk *In Progress* dan er *Done* komt.

**Wat het betekent:** iedereen is druk, maar het werk dat loopt groeit, en daarmee de doorlooptijd. Dat is rekenkunde: volgens de [wet van Little](https://en.wikipedia.org/wiki/Little%27s_law) is de gemiddelde doorlooptijd het onderhanden werk gedeeld door wat er per dag *Done* komt. Twintig stories in de lucht en twee per dag *Done*: tien dagen. Veertig stories in hetzelfde tempo: twintig dagen.

**Wat je doet:** stop met beginnen, begin met afmaken. Spreek een WIP-limiet af en loop in de Team Sync het bord van rechts naar links. Niet voor niets staat het zichtbaar maken en beperken van onderhanden werk in de SAFe®-trainingen bovenaan de acht *flow accelerators*.

### 4. Done loopt in trapjes

![Patroon 4: de bovenkant van Done loopt vlak en springt aan het eind van elke iteratie omhoog. Daarboven groeit de paars gearceerde band Ready for Acceptance elke iteratie aan en valt dan terug. Bijschrift: wacht op de PO, pas bij de review accepteren.](/img/blog/cfd-lezen/4-trapjes.png)

**Wat je ziet:** *Done* loopt dagenlang vlak en maakt dan een sprong. De band van *Ready for Acceptance* groeit aan als een zaagtand.

**Wat het betekent:** de PO accepteert pas bij de review. Het team krijgt de hele iteratie geen feedback, en alles wat niet goed is komt tegelijk terug, als er geen tijd meer is. Uitzondering: release je eens per iteratie en telt die release mee voor *Done*, dan zijn trapjes logisch.

**Wat je doet:** spreek af dat de PO doorlopend accepteert, liefst elke dag. Wat vroeg wordt afgekeurd, is snel hersteld.

### 5. Alle lijnen lopen plat

![Patroon 5: in iteratie 2 lopen alle lijnen zes dagen lang horizontaal (gemarkeerd: zes dagen niets veranderd). Daarna springen ze in één keer omhoog. Bijschrift: daarna een sprong, inhalen.](/img/blog/cfd-lezen/5-alles-plat.png)

**Wat je ziet:** een paar dagen beweegt er niets, en daarna volgt een sprong.

**Wat het betekent:** het team was er niet (vakantie, kerstweek), alles zat vast (testomgeving plat, wachten op een ander team), of het bord is niet bijgehouden en iemand heeft alles in één keer bijgewerkt. Dat laatste komt vaker voor dan je denkt.

**Wat je doet:** vraag welke van de drie het is. Bij een blokkade: markeer geblokkeerde kaarten en zet een terugkerende oorzaak op het ROAM-bord van de ART. Bij een bord dat achterloopt: werk het samen bij in de Team Sync. De grafiek is nooit eerlijker dan je bord.

### 6. To Do schiet omhoog

![Patroon 6: de lichtgrijze band To Do springt in iteratie 2 en 3 omhoog, terwijl alle banden eronder en Done gewoon doorlopen. Bijschrift: werk erbij gezet, zonder dat er iets af is.](/img/blog/cfd-lezen/6-te-doen-omhoog.png)

**Wat je ziet:** alleen de bovenste band springt omhoog.

**Wat het betekent:** er is werk bijgekomen. Na een refinement is dat normaal. Maar springt de scope halverwege de iteratie of PI omhoog zonder dat er iets uit gaat, dan kloppen de plannen niet meer. Het team gaat niet sneller omdat er meer op het bord staat.

**Wat je doet:** vraag de PO of het nieuw werk is of opgeknipt werk. Bij nieuw werk: wat gaat eruit? Raakt het de PI-doelen, dan bespreek je het met de PM en de Business Owners.

### De zes op een rij

![Spiekbriefje met zes kleine CFD's: 1 een band wordt breder (de stap erna is de bottleneck), 2 een band wordt dunner (lucht, net na de bottleneck), 3 meer starten dan afmaken (doorlooptijd gaat oplopen), 4 Done loopt in trapjes (accepteren in één batch), 5 alles loopt plat (blokkade, of bord niet bijgewerkt), 6 To Do schiet omhoog (werk erbij, niets eruit).](/img/blog/cfd-lezen/zes-patronen.png)

## Vier leesregels

<div className="checks">

- **Kijk naar de vorm, niet naar één dag.** Een band die twee weken lang breder wordt, zegt iets. Eén drukke dag niet.
- **De grafiek is zo eerlijk als je bord.** Kaarten die pas aan het eind van de week worden verschoven, geven een plaatje dat niet klopt.
- **Een signaal is geen oordeel.** De Advanced Scrum Master-training noemt flow metrics een diagnosemiddel voor het team, geen rapportcijfer. Wie op een metric gaat sturen, krijgt gedrag dat de metric mooi maakt in plaats van het werk beter.
- **Teamniveau, nooit per persoon.** Een brede band bij *In Test* zegt iets over het systeem, niet over de tester.

</div>

Op ART-niveau werkt het hetzelfde, met features op de ART-kanban: *Funnel*, *Analyzing*, *Ready*, *Implementing*, *Done*. Wordt de band van *Implementing* elke PI breder, dan start de ART meer features dan hij afmaakt, en dat merk je een PI later in de voorspelbaarheid.

## Tot slot

Een bord vertelt je wie er druk is. Een Cumulative Flow Diagram vertelt je of het werk stroomt en waar de bottleneck zit. Het rapport zit al in Jira en Azure DevOps; je hoeft alleen te leren kijken. Een AI-tool kan hem straks voor je samenvatten, maar het gesprek over wat je eraan doet, blijft van het team. De volgende keer: hoe oud is het werk dat nu loopt?

Welke van de zes patronen zie jij terug in je eigen bord?

<Cta titel="Flow meten met jullie eigen bord?">

In de AI-Empowered SAFe® Advanced Scrum Master-training lezen we een CFD, zoeken we samen de bottleneck en kies je de *flow accelerator* die erbij past. In de AI-Empowered SAFe® Release Train Engineer-training doen we hetzelfde op ART-niveau, met de zes flow metrics van SAFe®. En in SAFe® for Teams leer je het bord inrichten waar de grafiek op draait. In-house of privé, met jullie eigen bord en cijfers als casus.

</Cta>

<DeelOpLinkedIn tekst="Nuttig?" />

*Lees ook:* [Iedereen vol ingepland, en toch niets af: plannen in een team met specialisten](/blog/plannen-met-specialisten) · [Een ART zonder Scrum Masters, maar met AI](/blog/art-zonder-scrum-masters-ai)

## Bronnen

- Scaled Agile, Inc. – AI-Empowered SAFe® Release Train Engineer, SAFe® for Teams en AI-Empowered SAFe® Advanced Scrum Master (cursusmateriaal: de zes flow metrics, flow load en de CFD, flow time, flow accelerators, metrics als diagnosemiddel)
- [Scaled Agile Framework – Accelerating Flow with SAFe (de zes flow metrics)](https://framework.scaledagile.com/accelerating-flow-with-safe)
- [Atlassian – View and understand the cumulative flow diagram (Jira Cloud)](https://support.atlassian.com/jira-software-cloud/docs/view-and-understand-the-cumulative-flow-diagram/)
- [Atlassian – Cumulative Flow Diagram (Jira Software Data Center)](https://confluence.atlassian.com/jirasoftwareserver110/cumulative-flow-diagram-1627462288.html)
- [Atlassian – Control Chart](https://confluence.atlassian.com/jirasoftwareserver/control-chart-938845628.html)
- [Microsoft Learn – View and configure a cumulative flow diagram (Azure DevOps)](https://learn.microsoft.com/azure/devops/report/dashboards/cumulative-flow)
- [Microsoft Learn – Lead time and cycle time (Azure DevOps)](https://learn.microsoft.com/en-us/azure/devops/report/dashboards/cycle-time-and-lead-time?view=azure-devops)
- [Wikipedia – Little's law](https://en.wikipedia.org/wiki/Little%27s_law)
- Mik Kersten – *Project to Product* (2018), de basis van de flow metrics in SAFe®
