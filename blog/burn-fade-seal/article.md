---
title: "Burn, Fade, Seal"
subtitle: "A retention schedule for the internet, before the storage shortage writes one for us"
date: December 1, 2026
---

The internet forgets by incentive. Public web pages decay because nobody is paid to keep them up. Private copies persist because nobody is paid to delete them.

Two studies show both halves. [Pew Research](https://www.pewresearch.org/data-labs/2024/05/17/when-online-content-disappears/) found that 38% of web pages that existed in 2013 no longer loaded in October 2023, and that 54% of Wikipedia pages had at least one dead link among their references. On the private side, a [vendor-commissioned scan](https://www.blocksandfiles.com/file/2026/09/15/ctera-finds-95-of-enterprise-file-data-rarely-used/5296552) of 16 petabytes in 856 corporate file shares, published in September 2026, found that only 9.9% of the stored data was read in any 90-day window, and that 88% of files had not been opened in over a year.

Inside a company, deleting an old folder carries personal risk and almost no reward. The engineer who wipes a stale directory may break a compliance rule or an old script. Leaving one more terabyte on disk looks free beside that risk.

Public websites face the opposite arithmetic. The hosting bill arrives every month, while the value of an old forum accrues to readers decades later. When the sponsor leaves or the domain lapses, the server goes dark and the record goes with it.

Archivists solved a version of this problem for paper with the retention schedule: a rulebook that says how long each class of record stays active, when it changes form and how it ends. I think the internet needs one, with three fates: burn, fade and seal. Each class of data gets its fate from the function that produced it and from whether it can be reproduced, with the odds of a future read as the tiebreaker. Permanent keeping should be paid for once, like an endowment, instead of monthly, like rent.

## The shortage will decide before we do

Hardware scarcity will impose a retention policy before anyone writes one. Since 2024 the build-out of AI data centres has absorbed the factory capacity that makes memory and storage. Organisations that will not choose what to keep will have it chosen for them by lead times.

The crunch began in DRAM, the working memory of computers, as chipmakers moved wafers to HBM ([Wikipedia keeps a running account](https://en.wikipedia.org/wiki/2024%E2%80%93present_global_memory_supply_shortage)). HBM, high-bandwidth memory, is a stack of DRAM dies placed beside an AI accelerator, and Micron says it takes about three times the wafer area per gigabyte of ordinary DRAM. In October 2025 OpenAI signed letters of intent with Samsung and SK Hynix reported at up to 900,000 wafers a month, about 40% of world DRAM output. DRAM prices rose 172% during 2025, and Micron wound down its Crucial consumer brand.

Disks followed. On 12 September 2025 Western Digital raised prices on all its hard drives. Three days later TrendForce reported that lead times for nearline drives, the high-capacity disks that fill cloud data centres, had gone from a few weeks to more than a year ([timeline](https://pcserverandparts.com/news/hard-drive-shortage-2026-what-to-do/)). In January 2026 Seagate said its nearline capacity was fully allocated for the year, and Western Digital said it was pretty much sold out. By July, Seagate said most of its nearline exabytes were allocated into calendar 2028. Morgan Stanley put disk demand growth at 40 to 50% a year against supply growth of 30 to 35%, and the shortage through at least 2028.

The disk makers are not building new factories. They raise capacity per drive with HAMR, heat-assisted magnetic recording, which heats each spot on the platter with a laser before writing it, and they build to order. Buyers without contracts pay the difference: consumer drive prices rose 46% on average in the four months to January 2026, and a recertified 24 TB Exos went from \$299 to \$699 in a year.

When nearline disks cannot be had, cold data spills onto QLC flash, a dense NAND that stores four bits per cell. An August 2026 [price index](https://horizontechnology.com/news/hdd-remains-dominant-storage-technology/) put a 30 TB enterprise QLC SSD at \$18,080 against \$1,216 for a 30 TB disk, about 15 times as much. Tape is taking some of the overflow. LTO tape shipments fell from a record 176.5 exabytes in 2024 to 160.3 in 2025, figures that assume 2.5:1 compression, then [rose 57% year on year](https://www.theregister.com/a/5293813) in the first quarter of 2026. In October [Fujifilm said](https://www.theregister.com/a/5306189) it would spend ¥10 billion to raise LTO output fivefold at its Odawara plant over two years.

New memory fabs take years. SK hynix's first Yongin cleanroom is due in February 2027, Micron's first Idaho wafers in mid-2027, its second Idaho fab in late 2028 and its New York fab in 2030 ([forecast round-up](https://www.buysellram.com/blog/when-will-the-memory-shortage-end/)). How AI demand behaves as they arrive gives three paths to 2029.

| Path | Supply and prices to 2029 | What it does to retention |
| --- | --- | --- |
| Base case: split crunch | NAND eases first. On 19 November 2026 TrendForce [cut its forecast](https://startupfortune.com/a-nand-price-benchmark-fell-8-but-cheaper-ram-and-ssds-arent-here-yet/) for fourth-quarter NAND contract prices from +15–20% to +8–13%, expects falls of up to 5% in Q1 2027 and in every category from Q2, as supply grows 25–30% and Chinese cloud firms cut SSD orders. Its base case for ordinary DRAM has gains narrowing through 2027 and falls from early 2028. Nearline disk stays allocated into 2028. | Firms enforce the tiering they had postponed, buy recertified disks and move cold archives to tape. Archives without supply contracts quietly take in less. |
| Tight tail: long cycle | AI inference takes each new fab as it opens. Micron said in September 2026 that 2027 and 2028 would be much tighter than 2026; SK Group's chairman said in March the shortage would last to about 2030. Memory, flash and disk stay scarce together. | Cloud storage stops getting cheaper per terabyte. Free services put expiry dates on user media. Hyperscalers get a reason to pay for passive archive media. |
| Loose tail: capex hangover | AI spending stalls after about \$489 billion of AI-related bond and loan issuance in 2026 (Goldman's count), just as the 2027–28 fabs open. Flash and DRAM prices fall hard and disk backlogs clear. | Clean-up projects lose their budgets as cheap flash returns. Over-borrowed platforms and AI start-ups fail, and their hosted data is wiped before anyone copies it. |

I expect the base case, with one twist that matters for this essay. Flash eases in 2027, but disk, for which nobody is building factories, stays tight into 2028. The pressure lands on the tier where cold data lives.

All three paths share one rule: scarcity deletes by custody. Hyperscalers hold multi-year supply contracts and keep storing their own exhaust. The Internet Archive holds more than 210 petabytes and adds more than 100 terabytes a day. In May 2026 its founder, Brewster Kahle, [told 404 Media](https://www.404media.co/the-ai-hard-drive-shortage-is-making-it-more-expensive-and-harder-to-archive-the-internet/) that storage cost was "a very real issue costing us time and money" and that the Archive was asking drive makers for help.

Scarcity also deletes when a custodian decides a surviving copy is good enough. During a tape shortage in the 1970s and early 1980s NASA erased and reused about 200,000 tapes ([collectSPACE](https://www.collectspace.com/news/news-071709a.html); [NASA's final report](https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/Apollo_11_TV_Tapes_Report.pdf)). Among them were the 45 tapes holding the raw slow-scan video of the Apollo 11 moonwalk, which staff thought of as data tapes. The broadcast had gone out live and copies of it survived, so in 2009 NASA restored the moonwalk from those copies. The originals were gone.

An older shortage ended differently. In 1229 a scribe short of parchment scraped a tenth-century copy of Archimedes and six other books to make a prayer book ([the Archimedes Palimpsest](https://www.archimedespalimpsest.org/about/history/)). Two of the treatises survive nowhere else. They were read again in the 2000s with multispectral and X-ray imaging, and a conservator at the Walters Art Museum has [suggested](https://www.historyfiles.co.uk/FeaturesEurope/GreeceClassical_Archimedes01.htm) that turning Archimedes into a prayer book may be what saved the parchment from the fires that burned Byzantine libraries. An overwritten disk leaves no ink for a future X-ray.

## What idle data costs

Keeping idle data uses little electricity. The larger costs are in making the hardware, in throwing it away, and in what the shortage forces cold data onto.

Start with power. The [IEA estimates](https://www.iea.org/reports/energy-and-ai/energy-demand-from-ai) that data centres used about 415 TWh in 2024, roughly 1.5% of world electricity, and projects 945 TWh by 2030. Servers take about 60% of that and storage systems about 5%. By my arithmetic, 5% of 415 TWh is about 21 TWh a year: an average draw of 2.4 GW, or 0.075% of the world's electricity. At the 2024 world average of [473 grams of CO₂ per kWh](https://ember-energy.org/chapter/global-electricity-trends-3/), that is about 10 million tonnes of CO₂ a year.

Each new drive lowers the figure per byte. Seagate rates its 30 TB Exos at 0.35 W per terabyte, against 0.59 W for a typical 16 TB drive ([white paper](https://www.seagate.com/content/dam/seagate/assets/resources/enterprise/white-paper/mozaic-long-form-pdf-whitepaper-en-gb.pdf)). By my arithmetic, an exabyte of the newer drives draws about 350 kW at the spindles.

This is why the UK's advice in August 2025, to delete old emails and pictures to save water during a drought, drew ridicule: [one estimate](https://www.techrepublic.com/article/news-uk-delete-emails-water-conservation/) put a stored email at about a thousandth of a millilitre of water a month. Asking people to triage family photos pulls the smallest lever in the system.

The 5% leaves things out. Cooling sits in another column of the IEA's breakdown. The compute spent on idle data (backup sweeps, malware scans, search indexing, and now the indexes built so AI assistants can search old files) runs on servers. Replication multiplies every byte as well: cloud systems keep extra copies or parity across racks and regions, so each kept terabyte occupies more than a terabyte of disk, plus whatever the backups hold.

Making the hardware is the other bill. [Tannu and Nair](https://arxiv.org/abs/2207.10793) estimated that manufacturing storage devices emitted about 20 million tonnes of CO₂ in 2021, about twice my estimate for running storage. They put flash at about 160 kg CO₂e per terabyte and disk at about 20, using consumer drives made in 2017. A [flash vendor's comparison](https://blog.purestorage.com/perspectives/how-do-the-embodied-carbon-dioxide-equivalents-of-flash-compare-to-hdds-part-1) of 2021 enterprise drives gives about 2.5 kg per terabyte for an SSD and 1.3 for a 20 TB disk. Published figures for flash therefore run from about 2.5 to 160 kg per terabyte, and they agree only on direction: per terabyte, flash costs two to eight times as much carbon to make as disk.

3D NAND adds a cost that CO₂ figures hide. The [deep etch](https://www.techinsights.com/ja/node/60356) through its stacked layers uses fluorinated gases thousands of times more potent than CO₂, and [emissions per wafer rise](https://www.cmu.edu/nanotechnology-forum/Forum_17/Presentation/KOREA/27.%20Sung-il%20Cho.pdf) with the depth of the holes. So the shortage pushes cold data from the medium that is cheapest to make onto the one that is dearest, at about fifteen times the price.

Retirement wastes the rest. The Circular Drive Initiative [estimates](https://www.pcgamer.com/millions-of-perfectly-fine-hdds-are-shredded-each-year-because-of-zero-risk-security-policies-spoiler-alert-theres-still-a-risk-of-stolen-data-from-just-a-3mm-scrap/) that about 90% of retired data-centre drives are shredded, and Microsoft alone [has shredded about two million a year](https://www.tomshardware.com/pc-components/hdds/microsoft-uses-robots-to-disassemble-and-recycle-hdds-company-typically-shreds-two-million-hard-drives-per-year). Shredding destroys working drives along with the [rare-earth magnets](https://www.techspot.com/news/104719-microsoft-gets-smart-about-hdd-recycling-robots-extract.html) inside them.

Deleting, by contrast, is almost free in physics. Landauer's principle sets the minimum energy to erase one bit at $kT \ln 2$. By my arithmetic that is about 23 joules for a zettabyte at room temperature, the energy in 1.4 milligrams of sugar. The cost of forgetting is in the deciding.

I use "garbage data" narrowly in this essay: a copy whose source and recipe both still exist, and which nobody would pay to regenerate. Caches, stale mirrors and builds that can be rebuilt qualify. Everything else needs an appraisal before anyone deletes it.

## Gems in the pile

A rule that treats low traffic or an old timestamp as waste would have destroyed each of the following. Each one teaches a rule the schedule has to keep.

**The UTZOO tapes.** From February 1981 to June 1991, Henry Spencer, who ran the computers of the University of Toronto's zoology department, copied Usenet onto 141 nine-track tapes, most holding about 120 MB ([Salon, 2002](https://www.salon.com/2002/01/08/saving_usenet/)). The roughly 2.1 million posts were read back around 2001 and became the oldest layer of the Google Groups archive ([Vice](https://www.vice.com/en/article/usenet-archive-utzoo-online)). By my arithmetic the whole decade is about 17 GB; it fits on a cheap USB stick. *Rule:* byte weight should gate deletion. Plain text written by people is the cheapest thing on any disk.

**RefractiveIndex.INFO.** Mikhail Polyanskiy has kept this database of optical constants [since 2008](https://refractiveindex.info/about), compiling refractive indices from papers, datasheets and handbooks into a library of plain YAML text files; the curation is [mostly by hand](https://www.nature.com/articles/s41597-023-02898-2). A storage audit would see a small folder that rarely changes. *Rule:* what cannot be regenerated is the curation, not the bytes.

**Tianya, Tieba and the vanishing Chinese web.** Tianya (天涯社区), founded in 1999, went dark on 1 April 2023 over unpaid data-centre fees owed to China Telecom. A livestream fundraiser led by its former executive editor aimed for 3 million yuan and [raised about 200,000](https://www.36kr.com/p/3837467816298752). It [came back on 1 June 2026](https://www.thepaper.cn/newsDetail_forward_33278860), at a new domain, after an arbitration ruling in Hainan let it move its data. On 13 May 2019 every Baidu Tieba post from before 2017 [became unreachable](https://www.huxiu.com/article/299817.html); Baidu called it system maintenance. In May 2024 the blogger He Jiayan showed that searches for Chinese web content from before 2005 return almost nothing, and [his essay was itself censored](https://chinamediaproject.org/?p=59516) ([translation](https://chinadigitaltimes.net/2024/06/translation-he-jiayan-on-the-accelerating-collapse-of-the-chinese-internet/)). Three forces appear here: unpaid bills, a platform's own housekeeping, and censorship. *Rule:* custody fails before media do. Independent copies made while the host is alive defeat all three forces, which is the only defence a schedule can offer against the third.

**The long tail of YouTube.** A random sample by Ethan Zuckerman's group estimated [14.8 billion YouTube videos](https://www.techspot.com/news/106791-youtube-numbers-uncovering-youtube-ghost-town-billions-unwatched.html) by mid-2024, with a median of 41 views and about 4% never watched. After the Chelyabinsk meteor of 15 February 2013, Jorge Zuluaga and Ignacio Ferrin [reconstructed its orbit](https://arxiv.org/abs/1302.5377) within a week from dashcam and security-camera clips that ordinary people had posted. The cameras were recording for other reasons. *Rule:* view counts measure attention now, not evidence later, and a camera pointed at the world is an instrument whether or not anyone meant it to be.

**Old Weather.** By 2012, 16,400 volunteers had transcribed more than a million pages of naval logbooks from 302 ships, yielding 1.6 million weather observations that [at least five climate reanalyses](https://en.wikipedia.org/wiki/Old_Weather) now use. The logs were written to navigate ships. *Rule:* an operational record that looks outward at the world becomes a scientific observation once its operation is over.

**wordfreq.** In September 2024 Robyn Speer [froze her word-frequency dataset](https://github.com/rspeer/wordfreq/blob/master/SUNSET.md) at 2021, writing that generative AI had polluted the data and that nobody has reliable information about how humans used language after 2021. *Rule:* a baseline taken before contamination cannot be taken again. Snapshots of human text from before the language models are a closed series.

## What a machine can learn from the dull shelves

Some of the dullest shelves hold unusually clean signal for machine learning, if the model is told whose voice it is reading. Two that look like pure exhaust make the case: the county gazetteers of imperial China and the paper trail of parliamentary obstruction.

County gazetteers (县志) belong to the larger tradition of local gazetteers (地方志): official books recording a place's borders, administrative history, taxes, products, disasters, officials and notable people. About 8,000 titles survive from the tenth to the twentieth century, covering nearly every populated region of historical China, and their layout is so regular that the Max Planck project [LoGaRT](https://www.mpiwg-berlin.mpg.de/research/projects/logart-local-gazetteers-research-tools) treats them as one database. In 1972 the meteorologist Chu Kochen (竺可桢) divided five thousand years of Chinese climate evidence into four periods and [named 1400 to 1900 the gazetteer period](https://www.sciengine.com/doi/pdf/891f30e1219b4e46b55c54673f11cb33) (方志时期), because most regions then had gazetteers written locally and revised from time to time. Climate historians have since built atlases of drought and flood from them: one in 1981 reaching back to 1470, and [one in 2024](https://www.thepaper.cn/newsDetail_forward_27022199) by Yang Yuda at Fudan reaching back a thousand years, from more than 120,000 records and 433 maps. In 2026 Shanghai's gazetteer office described a shift [“从人读志向AI读志”](https://m.thepaper.cn/detail/33261649), from people reading gazetteers to AI reading them.

A model gains three things here. The first is a long, place-tagged series of disasters, harvests, prices and locusts, centuries before instruments, on which models linking climate shocks to food and unrest can be trained and tested. The second is entity resolution across time: the administrative-history sections (沿革) record how places were renamed, merged and redrawn, which is what a model needs to put an eighteenth-century county on a modern map. The third is the one I find most interesting. Because gazetteers were recompiled every few decades, the differences between editions show what each generation of compilers carried forward and what it dropped. That is a five-hundred-year record of a retention schedule in action, and a model trained on those differences learns appraisal.

The biases are built in. Magistrates and local gentry compiled gazetteers for their superiors and for local prestige, so a flood could be enlarged to win tax relief and unrest could be shrunk. Women appear mostly as chaste widows in the biography sections. Later editions copy earlier ones, so one report can be counted several times. That last bias argues for careful deduplication in training and against deleting any edition: the repeats are noise for counting and signal for appraisal.

Obstruction records, filibusters in English and 拉布 in Chinese, look even more like exhaust. On 23 September 2015 the Italian senator Roberto Calderoli [filed 82,730,460 amendments](https://www.thelocal.com/20150923/82-million-amendments-stall-renzis-reform) to a constitutional reform, generated by software that varied punctuation and single letters; printing them would have taken 412 tonnes of paper. On 29 September the Senate president, Pietro Grasso, [ruled more than 70 million inadmissible](https://www.adnkronos.com/italys-senate-speaker-says-over-70-million-amendments-to-key-reform-bill-inadmissible_2tv4BwTdZOfF0cBQjwuAh9), so as not to set a precedent that would let parliament be blocked indefinitely. Human-written floods are smaller: the French opposition filed about 41,000 amendments to the pension bill in 2020, against a Fifth Republic record of [137,449](https://www.europe1.fr/node/156193) on the 2006 privatisation of GDF. On 12 and 13 June 1935 Huey Long [held the US Senate floor](https://www.senate.gov/about/powers-procedures/filibusters-cloture/huey-long-filibusters.htm) for 15 hours and 30 minutes and, when he ran out of material, read his recipes for fried oysters and potlikker into the Congressional Record. A 2022 [historical marker](https://wgpfoundation.org/historic-markers/potlikker) in Haynesville, Louisiana, now cites that speech.

A model gains different things from each layer. Calderoli's amendments are machine-made near-duplicates from 2015, years before language models, and a sample of them is a labelled set for detectors of generated floods in comment systems and petitions. Keep the generator and a sample; burn the 82 million. Rulings like Grasso's are rarer and worth more: an institution writing down where procedure ends and abuse begins, which is exactly the judgement a model asked to police bad-faith participation must learn. The human-written floods map fault lines, because the articles that draw the most amendments are the ones a coalition cannot agree on. And a speech like Long's records what a speaker reads when he has nothing left to say, which is how a recipe became heritage.

Trained on naively, these records mislead. Volume is not importance, minority factions and procedural edge cases are over-represented, and machine variants swamp every count. The fix is the same as for the gazetteers: know which copy is the original, and keep the decisions about the copies.

## The schedule

Every stored thing gets one of three fates, chosen by the function that produced it and by whether it can be reproduced. To **burn** is to delete, or to destroy the key of an encrypted copy. To **fade** is to keep summaries, sketches and samples, and drop the rows on a stated schedule. To **seal** is to encrypt, write once to media that hold data without power, and keep the keys on a small powered system.

Three questions sort any dataset:

1. Is it a copy or derivative whose source and recipe both still exist? Then burn it, unless it is read so often that regenerating would cost more than keeping it; then keep it live as a cache until the reads stop.
2. If it is an original, does it record the system's own state, or the world and the people in it? A system's own state fades on a stated schedule.
3. A record of the world or of people is sealed, with a live copy kept while people still read it. Camera footage is sealed only if its owner published it, and personal data opens after 72 years.

![How the schedule assigns a fate: the three questions above, drawn as a decision flow. My diagram.](fig-schedule.svg)

The first question needs only provenance. The second needs someone who knows which way the data points.

Fade applies only to a machine's record of itself: processor load, latency, error counts, request rates. Anything that points outward, at the world or at people (cameras, logbooks, field sensors, posts), is never faded. It is sealed whole or burned whole. The test is which way the sensor points. Old Weather's logbooks and the Chelyabinsk dashcams both pointed outward, which is why they were worth keeping whole.

| Class of data | Fate | What "deleted" means | Border dispute |
| --- | --- | --- | --- |
| Caches, transcodes and CDN (content delivery network) copies | Burn | Evicted | Popular items stay live while reads justify the space |
| Backups beyond the policy count | Burn | Snapshot overwritten or its key destroyed | The oldest snapshot may be the last clean copy before silent corruption |
| Build artifacts | Burn | Binaries and packages removed | Rebuilding fails once compilers or libraries vanish |
| System telemetry (CPU, latency, request counts) | Fade | Raw rows dropped after aggregation | Metrics from an outage become evidence in an inquiry |
| Application logs | Fade | Rows dropped after aggregation | A routine log can record an outside event |
| Security logs and logs under legal hold | Seal for the legal term | Key destroyed when the term ends | Retention terms differ by jurisdiction |
| AI outputs | Burn most; seal acted-on outputs and a random sample | Output deleted; prompt, model ID and date kept | Replay is unreliable; advice people acted on is testimony |
| Raw instrument and survey data | Seal | Nothing deleted unless corrupt | Points outward, so downsampling erases future findings |
| Outward-facing camera footage | Burn unpublished; seal published | Overwritten on its normal cycle | Private cameras film bystanders who did not consent |
| Posts, forums, mail and diaries | Seal; 72-year embargo if private | Key destroyed if the owner chooses burn | Ordinary private writing becomes social history |
| Public records and court evidence | Seal | Kept permanently | Redaction orders clash with write-once media |
| Accounts of people who have died | Seal under the 72-year embargo | Key destroyed only on the owner's prior instruction | Families may want erasure; historians want the record |

Classifying file by file fails at this scale. The US National Archives keeps [about 3%](https://www.archives.gov/records-mgmt/faqs/records-mgmt/faqs/scheduling-appraisal) of federal records permanently, and since 2013 its [Capstone approach](https://www.archives.gov/records-mgmt/bulletins/2013/2013-02.html) has scheduled email by the role of the account holder instead of message by message; a [2023 bulletin](https://www.archives.gov/records-mgmt/bulletins/2023/2023-02) extended it to other electronic messages. Engineers can do the same by tagging buckets, tables and queues with the function that writes into them. Access probability is only a tiebreaker, for derivatives, and the cost of regenerating must include the risk that the recipe will not run next year.

Particle physics shows that an institution can decide in advance what to throw away. The ATLAS detector at CERN sees about 40 million collisions a second and [records about 1,000](https://www.sciencefocus.com/science/cerns-trigger-system-how-the-lhc-copes-with-a-constant-flood-of-data/), one in 40,000 by my arithmetic. Even so, CERN [passed one exabyte](https://home.cern/?p=10631) of stored LHC data in 2025, most of it on tape that is [continuously migrated](https://home.cern/science/computing/storage) to denser cartridges.

Database research has tools for the fade tier. Martin Kersten's "[Big Data Space Fungus](https://core.ac.uk/download/326905588.pdf)" won the [Wildest Idea award](https://www.monetdb.org/blogs/data-rotting/) at CIDR 2015 for proposing that databases let old rows rot. With Lefteris Sidirourgos he later [measured what that forgetting costs](https://ir.cwi.nl/pub/29587) in query answers, and a [VLDB 2025 tutorial](https://vldb.org/pvldb/volumes/18/paper/New%20Trends%20in%20Data%20Forgetting%20for%20Sustainable%20Data%20Management) calls data forgetting a newly born field. Operations teams already run the simple versions: round-robin databases such as RRDtool, which merge old readings into coarser averages in fixed space, and streaming sketches, which keep counts and frequencies while discarding the events.

The seal tier departs from the best-known proposal for forgetting. In *Delete* (2009), Viktor Mayer-Schönberger argued for expiry dates on personal data. An expiry date destroys history to protect the living. An embargo protects the living by locking records for decades, then opens them as history.

The hard work is at four borders.

**The log that becomes evidence.** Most application logs record a machine's health and fade. Security logs, and logs placed under legal hold for litigation or audit, record outside events and actions. They are sealed for their legal term.

**The AI output.** Re-running a model rarely reproduces the same text, and models are retired, so regeneration is not a safe assumption. The schedule seals any output shown to a person who acted on it, in medicine, law, finance and the like, plus a small random sample of everything, as a record of what machines said in this era. The rest burns, leaving the prompt, the model identifier and the date.

**The camera.** Dashcams and doorbell cameras point outward, but they film bystanders who never agreed to an archive. Unpublished footage burns on its normal cycle. Footage the owner chose to publish, like the Chelyabinsk clips, is sealed.

**Which copy is the original.** Burning copies is safe only after the schedule names the source. NASA erased the 45 raw slow-scan tapes, and the moonwalk survives only in broadcast copies of lower quality. Every pipeline must mark the original before any copy is cleared for deletion.

## What zero power buys and what it does not

Zero-power storage means zero watts at rest, and nothing more. A glass plate or a tape cartridge on a shelf draws no electricity. The building, robots, drives and indexes around the shelf draw power every hour.

Tape is the only passive archive medium working at industrial scale today. LTO shipped 160.3 exabytes in 2025 at the assumed 2.5:1 compression, about 64 exabytes native by my arithmetic. Seagate alone shipped [165 exabytes](https://pcserverandparts.com/news/hard-drive-shortage-2026-what-to-do/) to data centres in the single quarter that ended in December 2025.

Glass and ceramic are early. In February 2026 Microsoft's Project Silica [reported in Nature](https://www.microsoft.com/en-us/research/blog/project-silicas-advances-in-glass-storage-technology/) on writing 4.8 terabytes into a 120 mm square plate of fused silica, 2 mm thick, in 301 layers. A femtosecond laser, whose pulses last millionths of a billionth of a second, writes at 25.6 megabits per second per beam, and a microscope with a machine-learning decoder reads the plate back. The team projects a life of more than 10,000 years, and the method also works in ordinary borosilicate glass, the kind in oven doors, at 2.02 terabytes a plate. In March 2026 the team [told a Library of Congress meeting](https://www.digitalpreservation.gov/meetings/DSA2026/0124_Silica-2026-03-09-Library-of-Congress-sharing.pdf) that the research phase was complete, with commercialisation, in David Rosenthal's summary, "gated only by the laser". Cerabyte's ceramic-on-glass [pilot](https://www.blocksandfiles.com/data-management/2025/07/02/cerabyte-promises-fast-dense-low-cost-tape-alternative-by-2030/1595617) targets 1 petabyte a rack, 100 megabytes per second and 90 seconds to the first byte.

Rosenthal, who has worked on digital preservation at Stanford's libraries since 1998, argues that durable media solve the wrong line item ([Archival Storage, 2025](https://blog.dshr.org/2025/03/archival-storage.html)). Media are a small share of an archive's lifetime cost. Drives, robots, buildings, power and staff dominate, and data is migrated for economic reasons long before the media wear out. Archival media are also a small market: in his 2021 table, LTO tape earned \$0.51 billion against \$28.0 billion for disk, about 1.8% by my arithmetic. He [expects Silica to fail](https://blog.dshr.org/2026/07/microsofts-project-silica.html) in the market.

His arithmetic held while nearline disk was cheap and easy to buy. The shortage gives passive write-once media a cost argument and a supply argument at the same time, with disk tight through at least 2028, and the tape side is already responding with Fujifilm's fivefold expansion. I do not expect glass to win this decade. I do expect the shortage to decide whether Silica's laser finds its first large customer.

The limits are firm. Zero watts at rest is not zero cost of ownership, since the buildings, staff and index servers remain. Reads take minutes to hours, which rules out anything interactive. And an archive must keep compatible readers working for decades, or pay to migrate before the last drive dies.

## Sealed plates, mortal keys

Separating write-once storage from erasable keys turns deletion into key destruction. The archive encrypts each record with its own key and writes the ciphertext once. Removing the record later means deleting its key.

Cryptographers proposed this long ago. In 1996 Dan Boneh and Richard Lipton described [a revocable backup system](https://crypto.stanford.edu/~dabo/abstracts/backups.html) that erases a file from every backup tape without touching the tapes, by forgetting the key it was encrypted with. Radia Perlman's Ephemerizer (2005) and the University of Washington's [Vanish](https://vanish.cs.washington.edu/) (2009) attached expiry times to keys.

Glass cannot honour a deletion request; a key store can, at once. Keys are bytes, not gigabytes, so the key store for an enormous archive fits on a few small, powered, replicated servers.

That split lets personal data follow the census. The US census has [sealed individual returns for 72 years](https://www.census.gov/about/history/census-records-family-history/census-records/72-year-rule.html) under a 1952 agreement written into law in 1978; the 1950 returns opened in April 2022. In this schedule, sealed personal records open after 72 years by default. While alive, the owner can still choose burn, which destroys the key.

An embargo beats an expiry date because time lowers the harm to people while it raises the value to history. Carl Öhman and David Watson [estimated](https://doi.org/10.1177/2053951719842540) that at least 1.4 billion Facebook users will die before 2100 even if the site gains no users after 2018; on that assumption the dead could outnumber the living there by about 2070. Their accounts are the social history of this period, and the passage of decades protects the people in them.

The design fails in four plain ways. Ciphers age, and write-once ciphertext cannot be re-encrypted in place, so a copy taken today can be attacked again in 2060 with better machines and better mathematics. Whether destroying a key counts as erasure under laws such as Europe's GDPR, while the ciphertext survives, is not settled: engineers treat it as erasure, and [some lawyers argue](https://verraes.net/2019/05/eventsourcing-patterns-throw-away-the-key/) that encrypted personal data is still personal data. Lose the key store and ten thousand years of glass becomes ten thousand years of noise. And the key store is a live, powered system that must be secured and funded for the whole 72 years, which ends any idea of an archive that runs itself.

Two measures soften these failures. Threshold schemes split each key among independent institutions, so that, say, three of five custodians must cooperate to release it and no single failure loses it. And archives should choose ciphers with wide margins, on the assumption that every plate will be attacked for decades.

## Who pays

Storage that holds public history is paid like rent: monthly, by whoever holds the account, and it stops when the payer runs out of money or interest. Tianya went dark over an unpaid data-centre bill. Tieba hid all its posts from before 2017 behind one maintenance notice.

Sealed media change the shape of the bill. Writing once to tape or glass puts most of the cost at ingest, instead of spreading it over decades of powered disk. That shape matches an endowment: a sum paid up front whose returns cover the upkeep.

I propose a one-off levy per terabyte of sealed material, paid by the platform at upload, to fund the write, the key store and the migration of readers. Today the Internet Archive adds more than 100 terabytes a day and asks drive makers for help when prices spike. A levy would take public memory off emergency appeals.

Prepayment still fails if a bankrupt platform locks its servers. A companion rule should transfer a failed platform's sealed media and key store to a public archive, the way a bankrupt firm's books pass to a trustee who manages them for the creditors and the court. Tianya's posts survived because an arbitration ruling let them be moved; the rule would make that outcome the default instead of the lucky case.

Scheduling by function makes the levy auditable. Nobody can inspect billions of files to compute a fee. An auditor can inspect service boundaries, confirm which functions feed the seal buckets, and meter the terabytes going in.

## Where this could be wrong

Five things could break this schedule before it changes how anyone stores data.

**A glut.** TrendForce expects NAND contract prices to fall in every category from the second quarter of 2027, and ordinary DRAM from early 2028. If AI spending cools as well, cheap storage returns, the motive to prune disappears, and stale copies stay on powered disks for another decade.

**Regeneration costs move.** If compute becomes cheap enough, burn will swallow records that belonged in seal. If retired models and broken dependencies stop recipes from running, burning derivatives becomes silent loss.

**Function labels miss testimony.** An ordinary support chat or dispatch queue can record a disaster as it happens, and burn on schedule before anyone notices what it held.

**Regulators reject key destruction as erasure.** If courts rule that keeping ciphertext breaches deletion law, sealed plates become liabilities, and platforms will burn early to avoid fines.

**The selection encodes today's blind spots.** Archival appraisal has always reflected the people who wrote the rules, and an archive that keeps 3% of its records is always asked whose 3% it kept. This schedule protects outward-facing observations and human text from before 2021. It will still burn some exhaust that a future historian would have prized, the way gazetteer compilers dropped things we would now like back.

None of this requires waiting for laser-written glass or a new law. The smallest step an engineering team can take is to label every storage bucket with its fate and a date: a burn bucket gets a deletion timer, a fade bucket a roll-up window, and a seal bucket a custodian and a year when it opens or is reviewed. Naming the fate when the bucket is created leaves the decision with the people who still know what the data is.

## Code

- [retention_arithmetic.py](files/code/retention_arithmetic.py) reproduces every figure marked as my arithmetic: the electricity and CO₂ of stored data, the power of an exabyte of 30 TB drives, the price of flash against disk, the Landauer bound, the size of the UTZOO tapes, and the tape and revenue ratios.

## Further reading

Every figure above links to the page it came from; I checked each against that page on 1 December 2026.

- Pew Research Center, [When Online Content Disappears](https://www.pewresearch.org/data-labs/2024/05/17/when-online-content-disappears/), May 2024
- David S. H. Rosenthal, [Archival Storage](https://blog.dshr.org/2025/03/archival-storage.html), 2025, and [Microsoft's Project Silica](https://blog.dshr.org/2026/07/microsofts-project-silica.html), 2026
- Swamit Tannu and Prashant Nair, [The Dirty Secret of SSDs: Embodied Carbon](https://arxiv.org/abs/2207.10793), 2022
- Martin Kersten, [Big Data Space Fungus](https://core.ac.uk/download/326905588.pdf), CIDR 2015, and with Lefteris Sidirourgos, [A Database System with Amnesia](https://ir.cwi.nl/pub/29587), CIDR 2017
- Ramon Rico, Arno Siebes and Yannis Velegrakis, [New Trends in Data Forgetting for Sustainable Data Management](https://vldb.org/pvldb/volumes/18/paper/New%20Trends%20in%20Data%20Forgetting%20for%20Sustainable%20Data%20Management), VLDB 2025
- Dan Boneh and Richard Lipton, [A Revocable Backup System](https://crypto.stanford.edu/~dabo/abstracts/backups.html), USENIX Security 1996
- US National Archives, [Bulletin 2013-02: the Capstone approach](https://www.archives.gov/records-mgmt/bulletins/2013/2013-02.html)
- Max Planck Institute for the History of Science, [LoGaRT: Local Gazetteers Research Tools](https://www.mpiwg-berlin.mpg.de/research/projects/logart-local-gazetteers-research-tools)
- 竺可桢, [《中国近五千年来气候变迁的初步研究》](https://www.sciengine.com/doi/pdf/891f30e1219b4e46b55c54673f11cb33), 1972
- 何加盐, 《中文互联网正在加速崩塌》, 2024, [translated by China Digital Times](https://chinadigitaltimes.net/2024/06/translation-he-jiayan-on-the-accelerating-collapse-of-the-chinese-internet/)
- Ethan Zuckerman, [How big is YouTube?](https://ethanzuckerman.com/2023/12/22/how-big-is-youtube/), 2023
- Robyn Speer, [Why wordfreq will not be updated](https://github.com/rspeer/wordfreq/blob/master/SUNSET.md), 2024
