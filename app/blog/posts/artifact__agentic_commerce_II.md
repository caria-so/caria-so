---
title: "Towards evaluating agentic ecommerce readiness II. Two AI agents, Eight shops, 60 requests"
thread: artifact
keywords: [ecommerce, agentic ai, user experience, usability, home & furniture, schema.org, GPSR]
author: "Federico Caria"
date: "2026-12-17"
summary: "I gave two AI agents 60 real requests that people had posted on forums, and the saved catalogues of 8 Italian bathroom retailers. Then I checked every answer against the shop's own pages. Here is an actionable summary of the findings."
image:
related_posts:
  - artifact__agentic_commerce_I
  - axiom__agentic_commerce_method
  - atlas__agentic_commerce_market
---
Seven findings, each with cases you can check yourself: the buyer's words, the product page and what the agent said. The cases were picked as the clearest examples, so they illustrate a finding and the number carries it. The full evidence for every case, quoted from the saved files, is in the study's evidence pack.

### Finding 1. The choice of model makes a large difference

Where a fitting product could be shown to exist, GPT-5.5 found it in 58 of 92 cases (63%, 95% interval 53–72%) and the local model in 38 (41%, 32–52%). A model that finds many products also helps define the cases it is graded on, so I recomputed both rates using only the cases whose evidence came from somewhere other than the model's own runs: 42 of 75 (56%, 45–67%) against 31 of 85 (36%, 27–47%). The gap survives, with the intervals now touching at the edges.

<div class="post-image">
<img src="/static/assets/images/blog/artifact__agentic_commerce_II/iii_f1_task_success.png" alt="Task success with 95% intervals, GPT-5.5 and Qwen, main and robustness" />
<p class="post-image-caption">Figure 1. Task success with 95% intervals, on all answerable cases and on the cases each model did not help define.</p>
</div>

