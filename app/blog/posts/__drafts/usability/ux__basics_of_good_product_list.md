---
title: "The Basic of a Good Product list"
thread: ux
keywords: [product list, ecommerce UX, usability, WooCommerce]
author: "Federico Caria"
date: "2022-04-11"
tags: 
summary: "Learning frontend. A demo created to demonstrate the basics of a product listing with good UX."
image: "/static/assets/images/monsieur_lib/monsieur_lib_bkg.png"
---

An ineractive demo to experience how an enough good product list should work. Don't be too formal: the UI isn't exactly dribble-ready, but... aren't we talking usability here?

Download on [GitHub]() | Or play [here](https://caria-io-productlist.onrender.com/). 

## 1. Do not make us think
There was that book by [Steve Krug](https://sensible.com/) called [Don't Make Me Think](https://sensible.com/dont-make-me-think/). Come spesso mi capita di fare, raccomando un libro senza averlo letto, sapendo già che è un buon testo, o almeno un testo utile. Ma Come potrebbe non esserlo visto il titolo? Do not make me think non incarna perfettamente solo la merciless idea di **Usability** → **Ease** → **Common Sense**, quintessenza del nowadays commerce, ma iperbolicamente richiama il termine ἀνόητος che connota altrettanto perfettamente l'essere umano nel suo stato di sviluppo (o inviluppo?) attuale. Deve essere un buon libro. 

#### 1.1. Common processing layer or **primitives**
A parte i scherzi, there is a fundamental layer to human processing che non cambia a prescindere dall' attività in cui uno è impegnato. È un po' come la digestione, il meccanismo è lo stesso a prescindere di cosa hai magiato, così con il processing di informazione funziona, comprarsi un paio di scarpe e risolvere uno dei Milleium Prize problems implica una serie di processing steps la cui baseline è identica. In essence, any brain builds on primitives which should be treated as requirements.



##### 1.1.2
Questo razionale è semlice tanto da aiutare ad evitare errori grossolani 

### 2. Basics Features Make Users Happy
In 15 years of careers I have learned that the bare minimum make customers happy. Things might get more complex later, but for now, let’s stick to the basics—enough to support essential behaviors like comparison without overcomplicating with advanced heuristics or context.

- **Breadcrumbs**: Let users know where they are and how they got there. Breadcrumbs provide context, make navigation easier, and clarify category relationships.

- **Product List Title**: Every list needs a clear, consistent title, placed below breadcrumbs. Inject it via API to avoid inconsistent naming and improve SEO.

- **Number of Products**: Always show how many items are in the list. Place it above or below the list, e.g., “347 items.”

- **Filtering Tool**: Essential for medium to large catalogs. Include at least five filters: brand, size, color, price, and user ratings. Desktop: sidebar; mobile: off-canvas toggle.

- **Sorting Tool**: Let users order items by relevance (default), price, rating, newest, etc.

- **List Entries**: Each product must include an image, name, and price. Display as a grid or list depending on product type and comparison needs.

- **Pagination**: Desktop: 50–100 items; mobile: 25–50. “Load more” is preferred; traditional pagination works. Avoid infinite scrolling.


### 3. Behavior Makes Users Feel at Home



### 4.What is Missing
I said above not to formalize you, it's just a demo made on the fly with the aim of testing once again the state of my turbulent relationship with React and having you interact with a list that behaves like a good girl.

**Filtering: Number of products does not update**

**Filters do not grey**

Download on [GitHub]() | Or play [here](https://caria-io-productlist.onrender.com/). 