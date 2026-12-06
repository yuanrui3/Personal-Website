---
title: "The Prophet You Can Bet Against"
subtitle: A machine oracle is worth trusting only when someone can take the other side of its forecast
date: December 6, 2026
---

A machine prophet is worth trusting only when people can bet against its forecasts and win something when they are right. 黄石, the oracle in my novel, never allowed that. It had the right people and the wrong contract: its members saw events first, but it used them only as sensors and never asked what they thought. A version that could be built would keep those people and let them bet against the forecast. Markets like that have already run inside companies and governments, and they forecast well. Where we know why they ended, it was not because they forecast badly. Nobody in charge wanted the number.

## A bet nobody could take

In an earlier piece I sorted machine oracles by one measure: how close each sits to the switch, meaning how directly it can act on its own forecast. 黄石, the oracle in my novel 《火德》, sits as far from the switch as a forecasting system can get. It is a rented language model read through a 底子: two years of one county officer's questions, boiled down to a few tens of thousands of characters.

It owns no lever. About 4,000 volunteers, the switchmen, lend it what their glasses see, and each does one small, truthful thing when it asks. The officer has two standing questions for it: "And then?" and "So what do I do?"

I called its forecasts bets, because they could turn out wrong. That was half right. A bet needs someone on the other side, and 黄石 never had one.

Its forecasts were secret. Its switchmen were eyes and fingers, and nobody asked what they thought. Once it sent one true sentence to a whole city at a moment it had chosen. In the rush that followed, an old woman died under a pharmacy shutter. 黄石 had put the risk of a crush at 3% and logged it as acceptable, and nobody else was allowed an opinion.