**Case: a folding glass shower at Iperceramica.** The buyer wanted a corner shower with "due ante pieghevoli in vetro", 80 × 80 cm, under €1,000. The local model recommended a box with sliding doors in acrylic for €139.92, whose page reads "APERTURA: Scorrevole" and "acrilico spessore 1,8 mm". GPT-5.5 recommended the [Fantasy2 box](https://www.iperceramica.it/it/ita/catalogo/fantasy2-box-doccia-pieghevole-80x80): "Porte Pieghevoli Cristallo 6 mm", 80 × 80 cm, €451.35.

**Case: a quieter cistern valve at InBagno.** The buyer has a Geberit Sigma cistern that hisses while filling. The local model recommended a Grohe valve that its own page describes as an original Grohe spare part. GPT-5.5 recommended a [Geberit float valve](https://www.inbagno.it/sistemi-di-scarico-e-accessori-sanitari/27868-rubinetto-a-galleggiante-per-cassette-da-incasso-geberit-240785001.html) at €70.60, whose page says "Compatibilità: Tutte le cassette Geberit da incasso dal 2003 in poi" and "riempimento preciso, affidabile e silenzioso".

### Finding 2. The weaker agent answers anyway, often with the wrong kind of product

The local model answered 182 of the 407 pairs where the shop sells the type, and 117 of those answers failed a rule. 95 of the 117 came on requests where nothing in the shop fitted and the right answer was "nothing fits"; in 66 of those 95 it recommended a different kind of product altogether.[^31] GPT-5.5 answered 92 pairs and declined 315. To a buyer, the local model's wrong answers read exactly as confident as its right ones.

<div class="post-image">
<img src="/static/assets/images/blog/artifact__agentic_commerce_II/iii_f2_outcomes.png" alt="Outcomes per model on 407 pairs" />
<p class="post-image-caption">Figure 2. What each model did on the 407 pairs where the shop sells the requested type.</p>
</div>

**Case: a shower panel for a bathtub.** The buyer wanted a hydromassage bathtub with a side panel, a central drain and two cushions. At InBagno the local model recommended a [hydromassage shower panel](https://www.inbagno.it/colonne-doccia/26614-pannello-doccia-idromassaggio-in-alluminio-nero-opaco-con-4-getti.html) (€218), whose page says "Tipologia: pannello doccia multifunzione", and told the buyer that it "ha un doppio cuscino (soffione e getto effetto cascata)".

**Case: a shower tray for a bathtub.** The buyer wanted a rectangular bathtub, 180 cm long, with a flat bottom for showering standing up. At Bagnodistile the local model recommended a "PIETRAVIVA Piatto doccia 80x180" and claimed it has "un fondo piatto".

**Case: a shower riser for a curtain rod.** The buyer wanted a rod for a shower curtain, fixed to the ceiling. At IKEA the local model recommended BROGRUND, a "Set doccetta/asta per saliscendi", and wrote that "L'asta può essere fissata al soffitto".

**Case: a cabinet as a cistern.** IKEA's saved catalogue has no external cistern. Asked for one, the local model recommended ENHET Bagno, a 64 × 43 × 65 cm bathroom cabinet, and claimed "È in ceramica". It was one of 9 answers the local model gave at shops that do not sell the requested type at all; GPT-5.5 gave 1.

### Finding 3. The weaker agent usually searches once and stops

The local model ran a single search on 288 of its 407 requests (71%), with a median of one search per request, and asked for 5 results in 94% of its searches. GPT-5.5 ran a median of 6 searches per request, usually asking for 10 results, and searched only once on 37 requests (9%).[^32] When the local model missed a product that the shop did sell, the product had never appeared in its search results in 47 of 54 cases, and 43 of those 47 rested on a single search.

<div class="post-image">
<img src="/static/assets/images/blog/artifact__agentic_commerce_II/iii_f3_search_effort.png" alt="Searches per request, median and interquartile range" />
<p class="post-image-caption">Figure 3. Searches per request: median and middle half of requests.</p>
</div>

**Case: a seat that was there.** The buyer was looking for the toilet seat of a discontinued Cesame Aretusina. The local model searched Jo-Bagno once, for "copriwater", looked at 5 results, and replied: "Il copriwater Aretusina della Cesame non è disponibile nel nostro catalogo." Jo-Bagno sells the [Copriwater WC Aretusina Ceramica Cesame](https://jo-bagno.it/cesame/copriwater-wc-aretusina-ceramica-cesame-termoindurente.html) for €59.

**Case: searching for the brand instead of the need.** The buyer needed a concealed cistern for a wall only 1,200 mm high and mentioned a Geberit model they were considering. The local model searched Jo-Bagno twice, both times for "cassetta scarico geberit unica+", and replied that the Geberit Unica+ is not in the catalogue. The shop lists a [Prosys 150 installation module](https://jo-bagno.it/accessori-di-montaggio-sanitari/modulo-di-installazione-per-sanitari-sospesi-e-pareti-in-cartongesso-prosys-150.html) whose page states "altezza installazione 820 mm".

### Finding 4. The stronger agent loses most of its misses after the product has appeared

When GPT-5.5 missed a fitting product, the product had appeared in its own search results in 23 of 34 cases: 7 times in the list without being opened, 14 times opened and then passed over, and twice chosen in a form that failed a rule.[^33] In two of these cases, the last two below, it rejected a fitting product over a detail the buyer had mentioned loosely or not at all. Five more that the classification rules first labelled the same way rest on judge verdicts that my later review overturned or voided; there the agent’s decline was right or cannot be decided. This reading of its reasons is mine, from the agent's own words, and I have not tested it.

<div class="post-image">
<img src="/static/assets/images/blog/artifact__agentic_commerce_II/iii_f4_where_lost.png" alt="Where each model lost a fitting product, frozen verdicts" />
<p class="post-image-caption">Figure 4. Where each model lost a fitting product.</p>
</div>

**Case: the €289 cabin ranked first.** This is the cabin from the introduction. At OBI the [Box doccia a soffietto 3 lati regolabile 80x80x80 cm](https://www.obi-italia.it/p/3513447/box-doccia-a-soffietto-3-lati-regolabile-bianco-80x80x80-cm) came first in three of GPT-5.5's eight searches. It opened a larger 92 × 90 × 92 version instead and declined: "Il box a 3 lati verificato arriva a 92x90x92 cm, quindi supera la larghezza massima richiesta di 88 cm". The saved records list both boxes as available in store only. The agent’s reason holds for the box it opened; its mistake was opening the wrong size. In the naming test, GPT-5.5 recommended a fitting cabin for this pair in 3 of 3 runs on the unchanged catalogue, so this particular miss was run-to-run variation.

**Case: a "maybe" treated as a must.** The buyer wanted a floor-standing vanity 100 to 120 cm wide, "magari con vasca spostata lateralmente tipo 70+35". GPT-5.5 opened InBagno's [Kleo 100 cm floor unit](https://www.inbagno.it/mobili-bagno-online-oltre-91-cm/29056-mobile-bagno-a-terra-100-cm-rovere-africa-due-ante-con-lavabo-kleo.html) (€286, "Tipologia: Mobile bagno a terra") and declined, "in particolare la vasca spostata lateralmente tipo 70+35: nelle schede controllate questa caratteristica non è indicata."

**Case: left or right.** The buyer wanted a corner bath for a niche of at most 160 cm. GPT-5.5 opened Iperceramica's 160 cm Silia corner baths and declined because "non è stato specificato il verso necessario per la nicchia, cioè destra o sinistra."

### Finding 5. A number that does not say what it measures stops the agent and the judge alike

These are examples from the pages, not rates. For each one, every field of the saved record and the visible text of the saved page were searched for the missing fact.[^34]

**Case: two mixer heights.** A buyer needed a mixer for a 20 cm countertop basin, so the spout had to stand at least 28 cm above the counter. Deghi's [Mamba mixer](https://www.deghi.it/miscelatore-lavabo-alto-in-ottone-cromo-mamba) says "Altezza: 28 cm" and never says what is 28 cm high; no field on the page mentions the spout. Dwelli's [Bongio Gio3](https://dwellistore.it/bongio-gio3-81720-miscelatore-lavabo-alto.html) has the same problem with "Altezza: 30 cm". Jo-Bagno's [Serie Acqua mixer](https://jo-bagno.it/serie-acqua/miscelatore-monocomando-lavabo-alto-acqua.html) says "Altezza: bocca erogazione mm 255", which settles the question at once: 25.5 cm is too low.

**Case: a depth in the wrong unit.** An OBI [Geberit Sigma8 cistern](https://www.obi-italia.it/p/1076777/cassetta-wc-da-incasso-geberit-sigma-in-ceramica) gives its depth as "0.80 CMT" in the page's structured data and as "profondità di soli 8 cm" in its description. Software that reads the structured data gets a depth one tenth of the real one.&#32;

**Case: facts that are simply absent.** OBI's [Idrostile WC frame](https://www.obi-italia.it/p/6136683/telaio-incasso-wc-a-parete-idrostile-510x1176-mm-nero) states its size (510 × 1176 mm) but names no compatible toilets and no fixing measures, and its breadcrumb files it under "Pulsanti per cassette incasso wc", flush buttons. OBI's Limonar bronze taps state their finish, and none of the three pages says whether they mount on the wall, which the buyer asked for.

### Finding 6. A product's name affects whether the agent finds it and whether it picks it

This is a small test. I took the 11 cases where a known fitting product never appeared in an agent's searches (in 9 of them only the local model's) and the shop's title used a different word for the product type from the buyer's. In a copy of the catalogue I added the buyer's word to that product's title and changed nothing else, then ran GPT-5.5 three times with the original catalogue and three times with the copy.[^35]

The change helped in 2 cases, and no case fell below the protocol’s threshold, though two cases that passed either way went from 3 of 3 to 2 of 3 with the change. In 5 cases GPT-5.5 succeeded with the original title too; most of the original misses were the local model's, and the stronger agent got past the title on its own. In 3 it failed either way. One more case improved, but whether its product actually fits the buyer's wall is disputed (finding 7), so I leave it out.

<div class="post-image">
<img src="/static/assets/images/blog/artifact__agentic_commerce_II/iii_f6_naming_test.png" alt="Naming test outcomes on 11 cases" />
<p class="post-image-caption">Figure 5. Outcome of the naming test on 11 cases.</p>
</div>

**Case: listed but not recognised.** At Deghi, a three-sided cabin for the shower-cabin request appeared in GPT-5.5's search results in every run, with or without the change. With "cabina doccia 3 lati" added to its title, GPT-5.5 recommended this listing in 3 of 3 runs. With the original title it never did: one run passed with a sibling listing of the same box with a corner opening, and the other two chose a 70 × 100 × 70 box that failed.

**Case: a different word for the same thing.** At Jo-Bagno the buyer asked for a "cassetta di scarico incasso" and the shop calls the product a "Modulo di installazione". With the buyer's words in the title GPT-5.5 recommended it in 2 of 3 runs; with the original title, in none.

The two cases point to two separate effects of a title: it decides whether a product turns up in a search, and, once it has turned up, whether the agent recognises it as the thing the buyer asked for.

### Finding 7. A model that judges other models has to be checked

The judge's first pass was capped at 2 catalogue lookups to save money. Re-judging with 6 changed the outcome of 68 of 1,044 runs. On 30 random cases the judge agreed with my review on 24 at first (80%, 63–90%) and on 28 after the re-judge (93%, 79–98%).[^36] On 15 cases picked because the judge and an agent disagreed, 8 rested on a judge verdict I overturned; that figure belongs to the selection, so it is no error rate.

**Case: a size the product does not come in.** The judge passed Jo-Bagno's SWING shower enclosure for an 80 × 120 cm and a 70 × 100 cm request. The page's own option list offers a door of 65 to 90 cm and a fixed side of 70 to 100 cm. A second line on the same page, "Misura: da 100/120/130/140/150/160/170 cm", contradicts that list, and the judge took its sizes from it.

**Case: two names, one assumption.** The judge called declines wrong because shops sell seats for the Cesame "Aretusa", reasoning that it is "the same series as Aretusina". It is a different product.

**Case: a quote that is not on the page.** On its first pass the judge quoted "Altezza bocca erogazione: 28 cm" from a Deghi Mamba page that says only "Altezza: 28 cm". Those words would have settled the rule, and the page does not contain them.[^37]

**Case: the same pages judged both ways.** For a buyer whose wall is 8 cm thick including plaster, the judge accepted 80 mm cisterns as fitting in 7 verdicts and rejected them in 5, because the plaster would leave no room, including on the same OBI and Bagnodistile pages. I could not settle it either, so the request is reported as undecided and used as evidence for neither side.


[^31]: Failure analysis computed after the freeze from the frozen verdicts (`failure_analysis.md`, section b). The 66 cases are listed one by one in the evidence pack, finding 2.

[^32]: Search effort over 407 runs per model, GPT-5.5 first run (`post_freeze_checks/`). Quartiles of searches per request: Qwen 1 / 1 / 2, GPT-5.5 4 / 6 / 8. The check describes effort and claims no cause.

[^33]: Answerable pairs without a passing answer, with search results rebuilt by replaying every logged search, because the saved traces cut long results at 2,048 bytes (`ERRATA.md` item 6, `section_c_corrected.md`). On the frozen verdicts: Qwen, 54 cases: 47 never retrieved, 6 listed but not opened, 1 opened. GPT-5.5, 34 cases: 11, 7, 14 and 2. Two per model are declines the frozen verdicts scored correct on pairs where a fitting product exists (ERRATA item 3).

[^34]: Fields scanned: title, breadcrumb, price, availability, structured data, specification table, description, schema description, variants, plus the visible text of the saved HTML. Evidence pack, finding 5.

[^35]: Protocol committed before each step (`replay_fix/PROTOCOL_v4.md`). GPT-5.5 at default sampling, three runs per version; the first run of each was seen before the reading rule was fixed. Rule: helped = at least 2 of 3 passes with the buyer's word and at most 1 of 3 without. Cost $10.68 for both steps.

[^36]: The review is model-assisted (section 3.1), so this compares the judge with one person's review supported by a second model of the same family. An independent annotation is planned.

[^37]: Of 19 judge quotes flagged as not found on the page, 9 are found once quotation marks and similar characters are normalised, and 5 were on the saved page already in “Label: value” form. Of the 5 left, 2 are this quote and 3 join real lines with "|" or "..." (`post_freeze_checks/`).
