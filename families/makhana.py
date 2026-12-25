META=dict(id="makhana",date="2026-12-25",heading="Makhana guides and recipes",sub="Cooking, storing, buying and importing makhana, explained simply.",jump="Makhana guides",anchor="b-makhana-guides",product_page="products/makhana.html",cat=("/products/makhana","See makhana grades"),slide2=("Phool makhana by suta grade","Plain and roasted flavoured makhana for retail and private label."),extra_links=[("/blog/how-to-start-a-makhana-brand","Start a makhana brand")])
NIF=("NIFTEM, Handbook of Makhana (PMFME scheme)","https://niftem.ac.in/newsite/pmfme/wp-content/uploads/2022/08/makhanawriteup.pdf")
PKG=("NIFTEM, Makhana packaging","https://niftem.ac.in/newsite/pmfme/wp-content/uploads/2022/08/makhanapackaging.pdf")
PIB=("PIB, India's makhana sector, August 2026","https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/aug/doc2026819962601.pdf")
APE=("APEDA makhana dashboard, May 2026","https://apeda.gov.in/sites/default/files/2026-08/MIC_May_Monthly_dashboard_Makhana.pdf")
def T(cap,head,rows): return '<div class="spec-wrap"><table class="spec-table"><caption>'+cap+'</caption><thead><tr>'+''.join(f'<th scope="col">{h}</th>' for h in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
def U(*x): return '<ul class="ticks">'+''.join(f'<li>{i}</li>' for i in x)+'</ul>'
M=[]
def add(**k): M.append(k)
add(slug="makhana-vs-popcorn",title="Makhana vs Popcorn: Calories, Protein and Which to Choose",h1="Makhana vs popcorn: which snack suits you?",
 desc="Makhana and popcorn compared on calories, protein, fat, crunch, cooking and cost of flavouring, with figures from NIFTEM and USDA food tables.",
 lead="Both are popped, light and easy to flavour. The numbers and the uses are different.",tag="Snack comparison",photos=["@mk15",13,"@mk16"],short="Makhana vs popcorn",
 banners=[("blog-item-15-roasted-makhana-pink-salt-and-black-pepper","02"),("blog-item-13-phool-makhana-5-suta","03"),("blog-item-16-roasted-makhana-peri-peri","03")],
 body="""<p>One is a popped water-lily seed from Bihar's ponds. The other is popped maize. They end up in the same bowl on movie night, so people often ask which one is better. The answer depends on what you want from the snack.</p>
"""+T("Plain makhana and plain air-popped popcorn, per 100 g",["","Makhana","Popcorn"],[["Energy","358 kcal","387 kcal"],["Protein","8.7 g","12.9 g"],["Fat","0.5 g","4.5 g"],["Carbohydrate","79.8 g","77.8 g"]])+"""
<p class="muted small">Makhana figures are from NIFTEM's handbook. Popcorn figures are from the USDA database for air-popped popcorn. Values change with variety and moisture.</p>
<h2>What the numbers say</h2>
<p>Per 100 g the two are close in energy and carbohydrate. Popcorn has a little more protein. Makhana has very little fat. In a normal bowl of about 30 g, the difference is only around 10 kcal, so the topping matters more than the base. A spoon of butter or a sugary coating changes either snack far more.</p>
{INFO}
<h2>Taste and texture</h2>
<p>Popcorn is crisp at the edges, with hulls that catch in the teeth. Makhana has a soft crunch right through and no hard hull. It is mild, so it takes on masala, cheese or caramel well.</p>
<h2>What each one can do in the kitchen</h2>
<p>This is where makhana pulls ahead. It goes into kheer, curry, raita and chaat, and it can be ground to thicken a gravy. Popcorn is mostly a snack. Makhana is also eaten during many Hindu fasts, when maize and other grains are avoided.</p>
<h2>Cost and effort</h2>
<p>Popcorn costs less and pops in minutes from a small packet of maize. Makhana is sold already popped, so you only need to toast it. It takes more labour to produce, because the seeds are collected from ponds by hand.</p>
<h2>Which should you pick?</h2>
"""+U("Choose popcorn for a large, low-cost bowl to share.","Choose makhana if you want a low-fat base, a fasting snack or one ingredient for both snacks and cooking.","If you sell snacks, stock both. They attract different buyers and rarely replace each other.")+"""
<p>Whole makhana and popcorn can both be a choking risk for small children. Crush makhana before giving it to them.</p>""",
 faq=[("Does makhana have more protein than popcorn?","No. Plain air-popped popcorn has about 12.9 g of protein per 100 g, and popped makhana about 8.7 g by NIFTEM's figures."),("Is makhana lower in fat than popcorn?","Yes. Plain makhana has about 0.5 g of fat per 100 g and air-popped popcorn about 4.5 g. Oil or butter added later changes both."),("Can I flavour makhana like popcorn?","Yes. Warm it with a little oil or ghee first so the seasoning sticks, then toss it with your masala.")],
 side=("Items 12-20","Makhana for retail and wholesale","Plain phool makhana by grade, and roasted makhana in several flavours, from 5 kg per item."),q="Makhana, plain and flavoured",
 related=["makhana-nutrition-facts","how-to-roast-makhana-at-home","makhana-recipes"],sources=[NIF,("USDA FoodData Central","https://fdc.nal.usda.gov/")],
 info=dict(kind="table",dark=True,kicker="Per 100 g, plain",title="Makhana vs popcorn",head=["","Makhana","Popcorn"],rows=[["Energy","358 kcal","387 kcal"],["Protein","8.7 g","12.9 g"],["Fat","0.5 g","4.5 g"],["Carbohydrate","79.8 g","77.8 g"],["Used in curries","Yes","Rarely"],["Eaten in many fasts","Yes","No"]],note="Sources: NIFTEM (makhana), USDA (air-popped popcorn).",alt="Table comparing makhana and popcorn per 100 g: energy, protein, fat, carbohydrate, use in curries and use in fasts."))
add(slug="how-to-roast-makhana-at-home",title="How to Roast Makhana at Home: Pan, Air Fryer, Oven, Microwave",h1="How to roast makhana at home so it stays crisp",
 desc="Four ways to roast makhana: pan, air fryer, oven and microwave, with times, a simple crispness test and five masala ideas.",
 lead="Low heat and a little patience. Four methods, and the test that tells you it is done.",tag="How to",photos=["@mk16",12,"@mk18"],short="Roast makhana at home",
 banners=[("blog-item-16-roasted-makhana-peri-peri","02"),("blog-item-12-phool-makhana-6-suta","03"),("blog-item-18-roasted-makhana-pudina","02")],
 body="""<p>Makhana straight from the packet is often a bit chewy, because it takes in moisture from the air. Roasting drives that moisture out and brings back the crunch. The only real mistake is high heat, which browns the outside while the middle stays soft.</p>
<h2>Before you start</h2>
<p>Spread the makhana on a plate and remove any hard, dark or unpopped seeds. Use a wide pan and small batches. Two cups at a time is plenty.</p>
<h2>Four ways to roast</h2>
"""+T("Starting times for about 2 cups (50 g)",["Method","Heat","Time"],[["Heavy pan","Low flame, stirring often","8-12 minutes"],["Air fryer","160°C, shake halfway","5-8 minutes"],["Oven","150°C, single layer","10-12 minutes"],["Microwave","Full power, 30-second bursts","2-3 minutes in total"]])+"""
<p>Appliances differ, so treat these as a starting point and test early.</p>
{INFO}
<h2>The press test</h2>
<p>Take one out, let it cool for a minute and press it between two fingers. If it breaks into powder with a clean snap, it is ready. If it bends or squashes, give it two more minutes. Always test a cooled piece, because hot makhana feels softer than it is.</p>
<h2>With ghee, oil or nothing</h2>
<p>Dry roasting works well if you plan to cook with the makhana or store it. For a snack, use about one teaspoon of ghee or oil for two cups. Add it once the makhana is crisp, then toss on low heat for another minute.</p>
<h2>How to make the masala stick</h2>
"""+U("Season while the makhana is warm and lightly coated in ghee.","Use finely ground spices. Coarse salt falls to the bottom of the bowl.","Switch off the flame before you add chilli or garlic powder, which burn quickly.")+"""
<h2>Five easy flavours</h2>
"""+U("<strong>Pink salt and pepper:</strong> crushed black pepper and Himalayan salt","<strong>Peri peri:</strong> <a href=\"/blog/item-52-red-chilli-powder\">chilli powder</a>, garlic powder, a pinch of sugar and dried mango powder","<strong>Pudina:</strong> dried mint, chaat masala and black salt","<strong>Haldi jeera:</strong> <a href=\"/blog/item-51-turmeric-powder-haldi\">turmeric</a>, roasted cumin and salt","<strong>Gur makhana:</strong> melted jaggery with a little ghee and sesame, cooled on a greased plate")+"""
<h2>Storing what is left</h2>
<p>Cool it completely before you close the jar. Warm makhana gives off steam and turns soft within hours. In an airtight jar it stays crisp for a week or two, and two minutes in a warm pan will refresh it.</p>""",
 faq=[("How long does it take to roast makhana?","About 8-12 minutes in a pan on a low flame for two cups, or 5-8 minutes in an air fryer at 160°C."),("Why is my roasted makhana still chewy?","The heat was too high or the time too short, so the centre kept its moisture. Lower the flame and roast for a few more minutes."),("Can I roast makhana without oil?","Yes. Dry roasting on low heat makes it crisp. You need a little ghee or oil only to hold the masala.")],
 side=("Items 12-14","Phool makhana by grade","6 suta, 5+ suta and 4 suta makhana for shops, caterers and snack makers."),q="Phool makhana for roasting",
 related=["makhana-recipes","how-to-store-makhana","item:15"],sources=[PKG],
 info=dict(kind="grid",dark=False,kicker="For about 2 cups",title="Four ways to roast makhana",cells=[("@mk15","Heavy pan","Low flame, 8-12 minutes, stir often"),("@mk18","Air fryer","160°C, 5-8 minutes, shake halfway"),("@mk20","Oven","150°C, 10-12 minutes, single layer"),("@mk16","Microwave","30-second bursts, 2-3 minutes in total")],note="Ready when a cooled piece snaps into powder.",alt="Four ways to roast makhana with heat and time: heavy pan, air fryer, oven and microwave."))
add(slug="makhana-recipes",title="7 Easy Makhana Recipes: Kheer, Raita, Chaat, Curry and More",h1="Seven easy makhana recipes for every day",
 desc="Seven quick makhana recipes: kheer, raita, chaat, matar makhana, trail mix, jaggery makhana and a gravy thickener, with simple quantities.",
 lead="From a ten-minute raita to a slow kheer. One bag, seven ways to use it.",tag="Recipes",photos=["@kheer","@mk19",14],short="7 makhana recipes",
 banners=[("blog-item-14-phool-makhana-4-suta","02"),("blog-item-13-phool-makhana-5-suta","02"),("blog-item-19-roasted-makhana-tangy-tomato","02")],
 body="""<p>Most people buy makhana for one dish and forget the rest of the packet. Here are seven ways to finish it. Quantities serve three to four people. Roast the makhana first in every recipe, because raw makhana goes spongy when it meets liquid.</p>
{INFO}
<h2>1. Makhana kheer</h2>
<p>Roast 1 cup of makhana in 1 teaspoon of ghee and crush half of it. Simmer 1 litre of full-cream milk for 15 minutes, add all the makhana and cook for 15 minutes more, until thick. Add 4 tablespoons of sugar or <a href="/blog/item-33-jaggery-powder">jaggery powder</a>, a little cardamom, and chopped almonds and pistachios. If you use jaggery, take the pan off the heat first so the milk does not split.</p>
<h2>2. Makhana raita</h2>
<p>Whisk 2 cups of curd with roasted cumin, black salt and a pinch of chilli. Stir in 1 cup of roasted makhana just before you serve.</p>
<h2>3. Matar makhana</h2>
<p>Make your usual onion-tomato gravy with ginger, coriander powder and garam masala. Add 1 cup of peas and cook until soft. Drop in 1.5 cups of roasted makhana for the last three minutes only.</p>
<h2>4. Makhana chaat</h2>
<p>Toss 2 cups of roasted makhana with chopped onion, tomato, cucumber, lemon juice, chaat masala and green chutney. Eat it straight away, while the makhana is still crisp.</p>
<h2>5. Trail mix</h2>
<p>Mix 2 cups of roasted makhana with half a cup each of roasted almonds, cashews, <a href="/blog/item-81-pumpkin-seeds">pumpkin seeds</a> and raisins. Add salt and pepper while the nuts are warm. This one travels well in lunch boxes.</p>
<h2>6. Gur makhana</h2>
<p>Melt half a cup of jaggery with 1 tablespoon of ghee until it bubbles. Add 3 cups of roasted makhana and 1 tablespoon of sesame, stir fast and spread on a greased plate. Break it apart when cool.</p>
<h2>7. Makhana as a gravy thickener</h2>
<p>Grind half a cup of roasted makhana to a fine powder. One or two tablespoons will thicken a curry and make it creamy without cream. NIFTEM's handbook also lists makhana flour as a thickener and as a part-replacement for wheat flour in chapati.</p>
<h2>Which size to buy</h2>
<p>Use <a href="/blog/item-14-phool-makhana-4-suta">4 suta</a> for kheer, curry and powder, where size does not show. Keep larger 5 or 6 suta makhana for chaat, snacks and gifting.</p>""",
 faq=[("Do I need to roast makhana before cooking?","Yes, for the best texture. Five to eight minutes on low heat keeps it from turning spongy in milk or gravy."),("Which makhana is best for kheer?","4 suta works well. It is smaller, softens evenly and costs less than premium sizes."),("Can I make makhana flour at home?","Yes. Roast, cool and grind it in a dry mixer. Sieve it and keep it in an airtight jar.")],
 side=("Item 14","4 suta makhana for kitchens","A practical size for kheer, curries and grinding, for caterers, mithai shops and grocers."),q="4 suta makhana for cooking",
 related=["how-to-roast-makhana-at-home","makhana-for-vrat-2027","item:14"],sources=[NIF],
 info=dict(kind="rows",dark=True,kicker="One bag, seven dishes",title="Seven makhana recipes",rows=[("@kheer","Kheer","Milk, cardamom, nuts"),(14,"Raita","Curd, roasted cumin"),(53,"Matar makhana","Peas in onion-tomato gravy"),("@mk19","Chaat","Lemon, chutney, onion"),(81,"Trail mix","Almonds, seeds, raisins"),(32,"Gur makhana","Jaggery, ghee, sesame"),(12,"Gravy thickener","1-2 spoons of powder")],alt="Seven makhana recipes: kheer, raita, matar makhana, chaat, trail mix, gur makhana and gravy thickener."))
add(slug="how-to-store-makhana",title="How to Store Makhana and Keep It Crisp for Months",h1="How to store makhana and keep it crisp",
 desc="Where to keep makhana, which container to use, how to refresh soft makhana, and storage advice for shops and warehouses.",
 lead="Moisture is the enemy. Storage tips for home kitchens, shops and warehouses.",tag="Storage",photos=["@jar",13,"@box"],short="Keep makhana crisp",
 banners=[("blog-item-13-phool-makhana-5-suta","03"),("blog-item-14-phool-makhana-4-suta","03"),("blog-item-12-phool-makhana-6-suta","03")],
 body="""<p>Popping leaves makhana full of tiny air spaces. That gives it a light crunch, and it also makes it behave like a sponge. A bowl left open on a humid evening can turn chewy before dinner. Good storage comes down to keeping air and damp away.</p>
<h2>At home</h2>
"""+U("Move makhana to an airtight steel, glass or thick plastic jar on the day you open the packet.","Dry the jar fully. A few drops of water will soften the whole batch.","Fill the jar to the top, or use a smaller one. Less air inside means a longer crunch.","Keep it in a cool, dark cupboard, away from the stove and the sink.","Use a dry spoon or a dry hand.")+"""
<h2>Fridge or no fridge?</h2>
<p>You do not need one in most months. In the monsoon, or in coastal cities, the fridge helps only if the container is truly airtight. Let the jar reach room temperature before you open it, so that water does not condense inside.</p>
{INFO}
<h2>How long does it last?</h2>
<p>NIFTEM's handbook says popped makhana can last more than a year in airtight conditions at room temperature. Always follow the date on your pack. Once a retail packet is open, use plain makhana within one to two months and flavoured makhana within two to three weeks, because the oil in the seasoning ages faster.</p>
<h2>How to rescue soft makhana</h2>
<p>If it is only chewy, dry roast it on a low flame for five to six minutes and cool it. Throw it away if you see mould, webbing or insects, or if it smells sour or stale. Roasting does not make spoiled food safe.</p>
<h2>For shops and warehouses</h2>
"""+U("Store cartons on pallets, off the floor and away from outer walls.","Choose a dry, odour-free room with pest control. Do not spray insecticide on the product.","Keep makhana away from strong spices, detergents and incense.","Check the moisture of each incoming lot, and again every few weeks.","Sell the oldest lot first, and reseal liners after every opening.","Do not stack heavy goods on top. Makhana crushes easily, and broken pieces lower the grade.")+"""
<h2>Choosing the pack</h2>
<p>NIFTEM's packaging notes ask for material that keeps out water vapour and oxygen, with as little air in the pack as possible. Laminated pouches do this at the lowest cost. PET jars also work, and customers like them because they can be closed again. For bulk bags, a sealed inner liner matters more than the outer sack.</p>""",
 faq=[("Can I keep makhana in the fridge?","Yes, in an airtight container. Let it come to room temperature before opening so moisture does not form inside."),("Why does makhana become soft?","It absorbs moisture from the air. Dry roasting for five to six minutes on a low flame brings back the crunch."),("How long does opened makhana last?","Plain makhana is best within one to two months in an airtight jar. Finish flavoured makhana within two to three weeks.")],
 side=("Bulk packs","Makhana packed for storage","Food-grade bags of 5, 10, 20 or 25 kg for domestic trade. Retail pouches can be discussed."),q="Makhana in bulk bags",
 related=["how-to-identify-good-quality-makhana","how-to-roast-makhana-at-home","makhana-wholesale-buying-guide"],sources=[NIF,PKG],
 info=dict(kind="checklist",dark=False,kicker="Home and shop",title="Keep makhana crisp",items=["Airtight jar","Dry the jar fully","Fill to the top","Cool, dark cupboard","Use a dry spoon","Away from spices","Off the floor","Oldest lot first","Nothing heavy on top","Reseal the liner"],note="Gone soft? Dry roast for 5-6 minutes on a low flame.",alt="Ten storage tips to keep makhana crisp at home and in shops."))
add(slug="how-to-identify-good-quality-makhana",title="How to Identify Good Quality Makhana: 8 Checks Before You Buy",h1="How to identify good quality makhana: eight checks",
 desc="Eight quick checks for makhana quality: size, colour, crunch, broken pieces, hard seeds, smell, dust and pack date, for shoppers and shop owners.",
 lead="Look, press, smell, sieve. A two-minute check for shoppers and shop owners.",tag="Buying guide",photos=[12,"@bigbowl",14],short="Check makhana quality",
 banners=[("blog-item-12-phool-makhana-6-suta","02"),("blog-item-14-phool-makhana-4-suta","03"),("blog-item-13-phool-makhana-5-suta","02")],
 body="""<p>Two packets of makhana can look the same on the shelf and be very different inside. You can tell a lot with your eyes and two fingers.</p>
<h2>The eight checks</h2>
<h3>1. Size</h3><p>Good lots are even. Makhana is graded by diameter, in <em>suta</em>. Larger sizes look better and cost more, but a small, clean lot is perfectly good for cooking. The warning sign is a mixed bag sold as a premium size.</p>
<h3>2. Colour</h3><p>Look for white to cream, with small reddish-brown specks. The specks come from the seed coat and are normal. Yellow or grey pieces can mean old stock or damp storage.</p>
<h3>3. Crunch</h3><p>Press one piece. Dry makhana snaps and crumbles. If it bends, it has taken in moisture.</p>
<h3>4. Fully popped pieces</h3><p>Good pieces are round and open. Flat, dense or half-popped pieces stay hard after roasting.</p>
{INFO}
<h3>5. Hard seeds and shell</h3><p>Pour some onto a plate. Bits of black shell or unpopped seed can hurt a tooth. One or two in a kilo happens. A handful does not.</p>
<h3>6. Broken pieces and powder</h3><p>Look at the bottom of the bag. A lot of powder means rough handling or old stock.</p>
<h3>7. Smell</h3><p>Fresh makhana smells of almost nothing. A musty, sour or smoky smell is a reason to refuse it.</p>
<h3>8. The label</h3><p>Check the packing date, best-before or expiry date, batch number and FSSAI number. For loose makhana, ask when the sack was opened.</p>
<h2>Is very white makhana better?</h2>
<p>Not always. Natural makhana is off-white. If a lot is bright white with no specks and has a chemical smell, ask the seller how it was treated, and get a lab test before you buy in bulk.</p>
<h2>For shop owners: test a sample from the sack</h2>
"""+U("Take 200 g from the top, middle and bottom of the bag and mix it.","Sort it into full pops, undersize, broken and foreign matter.","Weigh each pile and write down the percentages.","Compare them with the grade on your invoice.")+"""
<p>India's AGMARK rules allow a maximum moisture of 10% for the Special grade and 12% for the Standard grade. Our <a href="/guides/makhana-export-grades">makhana grade guide</a> lists the other limits, along with sizes in millimetres.</p>""",
 faq=[("What is the best quality makhana?","For snacks and gifting, large and even 5 or 6 suta makhana with few broken pieces. For cooking, a clean, dry 4 suta lot is good quality at a lower cost."),("Are the brown spots on makhana safe?","Yes. Small reddish-brown specks are left by the seed coat. Black powdery patches or a musty smell can be mould, so do not eat those."),("How do I know if makhana is fresh?","Press a piece. Fresh, dry makhana snaps and crumbles. Then check the packing date and the smell.")],
 side=("Samples first","See the lot before you buy","Order a sample, sort it on a plate and compare it with the grade we quote."),q="Makhana sample for quality check",
 related=["how-to-store-makhana","guide:makhana-export-grades","makhana-wholesale-buying-guide"],sources=[NIF,APE],
 info=dict(kind="checklist",dark=True,kicker="Before you buy",title="Eight checks for good makhana",items=["Even size","White to cream","Snaps when pressed","Round, open pops","No hard seeds","Little powder","No musty smell","Date and FSSAI number"],note="Small reddish-brown specks are normal.",alt="Checklist of eight signs of good quality makhana: even size, cream colour, snap, open pops, no hard seeds, little powder, no smell, clear label."))
add(slug="how-makhana-is-made",title="How Makhana Is Made: From Pond Seed to Popped Fox Nut",h1="How makhana is made: from pond to pop",
 desc="The journey of makhana from ponds in Bihar to your bowl: sowing, underwater harvest, two roastings, 48-72 hours of rest and hand popping.",
 lead="Seeds from the bottom of a pond, two roastings and a wooden hammer. The story behind the crunch.",tag="Origin story",photos=["@bigbowl","@jar",14],short="How makhana is made",
 banners=[("blog-item-12-phool-makhana-6-suta","02"),("blog-item-13-phool-makhana-5-suta","02"),("blog-item-14-phool-makhana-4-suta","02")],
 body="""<p>Makhana is the popped seed of <em>Euryale ferox</em>, a prickly water lily with round leaves that lie flat on still water. It is not a nut, and it is a different plant from the lotus, although both names are used in shops. Most of the world's supply comes from Bihar, especially the Mithila and Kosi region. "Mithila Makhana" has a Geographical Indication tag.</p>
<h2>A year in the pond</h2>
<p>APEDA's crop calendar starts in November, when seeds are sown in prepared water. Young plants are moved to the main field around March. Flowers come in April and May. In July the fruits burst under the water and scatter their seeds, and the harvest runs from August to October.</p>
<p>Collecting them is hard work. The seeds sink into the mud, and workers gather them by hand from the pond bed. India's estimated crop for 2025-26 is 80,590 tonnes, with about 60,000 tonnes of it from Bihar.</p>
{INFO}
<h2>From black seed to white pop</h2>
<h3>Cleaning and drying</h3><p>The seeds are washed and dried in the sun for two to three hours, until their moisture is about 31%. Then they are sorted by size, so that each batch heats evenly.</p>
<h3>First roasting</h3><p>Workers heat the seeds in an earthen pot or iron pan for five to six minutes, stirring all the time. Moisture drops to about 20%.</p>
<h3>Resting</h3><p>The warm seeds rest for 48 to 72 hours. This loosens the kernel inside its hard shell. If this step is cut short, fewer seeds pop well.</p>
<h3>Second roasting and popping</h3><p>Small batches of about 300 g go into a very hot pan for around two minutes, until they crackle. A worker scoops out a few seeds and strikes them with a wooden hammer. The shell breaks and the kernel puffs up in an instant. ICAR notes that a delay of even a few seconds gives a poor pop.</p>
<h3>Polishing and grading</h3><p>The pops are rubbed together in bamboo baskets to clean and whiten them, then sieved into sizes. Only about 35-40% of the raw seed weight becomes popped makhana.</p>
<h2>Machines are arriving</h2>
<p>ICAR engineers have developed equipment that roasts and pops without anyone touching hot seeds. It protects workers from heat and burns, and NIFTEM's handbook gives a popping efficiency above 90%. Much of the crop is still popped by hand.</p>
<h2>Why this matters when you buy</h2>
<p>The price reflects months in the water, skilled hands and a yield of little more than a third. It also explains why lots differ. Size, whiteness and the share of full pops all depend on how carefully these steps were done, so <a href="/blog/how-to-identify-good-quality-makhana">check a sample</a> before you place a large order.</p>""",
 faq=[("Is makhana a lotus seed?","No. Makhana comes from Euryale ferox, a prickly water lily. Lotus seeds come from a different plant, Nelumbo nucifera."),("When is makhana harvested?","Mainly from August to October. The popped crop reaches the market over the following months."),("Why is makhana expensive?","Seeds are gathered by hand from ponds, popping needs skilled labour, and only about 35-40% of the seed weight becomes popped makhana.")],
 side=("From Bihar's ponds","Phool makhana, graded","Tell us the size and quantity you need. We confirm the grade in writing and can send a sample."),q="Phool makhana by grade",
 related=["how-to-identify-good-quality-makhana","makhana-nutrition-facts","guide:makhana-export-grades"],sources=[NIF,PIB,APE,("ICAR, Mechanizing makhana popping","https://icar.org.in/en/node/4761")],
 info=dict(kind="steps",dark=True,kicker="From pond to pop",title="How makhana is made",photo="@bigbowl",steps=[("Gather","Seeds collected by hand, Aug to Oct"),("Dry","2-3 hours in the sun"),("First roast","5-6 minutes, stirred"),("Rest","48-72 hours"),("Roast and strike","About 2 minutes, then hammer"),("Polish and grade","Sorted by size in suta")],alt="Six steps of makhana processing: gather, dry, first roast, rest for 48 to 72 hours, roast and strike, polish and grade."))
add(slug="makhana-for-vrat-2027",title="Makhana for Vrat 2027: Mahashivratri and Navratri Ideas",h1="Makhana for vrat: Mahashivratri and Navratri 2027",
 desc="Why makhana is a favourite fasting food, five vrat-friendly ideas, what to check on flavoured packs, and a 2027 stock calendar for shops.",
 lead="Five fasting-friendly ideas for families, and a stocking calendar for shops.",tag="Festive food",photos=["@kheer2",13,1],short="Makhana for vrat 2027",
 banners=[("blog-item-13-phool-makhana-5-suta","02"),("blog-item-14-phool-makhana-4-suta","02"),("blog-item-12-phool-makhana-6-suta","02")],
 body="""<p>Makhana is a seed and not a grain, so many families eat it on fasting days when wheat, rice and dal are avoided. It is filling, quick to cook, and works for both sweet and savoury dishes. Customs differ from home to home, so follow your own family's rules.</p>
<h2>Fasting dates to plan for in 2027</h2>
"""+T("Main fasting periods, dates for India",["Occasion","Date"],[["Mahashivratri","6 March 2027"],["Chaitra Navratri","7 to 15 April 2027"],["Sharad Navratri begins","30 September 2027"]])+"""
{INFO}
<h2>Five vrat-friendly ideas</h2>
<h3>Sendha namak makhana</h3><p>Roast in ghee on a low flame until crisp. Add sendha namak (rock salt) and crushed black pepper.</p>
<h3>Makhana kheer</h3><p>Simmer roasted makhana in milk with cardamom and nuts. It keeps well in the fridge for a day.</p>
<h3>Aloo makhana</h3><p>Cook boiled potato in ghee with cumin, green chilli and rock salt. Stir in roasted makhana at the end.</p>
<h3>Makhana and nut mix</h3><p>Toss roasted makhana with almonds, cashews and raisins. It is an easy snack for people who fast at work.</p>
<h3>Curd bowl</h3><p>Thick curd, roasted makhana, chopped fruit and a spoon of honey or jaggery.</p>
<h2>Read the pack before you buy flavoured makhana</h2>
<p>Many ready flavours contain onion, garlic, iodised salt, maltodextrin or other ingredients that people avoid during a fast. Plain makhana is the safe choice. If you sell a "vrat special" pack, list every ingredient clearly and keep onion and garlic off the line.</p>
<h2>For grocers and mithai shops</h2>
"""+U("Order plain 4 and 5 suta makhana four to five weeks before each festival.","Keep 100 g and 250 g packs near sendha namak, sabudana and kuttu flour. Customers buy them together.","Offer a combo of makhana, dry fruit and jaggery for home fasting.","Put larger 6 suta makhana in gift packs for Navratri.")+"""
<p>If you are fasting and you have diabetes, are pregnant or take regular medicine, speak to your doctor before a long fast.</p>""",
 faq=[("Can we eat makhana in vrat?","Many families do, because it is a seed and not a cereal grain. Customs vary, so follow the practice in your home."),("Which salt should I use for fasting?","Sendha namak, or rock salt, is the usual choice during fasts."),("When should shops order makhana for Navratri?","Four to five weeks ahead. For Chaitra Navratri on 7 April 2027, that means early March.")],
 side=("Festive stock","Plan your vrat season orders","Tell us your city, grade and quantity. Domestic orders start at 5 kg per item."),q="Makhana for vrat season",
 related=["makhana-recipes","makhana-wholesale-buying-guide","ramadan-eid-holi-2027-sourcing-calendar"],sources=[("Drik Panchang, Chaitra Navratri 2027","https://www.drikpanchang.com/navratri/chaitra-vasant-navratri-dates.html"),("The Divine India, Maha Shivratri 2027","https://www.thedivineindia.com/amp/5827.html"),("Amit Ray, Navratri 2027 dates","https://amitray.com/chaitra-navratri/")],
 info=dict(kind="timeline",dark=True,kicker="Fasting season 2027",title="Makhana for vrat",photo="@kheer2",points=[("6 Mar 2027","Mahashivratri","Order stock by early February"),("7-15 Apr 2027","Chaitra Navratri","Order stock by early March"),("From 30 Sep 2027","Sharad Navratri","Order stock by late August")],note="Dates for India. Customs vary by family.",alt="Fasting dates in 2027 for makhana planning: Mahashivratri 6 March, Chaitra Navratri 7 to 15 April, Sharad Navratri from 30 September."))
add(slug="makhana-nutrition-facts",title="Makhana Nutrition Facts: Calories, Protein and Fibre per 100 g",h1="Makhana nutrition facts, and why the fibre figures disagree",
 desc="Makhana calories, protein, carbohydrate and fat per 100 g and per 30 g bowl, from NIFTEM data, and why fibre figures online vary so much.",
 lead="Calories, protein and fat for 100 g and for a real bowl, with a warning about the fibre number you see online.",tag="Nutrition",photos=[13,"@mk20",12],short="Makhana nutrition facts",
 banners=[("blog-item-13-phool-makhana-5-suta","03"),("blog-item-20-roasted-makhana-sour-cream-and-onion","02"),("blog-item-12-phool-makhana-6-suta","03")],
 body="""<p>Search for makhana nutrition and you will find ten websites with ten different numbers. We have used the table in the handbook from NIFTEM, a food technology institute under the Government of India, because it states values for popped makhana, which is what people eat.</p>
"""+T("Plain popped makhana (NIFTEM). The 30 g column is our calculation.",["","Per 100 g","Per 30 g bowl"],[["Energy","358 kcal","107 kcal"],["Carbohydrate","79.8 g","23.9 g"],["Protein","8.7 g","2.6 g"],["Fat","0.5 g","0.2 g"],["Moisture","10.4 g","3.1 g"],["Iron","1.4 mg","0.4 mg"],["Calcium","18.5 mg","5.6 mg"],["Magnesium","13.9 mg","4.2 mg"]])+"""
{INFO}
<h2>Is makhana high in protein?</h2>
<p>It has some, but it is mainly a carbohydrate food. A 30 g bowl gives about 2.6 g of protein. If protein is your aim, mix makhana with <a href="/blog/item-23-roasted-chana-with-skin">roasted chana</a>, nuts or <a href="/blog/item-81-pumpkin-seeds">pumpkin seeds</a>.</p>
<h2>Why the fibre figures disagree</h2>
<p>Many websites give 14.5 g of fibre per 100 g. NIFTEM's table shows crude fibre of only 0.2%. Part of the gap comes from the method, since crude fibre tests miss much of what counts as dietary fibre today. The gap is still very large. We would not print a fibre claim on a pack, or plan a diet around one, without a dietary fibre test on the actual product.</p>
<h2>What it does have going for it</h2>
"""+U("Very little fat before you add ghee or oil","No gluten cereal in the plain product","A mild taste, so you can control the salt yourself","A large bowl for a small weight, because it is so light")+"""
<h2>Flavoured packs are different</h2>
<p>Roasted and seasoned makhana includes oil, salt and sometimes sugar or milk solids. The energy and sodium can be much higher than in plain makhana, so read the panel on the pack. If you own a snack brand, test your finished recipe, because a generic table will not match it.</p>
<h2>A note for brands and importers</h2>
<p>Ask your supplier which lab and which method produced the numbers on the specification sheet. We share nutrition details for flavoured makhana with the sample, and third-party testing can be arranged on request.</p>
<p class="muted small note">This page is general food information and not medical advice. If you have a health condition, ask a doctor or dietitian about your diet.</p>""",
 faq=[("How many calories are in a bowl of makhana?","About 107 kcal in 30 g of plain popped makhana, based on NIFTEM's figure of 358 kcal per 100 g. Ghee or oil adds more."),("How much protein is in 100 g of makhana?","NIFTEM lists 8.7 g for popped makhana. Other sources give between about 7 g and 15 g, depending on the sample and method."),("Is makhana gluten free?","Plain makhana comes from a water lily seed and is not a gluten cereal. For a gluten-free claim, ask for a test and check for cross-contact.")],
 side=("Lab data","Need test reports?","Tell us which nutrients and limits you need. Third-party testing can be arranged before you order."),q="Makhana with nutrition test report",
 related=["makhana-vs-popcorn","item:15","food-trends-2027-indian-ingredients"],sources=[NIF],
 info=dict(kind="table",dark=False,kicker="Plain popped makhana",title="Makhana nutrition facts",head=["","Per 100 g","30 g bowl"],rows=[["Energy","358 kcal","107 kcal"],["Carbohydrate","79.8 g","23.9 g"],["Protein","8.7 g","2.6 g"],["Fat","0.5 g","0.2 g"],["Iron","1.4 mg","0.4 mg"],["Magnesium","13.9 mg","4.2 mg"]],note="Source: NIFTEM. Flavoured packs will differ.",alt="Makhana nutrition per 100 g and per 30 g bowl: energy, carbohydrate, protein, fat, iron and magnesium."))
add(slug="makhana-wholesale-buying-guide",title="Makhana Wholesale Buying Guide for Shops and Distributors",h1="Makhana wholesale buying guide for shops and distributors",
 desc="How to buy makhana in bulk in India: which grade to stock, how to order, freight by volume, GST rate, repacking rules and seasonal planning.",
 lead="Which grade to stock, how freight is worked out, and what to put in writing.",tag="Wholesale",photos=["@box",12,"@jar"],short="Makhana wholesale guide",
 banners=[("blog-item-14-phool-makhana-4-suta","03"),("blog-item-12-phool-makhana-6-suta","03"),("blog-item-18-roasted-makhana-pudina","03")],
 body="""<p>Makhana has a steady place in dry fruit shops, kirana stores and supermarkets. It also trips up first-time wholesale buyers, because it is light, fragile and sold in grades that mean different things to different traders. Use this guide before your first order.</p>
<h2>Decide what you are selling</h2>
"""+T("Grade by type of shop",["You are","Start with","Why"],[["Kirana or general store","4 and 5 suta","Good for cooking and daily packs"],["Dry fruit and gift shop","6 suta","Size and whiteness sell the gift pack"],["Supermarket or online store","5+ suta, and two flavours","Fills the pouch well, easy to photograph"],["Caterer or mithai maker","4 suta","Size does not show in kheer or curry"]])+"""
{INFO}
<h2>Put the grade in millimetres</h2>
<p>One trader's 5+ suta can be another trader's 6. APEDA's dashboard puts 4 suta at 12-15 mm, 5 suta at 15-18 mm and 6 suta at 18-21 mm. Write the size on the order, along with the share of undersize and broken pieces you will accept.</p>
<h2>Work out freight before you compare rates</h2>
<p>Makhana fills a truck long before it reaches the weight limit. Couriers and transporters usually charge for the space it takes. For couriers the common formula is length x width x height in centimetres, divided by 5,000. Ask for the carton size and the net weight per carton, then compare the delivered cost per kilo.</p>
<h2>GST and invoice</h2>
<p>Popped makhana falls under HSN 2008 19 21, and published rate tables list it at 5% GST. Confirm the current rate and code with your accountant, especially for flavoured products and mixes.</p>
<h2>If you plan to repack</h2>
"""+U("You need FSSAI registration or a licence as a repacker.","Your label must carry your name and address, FSSAI number, batch, dates and net quantity.","Use a laminated pouch with a good seal, and pack on a dry day.","Keep the supplier's invoice and lot number, so you can trace a complaint.")+"""
<p>Our <a href="/blog/private-label-food-brand-india-checklist">label checklist</a> covers the rest.</p>
<h2>When to buy</h2>
<p>The harvest runs from August to October, and fresh stock moves through the market after that. Demand rises before Navratri, Diwali and Mahashivratri. APEDA's May 2026 dashboard expected prices to stay firm through the year and larger grades to do better than small ones. Avoid buying a full season's stock at once unless you have a dry store.</p>
<h2>A safe first order</h2>
<p>Take samples of two grades. Order a small lot of each, sell for a month and see which one repeats. With Advikasha you can start at 5 kg per item for domestic orders and mix several items in one order.</p>""",
 faq=[("What is the minimum order for wholesale makhana?","At Advikasha, 5 kg per item for domestic trade, in food-grade bags of 5, 10, 20 or 25 kg."),("What is the GST on makhana?","Published rate tables show 5% for popped makhana under HSN 2008 19 21. Confirm the current rate with your accountant."),("Which makhana sells best in retail?","It depends on the shop. 4 and 5 suta suit daily use, and 6 suta suits gift packs. Test two grades before you stock up.")],
 side=("Wholesale","Get a makhana quotation","Send the grade, quantity and delivery city. We reply with price, packing and delivery terms in writing."),q="Wholesale makhana",
 related=["how-to-identify-good-quality-makhana","how-to-start-a-makhana-brand","item:13"],sources=[APE,("BUSY, HSN 20081921 and GST rate","https://busy.in/hsn/hsn-20081921/"),PKG],
 info=dict(kind="rows",dark=True,kicker="Wholesale makhana",title="Which grade for your shop?",rows=[(14,"Kirana store","4 and 5 suta"),(12,"Dry fruit and gift shop","6 suta"),("@mk16","Supermarket or online","5+ suta and two flavours"),("@kheer","Caterer or mithai maker","4 suta")],note="Agree the size in millimetres and check a sample first.",alt="Which makhana grade to stock by shop type: kirana, gift shop, supermarket or online, caterer or mithai maker."))
add(slug="how-to-import-makhana-from-india",title="How to Import Makhana (Fox Nuts) from India: Buyer's Steps",h1="How to import makhana from India: a step-by-step guide",
 desc="Steps for importers of makhana or fox nuts from India: specification, samples, HS code, US FDA rules, labels, packing and freight by volume.",
 lead="For importers, distributors and snack brands. Seven steps from specification to shelf.",tag="Import guide",photos=[12,"@box","@pouch"],short="Import makhana from India",
 banners=[("blog-item-12-phool-makhana-6-suta","03"),("export-enquiries","01"),("blog-item-15-roasted-makhana-pink-salt-and-black-pepper","03")],
 body="""<p>India grows most of the world's makhana, sold abroad as fox nuts, popped lotus seeds or water lily pops. Exports reached 7,265 tonnes in 2025-26. A government note from August 2026 puts the US share at about 40%, Canada at 20% and the UAE at 17%. If you are planning your first shipment, work through these steps in order.</p>
{INFO}
<h2>1. Write a specification</h2>
<p>State the diameter in millimetres, the maximum moisture, and the limits for broken and under-popped pieces. Add your aflatoxin, pesticide and microbiology limits. Our <a href="/guides/makhana-export-grades">export grade guide</a> has a table you can copy.</p>
<h2>2. Approve a sample</h2>
<p>Ask for a sample from a current lot. Photograph it, sort it, roast it and keep a sealed portion as your reference. For flavoured makhana, taste it again after two weeks.</p>
<h2>3. Check the code and the duty</h2>
<p>Since July 2025 India has used separate export codes: 2008 19 21 for popped makhana, 2008 19 22 for flour and powder, and 2008 19 29 for other makhana. Your country's import code may differ after the sixth digit. Ask your customs broker to confirm the code and duty in writing.</p>
<h2>4. Meet the food safety rules in your market</h2>
<p>For the USA, the facilities that make, pack or store the food must be registered with the FDA, and the FDA must receive prior notice before the goods arrive. The importer also has duties under the Foreign Supplier Verification Program. See our <a href="/markets/usa/makhana">makhana page for US buyers</a>. For other countries, start with our <a href="/markets/">export market pages</a> and the <a href="/gcc/">GCC pages</a>.</p>
<h2>5. Settle the label</h2>
<p>Decide on the product name shoppers will understand. "Popped water lily seeds (makhana)" is clearer than "lotus seeds", which is a different plant. Check nutrition format, allergens, languages and country of origin with a local label expert before you print.</p>
<h2>6. Plan the freight by volume</h2>
<p>A container of makhana fills up long before it is heavy. Compare quotes on cartons per container and net weight per carton. A moisture-barrier liner and dry containers matter, since the sea journey is humid. Ask about desiccants for summer sailings.</p>
<h2>7. Agree the terms</h2>
"""+U("Incoterm and named port, such as FOB or CIF","Payment terms and what triggers each payment","Documents: commercial invoice, packing list, certificate of origin, certificate of analysis, and a phytosanitary certificate if your country asks for one","What happens if a lot fails a test","Lead time from artwork approval to shipment")+"""
<h2>Bulk or finished packs?</h2>
<p>Many importers begin with plain makhana in bulk and season it locally, which gives control over flavour and shelf life. Finished private-label pouches save a step, but need more time for artwork and testing. A mixed first order lets you compare the two.</p>""",
 faq=[("What is the HS code for makhana from India?","India's codes are 2008 19 21 for popped makhana, 2008 19 22 for flour and powder, and 2008 19 29 for other makhana. Confirm the import code with your customs broker."),("Do I need FDA registration to import makhana into the USA?","The facilities that manufacture, process, pack or hold the food must be registered, and prior notice must be filed before arrival. Importers also have FSVP duties."),("Are fox nuts and lotus seeds the same?","No. Fox nuts, or makhana, come from Euryale ferox, a water lily. Lotus seeds come from another plant.")],
 side=("Export enquiry","Importing makhana?","Send the grade, quantity, packing and destination port. We quote FOB or CIF in writing."),q="Makhana export enquiry",
 related=["guide:makhana-export-grades","makhana-wholesale-buying-guide","guide:fob-vs-cif-india-to-usa"],sources=[PIB,APE,("US FDA, Importing food products into the United States","https://www.fda.gov/food/food-imports-exports/importing-food-products-united-states")],
 info=dict(kind="steps",dark=False,kicker="For importers",title="Import makhana in seven steps",photo="@pouch",steps=[("Write a specification","Size in mm, moisture, limits"),("Approve a sample","Keep a sealed reference"),("Confirm code and duty","With your customs broker"),("Meet food safety rules","USA: FDA and prior notice"),("Settle the label","Name, nutrition, language"),("Plan freight by volume","It fills before it is heavy"),("Agree the terms","Incoterm, documents, lead time")],alt="Seven steps to import makhana from India: specification, sample, code and duty, food safety rules, label, freight by volume, terms."))
for a in M: a['side']=a['side']+(a['q'],)
ARTICLES=M