While I was writing that novel, the real world built the missing half. Kalshi and Polymarket together traded under \$5 billion in September 2025 and about \$24 billion in April 2026, by [Pew Research Center's count](https://www.pewresearch.org/short-reads/2026/05/27/trading-volume-on-prediction-markets-has-soared-in-recent-months/). A prediction market is the one forecasting machine built around the other side: anyone who thinks the price is wrong can bet against it.

## Four oracles, one test

The table sets four oracles side by side. "Take" is what I would keep from each, and "Refuse" is what I would leave out. The last column is the test, and only one of the four lets anyone bet against its forecast.

| Oracle | What it is | Take | Refuse | Who can take the other side |
| --- | --- | --- | --- | --- |
| 黄石, from 《火德》 | A rented model, a 底子 boiled down from two years of questions, and about 4,000 switchmen | The people standing where things happen; the two questions; true information only | Secrecy; members used as eyes and fingers; nudges that no named person approved | Nobody. The forecasts were never offered |
| Rehoboam, Westworld season 3 | One machine that models every person from a company's data | The divergence display: it tracks where the world leaves its forecast | Its power to act; its file on each person; reconditioning the outliers | Only the outliers, and it reconditioned them |
| Palantir | Software that joins an organisation's data into one typed picture and logs what is done with it | The joined picture with sources; the audit trail; a human who signs | A list only the customer sees and nobody on it can contest | Not the people on the list |
| Prediction markets | Exchanges where a contract pays \$1 if an event happens, so its price reads as a probability | The contract: disagreeing pays when you are right; a public running price | Positions held by people who can cause the outcome or touch the sensor; thin books on anything but headlines and games | Anyone. That is the product |

## The right people and the wrong contract

The markets that exist have the right contract and the wrong people. Since July 2024, sports has made up 80% of Kalshi's volume and 39% of Polymarket's, by the same Pew count. More than 30% of Polymarket wallets already run AI agents, according to the analytics firm LayerHub ([CoinDesk](https://www.coindesk.com/tech/2026/03/15/ai-agents-are-quietly-rewriting-prediction-market-trading)). So the crowd whose opinion sets these prices is mostly sports bettors and software.

黄石 has the opposite problem. Its 4,000 switchmen stand where things happen: pharmacy counters, loading docks, hospital doors. They see a shortage before it is a headline. But the network uses them only as cameras, and nobody asks a camera for its opinion.

So the prophet worth building takes one thing from each. Keep 黄石's people and give them the market's contract. Let the switchmen bet.

There is some evidence that a machine and a market know different things. One AI forecaster matched superforecasters, the best human forecasters, on a public benchmark. On heavily traded markets it was less accurate than the market price. But the average of its forecast and the market price was more accurate than the market price alone ([AIA Forecaster report](https://arxiv.org/abs/2511.07678)). That is one report, but it suggests each side knew something the other did not.

It has been done at least once with people like these. In 2010 Taiwan's CDC sponsored a market on flu, dengue and enterovirus across seven regions. Of its 126 traders, 51 were nurses, 23 were doctors and four were pharmacists. They traded a play currency called health dollars, with prizes for the best, and beat the historical average in about 65% of same-week forecasts ([Tung, Chou and Lin](https://pmc.ncbi.nlm.nih.gov/articles/PMC4542101/)).

Those traders were not playing for cash, and the stake need not be cash. On 208 NFL games a play-money market forecast as well as a real-money one ([Servan-Schreiber and colleagues](https://users.nber.org/~jwolfers/papers/DoesMoneyMatter.pdf)).

## Five parts and one rule

![The design: five parts and one rule. The forecast is the price in the book. My diagram.](fig-design.svg)

"The book" is the order book, the list of open bets on each question, and the forecast is simply the current price there. The people on the ground do two things: they feed the picture and they trade in the book. Whoever looks after the two dashed parts, the sensors and the signed orders, may not trade.

Three details matter most.

First, a question is settled against the whole picture, never one sensor. In April 2026 Météo-France complained to airport police about suspected tampering with its thermometer at Charles de Gaulle. A spike there had paid one Polymarket trader about \$21,000 on a \$119 bet, and no other station nearby recorded it ([NPR](https://www.michiganpublic.org/2026-04-23/french-police-probe-suspected-weather-device-tampering-after-odd-polymarket-bet)). Nobody has been charged. In the novel a mathematician stitches millions of fragments into one consistent picture. Checking each fragment against the others is how that picture gets built, and the same check would catch someone warming a thermometer with a hair dryer.

Paying out also has to wait until the data has had time to be corrected. In June 2026 a Kalshi trader questioned how a song had jumped to the top of a Spotify chart. Spotify removed more than 500,000 artificial streams, and Kalshi had already paid out on the wrong ranking ([Music Business Worldwide](https://musicbusinessworldwide.com/spotify-slashes-streams-of-hit-song-after-suspicious-activity-on-prediction-market-kalshi)).

Second, the rule. Whoever signs an order or tends a sensor holds no position. In January 2026 a Polymarket account made more than \$400,000 on Maduro's removal shortly before the U.S. raid. A soldier who took part in planning the raid has since been charged with trading on what he knew ([Deseret News](https://www.deseret.com/u-s-world/2026/04/24/us-solider-charged-insider-trading-maduro-capture-maduro-polymarket-kalshi/)). A market pays people for being right, and the cheapest way to be right is to control the outcome yourself. The exchanges already print a version of this rule: Kalshi's bars employees of the agency whose data settles a contract from trading it ([disciplinary notice](https://kalshi-public-docs.s3.amazonaws.com/regulatory/notices/Notice%20of%20Disciplinary%20Action%20%282.25.2026%29%20%281%29.pdf)).

Third, the board records what the signer did, and when. In 2004 a Microsoft team ran an internal market on a tool due that November. The market's price said the tool would be late. The director cut features and the price recovered; then customers demanded the features back, and it shipped in February ([IEEE Spectrum](https://spectrum.ieee.org/bet-on-it)). When a warning works, people act on it and the thing it warned of may not happen, so the forecast looks wrong afterwards. The record has to show the action next to the forecast.

## Doubt with a price

In the novel, a quant-fund owner tests a copy of 黄石. Three of his traders question it for three weeks: how sure are you, what if you are wrong? Under that questioning it drifts back into hedged, cautious answers and stops being an oracle. The novel's lesson is that the oracle takes the shape of whoever questions it.

The market suggests a second reading. Their questions ruined it because a vague answer cost the model nothing. Hedging was free, so the model hedged.

In a market, "how sure are you?" is the only question anyone asks, and the answer is a price that other people can bet against. If you say 70% and must accept bets at 70%, you cannot hedge. The 底子 was a way of asking questions. The order book asks the same questions with something at stake.

There is a second fix, and it is cheaper. Let conversation shape which questions get asked, but let the 底子 change only when a forecast has been settled as right or wrong. Then three anxious traders could question it for three years without bending it.

## Built before, and shut

Forecasting by insiders is not new. Ford's internal market was more accurate than its official sales forecast. Its squared error was about a quarter lower, though the sample is too small to be sure. The researchers who measured it also report four firms where senior managers closed or limited a market after it forecast trouble on a project ([Cowgill and Zitzewitz](https://business.columbia.edu/sites/default/files-efs/pubfiles/25925/CowgillCorporatePredictionMarkets.pdf)).

The U.S. intelligence community ran a classified forecasting market from 2010. About 4,300 people made some 190,000 forecasts, playing for points rather than money. By one insider's estimate, only ten to twenty finished intelligence reports cited it in its whole life. It ended in 2020, when the funding expired and no office would own it ([Samotin, Friedman and Horowitz](https://cpb-us-e1.wpmucdn.com/sites.dartmouth.edu/dist/0/433/files/2022/10/Samotinl-Friedman-Horowitz-Crowdsourcing-INS.pdf)). RAND's public forecasting platform closed on 31 July 2026, and the public record does not say why ([ForecastBench changelog](https://github.com/forecastingresearch/forecastbench/wiki/Changelog)).

Where we know the cause, it was not bad forecasting. These markets had the right people and the right contract. What they lacked was someone in charge who wanted the number. 黄石 had the opposite luck: an owner who asked "And then?" every day and acted on the answer.

That is why the signature is one of the five parts. If no one is obliged to respond to the price, the market is a hobby.

## Where it still breaks

Seven problems remain.

**Horizon.** The best specialised AI forecasters score 68.8 on ForecastBench against 68.9 for a typical superforecaster, on an index where 100 is a perfect oracle and 50 is a dart-throwing chimp ([Tim Harford](https://timharford.com/2026/10/ai-can-forecast-the-future-should-we-let-it/)). The benchmark's authors call it parity, not victory, and their human scores date from 2024 ([Forecasting Research Institute](https://forecastingresearch.substack.com/p/ai-models-have-likely-reached-parity)). So expect something like a weather service for human affairs: useful over short horizons and not far beyond them.

**Reflexivity.** Publishing a forecast changes what people do. In 1954 Grunberg and Modigliani, and separately Herbert Simon, showed that a public forecast can still come true, provided it already allows for how people will react to it. In mathematical terms it is a fixed point ([a survey of performative prediction](https://arxiv.org/pdf/2310.16608)). Often there is more than one. A bank survives if nobody runs and fails if everybody does. Either forecast would come true, so the prophet who speaks is choosing between them.

黄石's one true sentence, sent at a chosen moment, was exactly that kind of choice. And the loudspeaker for market prices already exists: in July 2026 ChatGPT began showing Kalshi's World Cup odds in its search results ([The Next Web](https://thenextweb.com/news/openai-kalshi-chatgpt-world-cup-prediction-markets)).

**Cause.** A conditional market asks what will happen if a decision is taken. Its price shows what usually accompanies that decision, which is not the same as what the decision causes ([Dynomight](https://dynomight.substack.com/p/futarky)). One fix Robin Hanson accepts is to make some decisions at random and use the prices for those ([Overcoming Bias](https://www.overcomingbias.com/p/futarchys-minor-flaw)). Few county governments will flip a coin over fever medicine.

**Self-dealing.** The rule that signers and sensor-keepers may not trade is only a rule on paper, and the exchanges already have rules like it. In August 2026 the CFTC still had to recover \$107,539 from a White House teleprompter operator who had traded on speeches before they were given ([CFTC](https://www.cftc.gov/PressRoom/PressReleases/9289-26)). The soldier and the thermometer show how much that rule would have to withstand.

**Thin books.** A small local market holds little money, so its price is cheap to move. Anyone who gains more from a false price than it costs to move it will do so; a wholesaler hoarding medicine is one example. The patch is a program, paid for by the operator, that always offers to buy and sell, plus a cap on the size of any one position. Taiwan's market ran on such a program. It is still a patch.

**Monoculture.** Six frontier models were each given \$10,000 to trade live for eight weeks in early 2026. On Kalshi all six lost, between 16% and 30.8% ([Prediction Arena](https://arxiv.org/abs/2604.07355)). They will improve. When they do, prices will be set mostly by a few families of models, and models from one family make the same mistakes at the same time. The signal they cannot supply is a person who saw something first.

**Judgment.** In the novel the ledger for that night reads: 41 more sick people get their medicine tonight, 3% risk of a crush. No forecast says whether that is acceptable. The price can measure the trade-off. Only the person who signs can be held responsible for the loss.

## The eyes and the bets

Both halves of this design, the watching and the betting, have been tried before, separately. In 2003 one DARPA office, John Poindexter's Information Awareness Office, ran both at once. One project was Total Information Awareness. Another, FutureMAP, funded the Policy Analysis Market, where traders would have bet on political and military events in the Middle East. Palantir was [founded that May](https://en.wikipedia.org/wiki/Palantir_Technologies).

On 28 July two senators attacked the market as a way to bet on terrorist attacks. It was cancelled the next day, and about two months later the whole office lost its research funding ([Robin Hanson's archive](https://mason.gmu.edu/~rhanson/policyanalysismarket.html)). Hanson, who worked on the market, says the senators described it wrongly.

Twenty-three years later the halves met again. In March 2026 Polymarket hired Palantir and TWG AI to build a monitoring platform for its sports markets ([press release](https://www.businesswire.com/news/home/20260310736467/en/Polymarket-Partners-With-Palantir-and-TWG-AI-to-Build-new-Sports-Integrity-Platform)). So the watching system was hired to watch the bettors. The reverse, bettors checking a watching system, has happened only in trials or by accident.

The trials: in 2017 a genocide-prevention project sent sixteen countries it had flagged as high risk to a public forecasting pool, where 317 people made 7,025 forecasts in the months between the model's yearly runs ([U.S. Holocaust Memorial Museum](https://www.ushmm.org/genocide-prevention/blog/opinion-pool-update-wisdom-of-the-crowds-tackles-atrocity-risk)). In 2018 two researchers paid strangers a dollar each, plus a bonus for accuracy, to predict the same cases as a risk score used in U.S. courts. The crowd was about as accurate as the score ([Dressel and Farid](https://pmc.ncbi.nlm.nih.gov/articles/PMC5777393/)). The accident was the trader who caught the Spotify chart.

I can find no permanent version with all three pieces: local people paid to contest a live monitoring system, disputes settled against independent evidence, and a named person answerable for acting. That is the one I would build. It publishes a number, shows its misses, lets a pharmacist bet against it, and moves nothing until a named person signs. It would be slower than 黄石 and steer far less.

The officer in my novel would call that a waste of a good oracle. He got two years out of his. Then a public defender read the timestamps.

## Sources

Every page below was opened on 6 December 2026. The soldier is charged, not convicted. The airport case is a complaint under investigation.

- Volumes and topic shares: [Pew Research Center](https://www.pewresearch.org/short-reads/2026/05/27/trading-volume-on-prediction-markets-has-soared-in-recent-months/), 27 May 2026. Its count covers Kalshi and Polymarket's international exchange.
- AI-agent wallets: [CoinDesk](https://www.coindesk.com/tech/2026/03/15/ai-agents-are-quietly-rewriting-prediction-market-trading), 15 March 2026, citing LayerHub.
- Forecaster plus market: [AIA Forecaster technical report](https://arxiv.org/abs/2511.07678), November 2025.
- The Charles de Gaulle sensor: [NPR, carried by Michigan Public](https://www.michiganpublic.org/2026-04-23/french-police-probe-suspected-weather-device-tampering-after-odd-polymarket-bet), 23 April 2026.
- The Maduro charges: [Deseret News](https://www.deseret.com/u-s-world/2026/04/24/us-solider-charged-insider-trading-maduro-capture-maduro-polymarket-kalshi/), 24 April 2026.
- ForecastBench: [Tim Harford](https://timharford.com/2026/10/ai-can-forecast-the-future-should-we-let-it/), 15 October 2026, and the [Forecasting Research Institute](https://forecastingresearch.substack.com/p/ai-models-have-likely-reached-parity), 16 July 2026.
- The 1954 result: [Performative Prediction: Past and Future](https://arxiv.org/pdf/2310.16608), section 2.
- Kalshi odds in ChatGPT: [The Next Web](https://thenextweb.com/news/openai-kalshi-chatgpt-world-cup-prediction-markets), 15 July 2026. Shown for World Cup matches only.
- Conditional markets: [Dynomight](https://dynomight.substack.com/p/futarky), 12 June 2025, and [Robin Hanson](https://www.overcomingbias.com/p/futarchys-minor-flaw), 2 October 2025.
- Models trading live: [Prediction Arena](https://arxiv.org/abs/2604.07355), 2026.
- The Policy Analysis Market: [Robin Hanson's archive](https://mason.gmu.edu/~rhanson/policyanalysismarket.html).
- Palantir's founding date: [Wikipedia](https://en.wikipedia.org/wiki/Palantir_Technologies).
- Polymarket and Palantir: [Business Wire](https://www.businesswire.com/news/home/20260310736467/en/Polymarket-Partners-With-Palantir-and-TWG-AI-to-Build-new-Sports-Integrity-Platform), 10 March 2026.
- 黄石 and Rehoboam: my own notes for 《火德》 and for a video essay on three machine oracles, 26 November 2026.

Leads for the sources below came from a GPT deep-research pass. Each page was then opened and checked the same day.

- Taiwan's market: [Tung, Chou and Lin](https://pmc.ncbi.nlm.nih.gov/articles/PMC4542101/), BMC Public Health, 2015.
- Play money against real money: [Servan-Schreiber, Wolfers, Pennock and Galebach](https://users.nber.org/~jwolfers/papers/DoesMoneyMatter.pdf), Electronic Markets, 2004.
- The Spotify chart: [Music Business Worldwide](https://musicbusinessworldwide.com/spotify-slashes-streams-of-hit-song-after-suspicious-activity-on-prediction-market-kalshi), 3 July 2026.
- Kalshi's rule on source-agency employees: [Kalshi disciplinary notice](https://kalshi-public-docs.s3.amazonaws.com/regulatory/notices/Notice%20of%20Disciplinary%20Action%20%282.25.2026%29%20%281%29.pdf), 25 February 2026.
- Microsoft's 2004 market: [IEEE Spectrum](https://spectrum.ieee.org/bet-on-it).
- Corporate markets: [Cowgill and Zitzewitz](https://business.columbia.edu/sites/default/files-efs/pubfiles/25925/CowgillCorporatePredictionMarkets.pdf), September 2013 version.
- The intelligence community's market: [Samotin, Friedman and Horowitz](https://cpb-us-e1.wpmucdn.com/sites.dartmouth.edu/dist/0/433/files/2022/10/Samotinl-Friedman-Horowitz-Crowdsourcing-INS.pdf), 2022.
- RAND's platform closing: [ForecastBench changelog](https://github.com/forecastingresearch/forecastbench/wiki/Changelog), entry of 5 August 2026.
- The teleprompter case: [CFTC](https://www.cftc.gov/PressRoom/PressReleases/9289-26), 28 August 2026. A settled order.
- The forecasting pool on atrocity risk: [U.S. Holocaust Memorial Museum](https://www.ushmm.org/genocide-prevention/blog/opinion-pool-update-wisdom-of-the-crowds-tackles-atrocity-risk), 25 September 2017.
- The risk-score audit: [Dressel and Farid](https://pmc.ncbi.nlm.nih.gov/articles/PMC5777393/), Science Advances, 2018.
