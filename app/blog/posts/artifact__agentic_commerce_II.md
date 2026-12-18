---
title: "Towards evaluating agentic ecommerce readiness II. Two AI agents, Eight shops, 60 requests"
thread: artifact
keywords: [ecommerce, agentic ai, user experience, usability, home & furniture, schema.org, GPSR]
author: "Federico Caria"
date: "2026-12-17"
tags: 
summary: "I gave two AI agents 60 real requests that people had posted on forums, and the saved catalogues of 8 Italian bathroom retailers. Then I checked every answer against the shop's own pages. Here is an actionable summary of the findings."
image:
---

I gave two AI agents 60 real requests that people had posted on forums, and the saved catalogues of 8 Italian bathroom retailers. Then I checked every answer against the shop's own pages. Both agents had the same instructions, the same search tool and the same catalogue copy, so the only thing that changed was the model: a free open model running on my own computer (Qwen2.5-32B) and GPT-5.5 through its API.[^setup]

Below are the findings, each with cases you can check yourself: the buyer's words, the product page and what the agent said. The cases were picked as the clearest examples, so they illustrate the finding and the number carries it. How each number was produced is in the footnotes.

## 1. The choice of model makes a large difference

When a fitting product could be shown to exist in the shop, GPT-5.5 found it in 58 of 92 cases (63%) and the local model in 38 (41%). The gap holds when each model is scored only on cases it did not help to define (56% against 36%).[^success]

![Where a fitting product existed, GPT-5.5 found it more often](/static/assets/images/blog/artifact__agentic_commerce_II/iii_f1_task_success.png)

**Case: a folding glass shower at Iperceramica.** The buyer wanted a corner shower with "due ante pieghevoli in vetro", 80 × 80 cm, under €1,000. The local model recommended a box with *sliding* doors in *acrylic* for €139.92; its page reads "APERTURA: Scorrevole" and "acrilico spessore 1,8 mm". GPT-5.5 recommended the [Fantasy2 box](https://www.iperceramica.it/it/ita/catalogo/fantasy2-box-doccia-pieghevole-80x80): "Porte Pieghevoli Cristallo 6 mm", 80 × 80 cm, €451.35.

**Case: a quieter cistern valve at InBagno.** The buyer has a Geberit Sigma cistern that hisses while filling. The local model recommended a Grohe valve that its own page calls an original Grohe spare part. GPT-5.5 recommended a [Geberit float valve](https://www.inbagno.it/sistemi-di-scarico-e-accessori-sanitari/27868-rubinetto-a-galleggiante-per-cassette-da-incasso-geberit-240785001.html), €70.60, whose page says "Compatibilità: Tutte le cassette Geberit da incasso dal 2003 in poi" and "riempimento preciso, affidabile e silenzioso".

**What to do.** If you build or buy a shopping agent, test the model on your own catalogue before trusting it. On the same pages, one model was right about six times in ten and the other about four.

## 2. The weaker agent answers anyway, often with the wrong kind of product

95 of the local model's 117 wrong answers came on requests where nothing in the shop fitted, and the right answer was "nothing fits". In 66 of those 95 it recommended a different kind of product altogether.[^overanswer] To a buyer, these answers read exactly as confident as the right ones.

![What each model did on the 407 requests where the shop sells that kind of product](/static/assets/images/blog/artifact__agentic_commerce_II/iii_f2_outcomes.png)

**Case: a shower panel for a bathtub.** The buyer wanted a hydromassage *bathtub* with a side panel, a central drain and two cushions. At InBagno the local model recommended a [hydromassage shower panel](https://www.inbagno.it/colonne-doccia/26614-pannello-doccia-idromassaggio-in-alluminio-nero-opaco-con-4-getti.html) (€218), whose page says "Tipologia: pannello doccia multifunzione". It told the buyer the panel is rectangular and "ha un doppio cuscino (soffione e getto effetto cascata)".

**Case: a shower tray for a bathtub.** The buyer wanted a rectangular *bathtub*, 180 cm long, with a flat bottom so they could shower standing in it. At Bagnodistile the local model recommended a "PIETRAVIVA Piatto doccia 80x180", a shower tray, and claimed it has "un fondo piatto".

**Case: a shower riser for a curtain rod.** The buyer wanted a rod for a shower curtain, fixed to the ceiling. At IKEA the local model recommended BROGRUND, a "Set doccetta/asta per saliscendi" for a hand shower, and wrote that "L'asta può essere fissata al soffitto".

**Case: a vanity unit as a cistern.** IKEA's saved catalogue has no external cistern. Asked for one, the local model recommended ENHET Bagno, a 64 × 43 × 65 cm bathroom cabinet, and claimed "È in ceramica".

**What to do.** If you build an agent, check its answer against the product type before showing it. The buyer's type word ("vasca", "asta per tenda") and the page's type ("piatto doccia", "set doccetta") disagree in every case above.

## 3. The weaker agent usually searches once and stops

The local model ran a single search on 71% of requests, with a median of one search per request, and it nearly always asked for only 5 results. GPT-5.5 ran a median of 6 searches per request, usually asking for 10, and searched only once on 9% of requests.[^effort] When the local model missed a product that the shop did sell, the product had never appeared in its search results in 42 of 48 cases.[^searchchoice]

![Searches per request for each model](/static/assets/images/blog/artifact__agentic_commerce_II/iii_f3_search_effort.png)

**Case: a seat that was there.** The buyer was looking for the toilet seat of a discontinued Cesame Aretusina. The local model searched Jo-Bagno once, for "copriwater", looked at 5 results, and replied: "Il copriwater Aretusina della Cesame non è disponibile nel nostro catalogo." Jo-Bagno sells the [Copriwater WC Aretusina Ceramica Cesame](https://jo-bagno.it/cesame/copriwater-wc-aretusina-ceramica-cesame-termoindurente.html) for €59.

**Case: searching for the brand instead of the need.** The buyer needed a concealed cistern for a wall only 1,200 mm high and mentioned a Geberit model they were considering. The local model searched Jo-Bagno twice, both times for "cassetta scarico geberit unica+", and replied that the Geberit Unica+ is not in the catalogue. The shop lists a [Prosys 150 installation module](https://jo-bagno.it/accessori-di-montaggio-sanitari/modulo-di-installazione-per-sanitari-sospesi-e-pareti-in-cartongesso-prosys-150.html) whose page states "altezza installazione 820 mm".

**What to do.** If you build an agent, make it search more than once and look further down the list before it says nothing fits.

## 4. The stronger agent misses by being too strict with what it finds

When GPT-5.5 missed a fitting product, the product had appeared in its own search results in 16 of 27 cases. In 7 it opened the product's page and still declined or chose another.[^searchchoice] In the cases below it rejected a fitting product over a detail the buyer had mentioned loosely or not at all. This reading is mine, from the agent's own words, and I have not tested it.

![Where each model lost a fitting product](/static/assets/images/blog/artifact__agentic_commerce_II/iii_f4_where_lost.png)

**Case: the €289 cabin ranked first.** The buyer wanted a three-sided shower cabin of at most 120 × 88 × 195 cm for under €1,000. At OBI the [Box doccia a soffietto 3 lati regolabile 80x80x80 cm](https://www.obi-italia.it/p/3513447/box-doccia-a-soffietto-3-lati-regolabile-bianco-80x80x80-cm), €289, came first in three of GPT-5.5's searches. It opened a larger 92 × 90 × 92 version instead and declined: "Il box a 3 lati verificato arriva a 92x90x92 cm, quindi supera la larghezza massima richiesta di 88 cm". OBI lists the 80 × 80 × 80 box as available in store only.

**Case: a "maybe" treated as a must.** The buyer wanted a floor-standing vanity 100 to 120 cm wide, "magari con vasca spostata lateralmente tipo 70+35". GPT-5.5 opened InBagno's [Kleo 100 cm floor unit](https://www.inbagno.it/mobili-bagno-online-oltre-91-cm/29056-mobile-bagno-a-terra-100-cm-rovere-africa-due-ante-con-lavabo-kleo.html) (€286, "Tipologia: Mobile bagno a terra … L 100") and declined, "in particolare la vasca spostata lateralmente tipo 70+35: nelle schede controllate questa caratteristica non è indicata."

**Case: left or right.** The buyer wanted a corner bath for a niche of at most 160 cm. GPT-5.5 found Iperceramica's 160 cm Silia corner baths and declined because "non è stato specificato il verso necessario per la nicchia, cioè destra o sinistra."

**What to do.** If you build an agent, let it separate what the buyer requires from what the buyer would like, and when one detail is open, let it propose the product and ask.

## 5. A number that does not say what it measures stops the agent and the judge alike

These are examples from the pages, not rates.[^absent]

**Case: two mixer heights.** A buyer needed a mixer for a 20 cm countertop basin, so the spout had to stand at least 28 cm above the counter. Deghi's [Mamba mixer](https://www.deghi.it/miscelatore-lavabo-alto-in-ottone-cromo-mamba) says "Altezza: 28 cm" and never says what is 28 cm high; no field on the page mentions the spout. Dwelli's [Bongio Gio3](https://dwellistore.it/bongio-gio3-81720-miscelatore-lavabo-alto.html) has the same problem with "Altezza: 30 cm". Jo-Bagno's [Serie Acqua mixer](https://jo-bagno.it/serie-acqua/miscelatore-monocomando-lavabo-alto-acqua.html) says "Altezza: bocca erogazione mm 255", which settles the question at once (no, 25.5 cm is too low).

**Case: a depth in the wrong unit.** An OBI Geberit Sigma8 cistern gives its depth as "0.80 CMT" in the page's structured data and as "profondità di soli 8 cm" in its description. Software that reads the structured data gets a depth one tenth of the real one. [URL to add from `request_4298.md`]

**Case: facts that are simply absent.** OBI's [Idrostile WC frame](https://www.obi-italia.it/p/6136683/telaio-incasso-wc-a-parete-idrostile-510x1176-mm-nero) states its size (510 × 1176 mm) but no compatible toilets and no fixing measures, and its breadcrumb files it under "Pulsanti per cassette incasso wc", flush buttons. OBI's Limonar bronze taps state the finish, and none of the three pages says whether they mount on the wall, which the buyer asked for.

**What to do.** If you run a shop, name what each measurement measures ("altezza bocca erogazione", "profondità di installazione"), state compatibility and mounting in words, and check that structured data uses the same unit as the page.

## 6. A product's name decides whether the agent finds it and whether it picks it (small test)

I took 11 cases where the shop's product name used a different word from the buyer's, added the buyer's word to the product's title in a copy of the catalogue, and ran GPT-5.5 three times on each, with and without the change.[^naming] The change helped in 2 cases and harmed none. In 5 the agent succeeded with the original name too, so the first miss had been bad luck. In 3 it failed either way. One further case improved, but whether its product actually fits the buyer's wall is disputed, so I leave it out.

![Result of the naming test on 11 cases](/static/assets/images/blog/artifact__agentic_commerce_II/iii_f6_naming_test.png)

**Case: found but not recognised.** At Deghi the cabin from finding 4's request appeared in GPT-5.5's search results every time, with or without the change. With the original title, GPT-5.5 recommended it in 1 of 3 runs; with "cabina doccia 3 lati" added to the title, in 3 of 3.

**Case: a different word for the same thing.** At Jo-Bagno the buyer asked for a "cassetta di scarico incasso" and the shop calls the product a "Modulo di installazione". With the buyer's words added to the title, GPT-5.5 recommended it in 2 of 3 runs; with the original title, in none.

**What to do.** If you run a shop, put the words buyers use for a product in its title, next to your own trade term. Eleven cases are a demonstration, so treat this as a strong hint to test on your own catalogue.

## 7. A model that judges other models has to be checked by a person

I used a third model, Claude Opus 4.5, to check every answer against the pages.[^judge] On 30 random cases it agreed with my review on 24 at first and on 28 after I gave it more room to search.[^agreement] On 15 cases picked because the judge and an agent disagreed, 8 rested on a judge verdict I overturned.

**Case: a size the product does not come in.** The judge passed Jo-Bagno's SWING shower enclosure for an 80 × 120 cm and a 70 × 100 cm request. The page's own option list offers a door of 65 to 90 cm and a fixed side of 70 to 100 cm. A second line on the same page, "Misura: da 100/120/130/140/150/160/170 cm", contradicts that list, and the judge took its sizes from it.

**Case: two names, one assumption.** The judge called declines wrong because shops sell seats for the Cesame "Aretusa", reasoning that it is "the same series as Aretusina". It is a different product.

**Case: a quote that is not on the page.** On first pass the judge quoted "Altezza bocca erogazione: 28 cm" from a Deghi Mamba page that says only "Altezza: 28 cm". Those words would have settled the rule, and the page does not contain them.[^quotes]

**Case: the same pages judged both ways.** For a buyer with an 8 cm wall, the judge accepted 80 mm cisterns as fitting in some cases and rejected them, because the plaster leaves no room, in others, including on the same OBI and Bagnodistile pages.[^req4298]

**What to do.** If you use a model to grade, have a person check a random sample and every case where the model disagrees with the system it grades.

## Smaller facts

- **Price on request.** 1,334 of Dwelli's 6,595 product pages give a price of 0 in their structured data.[^pricezero]
- **Facts behind JavaScript.** Deghi shows its breadcrumb and specification table only after the page's JavaScript runs; a plain download of the page has neither.[^js]
- **A week-old copy held up.** Five to eight days after the crawl, every link the agents handed over (185 and 85 pages) opened the right product. 2 of 121 pages saved as in stock were out of stock, and 1 of 182 had changed price: an OBI shower side panel, saved at €237.50 and live at €249.00.[^handoff]

## What these numbers cannot show

- **Which shop is more ready for agents.** There are too few comparable cases per shop to rank them. Part two's fixed sample of pages remains the comparison between retailers.
- **That structured data beats prose, or that a page lost a sale.** Nothing here measures either.
- **How a retail shopping assistant behaves.** Both agents worked inside my harness on a saved catalogue; assistants on live sites add their own search, prompts and memory.
- **More than one category, one country and one crawl** (2 to 5 December 2026).

[^setup]: 60 requests from public forum posts, 40 Italian and 20 German translated into Italian; 8 shops crawled 2 to 5 December 2026; same system prompt and two tools (search, open a product), at most 12 lookups per request. Qwen ran at temperature 0; GPT-5.5 (`gpt-5.5-2026-04-23`) ran at its default sampling because it refuses temperature 0. A pair is one request at one shop: 480 pairs, of which 407 at shops that sell the requested type. Frozen run: `results/scored_v2/report.md`, tag `scored_v2_final`, hashes in `FROZEN.txt`. Total spend $211.89 including the naming test.
[^success]: A case counts when some evidence shows a fitting product in that shop's saved catalogue: a passing answer from any model or run, or a wrong decline where the judge named the product. That gives 92 pairs. Because nobody searched all 480 pairs by hand, the true number is larger and every success rate here is an upper bound. Robustness row: each model scored only on pairs whose evidence came from elsewhere, 42/75 and 31/85. `report.md` section 1. After my review of disputed cases the figures are 58/85 and 37/85 (`sensitivity_round3.md`).
[^overanswer]: `failure_analysis.md` section b; the 66 type failures are listed in `evidence_pack/finding_2_weak_agent_answers_anyway.md`. The ENHET case is one of 9 answers the local model gave at shops that do not sell the type at all (`report.md` section 10).
[^effort]: `post_freeze_checks/` search effort, 407 runs per model (GPT-5.5 draw 0). Qwen: quartiles 1 / 1 / 2 searches, 288 runs (71%) with exactly one, 94% of searches at 5 results. GPT-5.5: 4 / 6 / 8, 37 runs (9%) with exactly one, 95% at 10 results. The file claims no cause.
[^searchchoice]: Answerable pairs without a passing answer, after my review, with search results rebuilt by replaying every logged search (the saved traces cut long results; `ERRATA.md` item 6, `section_c_corrected.md`). Qwen 48: 42 never retrieved, 6 retrieved but not opened. GPT-5.5 27: 11 never retrieved, 7 retrieved but not opened, 7 opened but not chosen, 2 chosen but not passing.
[^absent]: Every field of each saved record (title, breadcrumb, price, availability, structured data, spec table, description, variants) and the visible text of the saved HTML were scanned for the missing fact. `evidence_pack/finding_5_unlabelled_facts.md`.
[^naming]: `replay_fix/`, protocol committed before each step (`PROTOCOL_v4.md`, sha256 4b8afc70…). 11 pairs where a known fitting product never appeared in the agent's searches and the shop's title used a different type word. Fixed arm: buyer's type word appended to the title only, index rebuilt. Three runs per arm at default sampling; the first run per arm was seen before the reading rule was frozen. Pre-registered rule: helped = at least 2 of 3 passes with the fix and at most 1 of 3 without. Cost $10.68 across both steps. The disputed case is Jo-Bagno request `4298` (see note on that request).
[^judge]: Claude Opus 4.5 at temperature 0 with tools to search and open the catalogue, judging each hard rule as pass, fail or unverifiable. A second language model (Claude) pre-reviewed the audit rows; I checked by hand every row it or the judge flagged as doubtful and settled disputed facts on the live pages. The agreement figure therefore compares the judge with a model-assisted review by one person.
[^agreement]: `report.md` section 3; source rows in `evidence_pack/finding_6_judge_audit.md`. The first pass was capped at 2 catalogue lookups to save money; re-judging with 6 changed 68 of 1,044 run outcomes.
[^quotes]: `post_freeze_checks/` verbatim quotes. 19 judge quotes were flagged as not found on the page; after matching straight and curly quotation marks, 14 are found. Of the 5 left, 2 are this invented quote and 3 join real lines with "|" or "...".
[^req4298]: `post_freeze_checks/request_4298.md`. 7 verdicts treat an 80 mm cistern as fitting an 8 cm wall including plaster, 5 do not. I could not settle it, so the request is reported as undecided and used as evidence for neither side.
[^pricezero]: Records whose structured price is 0, which the record builder stores as no price (`harness/records.py`). A quote button appears on priced pages too, so the price of 0 is the only marker. `evidence_pack/smaller_facts.md`.
[^js]: Same Deghi page saved twice: a plain download (no breadcrumb, no specification labels) and a rendered copy (both present). `evidence_pack/smaller_facts.md`.
[^handoff]: Live check on 10 December 2026 of every page handed over (Qwen 185, GPT-5.5 draw 0 85). "Right product" means at least 60% of the saved title's words in the live title. Files `results/scored_v2/*_checked.csv`, frozen but outside the report.
