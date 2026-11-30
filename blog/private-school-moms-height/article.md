---
title: "Why Private School Moms in China Look So Tall"
subtitle: "Short rich men, tall wives, and a school gate in Chengdu"
date: November 30, 2026
---

From 2012 to 2016 I was a student at Chengdu Foreign Languages School (成都外国语学校, 成外 for short), one of the best-known private schools in the city. Looking at my classmates' parents, I noticed two things. The mothers looked tall, taller than the women I saw elsewhere in Chengdu. And a surprising number of the shorter fathers stood next to wives who were nearly their own height, or taller.

My explanation was simple. Short rich men want tall wives, and money gets them one. I still think so. Nobody has proved it, and the one experiment that could have tested it found nothing. This article is my case anyway. It sets out what the dull explanations can account for, what chance can account for, and why I think the rest is preference. It is an opinion, and I have tried to keep the numbers under it honest.

## What the dull explanations cover

There are three of them: the baseline, selection on income, and shoes.

**The baseline.** Sichuan is a short province. In the province's 2014 fitness survey, [20-to-24-year-olds averaged 169.9 cm for men and 158.0 cm for women](https://sports.sina.cn/running/2015-12-16/detail-ifxmszek7172298.d.html?vt=4), each about 2 cm under the national figure for that age. My classmates' parents were older than that, mostly born in the late 1960s and the 1970s. The closest measured group I could find is Chengdu residents aged 40 to 44 in 2019.

| Group | Men | Women | Source |
| --- | --- | --- | --- |
| Chengdu adults aged 40–44, measured in 2019 | 167.0 cm | 157.5 cm | [Chengdu fitness monitoring centre](https://m.thepaper.cn/baijiahao_10535452) |
| Chengdu adults aged 20–44, measured in 2019 | 169.2 cm | 158.5 cm | Same |
| All adults, national, 2015 report | 167.1 cm | 155.8 cm | [National Health and Family Planning Commission](https://china.huanqiu.com/article/9CaKrnJMBSN) |
| Adults aged 18–44, national, 2015 report | 168.5 cm | 157.2 cm | [2020 report](https://english.www.gov.cn/statecouncil/ministries/202206/27/content_WS62b96643c6d02e533532ccf3.html), less the rise it states |
| 19-year-olds in 2019, national estimate | 175.7 cm | 163.5 cm | [NCD-RisC, *The Lancet*, 2020](https://doi.org/10.1016/S0140-6736(20)31859-6) |

So the ordinary Chengdu woman of the mothers' generation stood about 157 cm. The last row is my own generation, and it is why none of this would look the same at a school gate today.

**Selection on income.** 成外 is expensive. Its tuition was [34,800 yuan a year in 2017](https://m.sohu.com/n/491205612/). Tall people earn more in China, by about 1% for each centimetre, in [three](https://econpapers.repec.org/RePEc:mos:moswps:2009-05) [separate](https://econpapers.repec.org/RePEc:eee:ehbiol:v:19:y:2015:i:c:p:62-74) [studies](https://doi.org/10.1016/j.physa.2018.02.151), and about equally for men and women. A school that filters on income therefore filters a little on height. How much can be computed. If log wages rise by $\beta$ per centimetre, the correlation between height and log wage is $\rho = \beta\,\sigma_h / \sigma_w$, where $\sigma_h$ is the standard deviation of height and $\sigma_w$ that of log wages. Keeping only the top share $p$ of earners raises mean height by

$$\Delta h = \rho\,\sigma_h\,\frac{\phi(z_p)}{p}$$

where $z_p$ is the cut-off in standard deviations and $\phi$ is the normal density. With $\beta$ between 0.8% and 1.3%, $\sigma_h = 5$ cm for women and $\sigma_w$ between 0.5 and 0.8, the top 5% of earners are 0.5 to 1.3 cm taller than average. For men the same sum gives about 1.3 cm. Selection on income is real and it is small.

**Shoes.** Heeled boots and platforms add 3 to 5 cm to how tall a woman looks. That figure is my assumption.

Add them up. The mothers at 成外 should have averaged about 158 to 159 cm barefoot and looked 161 to 164 cm in their shoes. That is 4 to 6 cm above the ordinary Chengdu woman of their age, and most of it is shoes. The mothers I remember looked taller than that. Memory is weak evidence, and I was a teenager. But if I am right, income cannot be the reason, because income buys about one centimetre.

## What chance covers

The second thing I noticed was the short father with a wife as tall as he was. Some of those couples need no explanation, and it is worth knowing how many.

I used a standard model in which the two heights in a couple follow a bivariate normal distribution. I checked it first against the best couple data I could find in a Chinese society, [1,344 Taiwanese couples who were parents of elementary school children](https://doi.org/10.1177/1474704916671522). There the husband averaged 169.4 cm and the wife 157.9 cm, the correlation between their heights was 0.23, and the wife was taller in 2.38% of couples. The model gives 3.2%. It overstates such couples by about a quarter, because real couples avoid the wife-taller match a little more than the correlation implies. The numbers below are upper bounds.

For the gate I set fathers at 168 cm with a standard deviation of 6 and mothers at 158 cm with a standard deviation of 5. Those are the Chengdu figures above plus up to a centimetre of income selection. The correlation is the same 0.23, and her shoes add 2 cm more than his. Nobody in the model prefers anything.

- The wife looks as tall as her husband, or taller, in 12% of couples. That is about one in eight.
- The chance depends on his height: 38% for a 160 cm father, 26% at 162 cm, 13% at 165 cm and 5% at 168 cm.
- Fathers of 162 cm or less are 16% of the fathers and 58% of the couples where she looks as tall.
- In those couples the average barefoot heights are 161.0 cm for the husband and 162.4 cm for the wife.

![Chance that a wife looks as tall as her husband or taller, by his height, with no preference built in. Model: fathers 168 cm (SD 6), mothers 158 cm (SD 5), correlation 0.23. Code below.](fig-gate.svg)

So some of what I saw was arithmetic. A short man is close to the average woman's height to begin with, and heels do the rest.

The model also makes a prediction that my hypothesis contradicts. Because the correlation is positive, its short fathers have slightly shorter wives than its tall fathers do: 156.8 cm on average for a 162 cm father, against 158.0 cm for a 168 cm one. I think that among rich men the sign flips, and the short ones have the taller wives. That is the whole difference between the dull story and mine.

## Why I think it is preference

**Men want tall women.** In a 2009 survey of 699 people by researchers at Southwest University, [Chinese men put their ideal partner at 163.9 cm](https://www.huxiu.com/article/436336.html). That is 6 cm above the average Chengdu woman of the mothers' generation. In the same survey 53% of men said they would accept a partner as tall as themselves or taller. Only 3.4% of women would accept one as short as themselves or shorter. At Nanjing's mass matchmaking fair, a survey found [height at the top of the list of requirements](https://k.sina.cn/article_1653689003_62914aab001004iqv.html) for both sexes. And when employers screen on looks, tall is part of the package. Among [1.05 million Chinese job ads](https://econpapers.repec.org/RePEc:oup:qjecon:v:128:y:2013:i:1:p:287-336), those that asked for both height and looks requested women 55.9% of the time and men 5.9% of the time.

![Height of women in six samples, and the partner height Chinese men called ideal in a 2009 survey. Sources as in the table and text above.](fig-baselines.svg)

**The experiment that found nothing was looking at clicks.** In 2013 Pierre-André Chiappori, David Ong, Yu Yang and Junsen Zhang [posted 360 artificial profiles](https://aeaweb.org/conference/2018/preliminary/paper/rny6aE6i) on a large Chinese dating site, in Beijing, Shanghai, Chengdu and Shenzhen, with heights and incomes assigned at random. Their summary is that both men and women search more for taller members of the opposite sex. Men of 172 and 178 cm clicked most on the tallest women's profiles, at 165 cm. Men of 166 cm showed no pattern.

That last result is the main evidence against me, and I do not think it is strong. It rests on 34 visits. The paper does not report the visitors' incomes, and most men on any dating site earn ordinary money. And a click is a bet. A 166 cm man on an ordinary income who passes over the 165 cm profiles is being realistic. That tells us about his chances and says little about his taste. The authors assume that visits are not strategic and do not test it.

**Money changes the odds, and most with taller women.** The same authors measure what a centimetre is worth. Among married couples in the China Family Panel Studies, [a short wife values one more centimetre of husband like a 17 to 19% rise in his income](https://conference.iza.org/conference_files/DATA_2021/ong_d26296.pdf). That is more than three times the figure for medium-height wives and twice the figure for tall wives. The clicks point the same way. At the short end of the male range, short women's visits responded strongly to a man's height, medium women's weakly, and tall women's not at all. The women who punish a short man hardest are the short ones. The authors' explanation is that short women want height for their children's sake. A tall woman, I would add, already has it to give.

Read from the man's side, this is the price list my hypothesis needs. A short man's missing centimetres cost him most with short women and far less with women of medium height and above. If he has money, a taller wife is both what he would like and where his money goes furthest.

**The exchange shows up where couples have been measured.** In two cohorts of American couples, [short men had 24% lower odds of earning less than their wives](https://www.nber.org/papers/w20402) than men of average height, and 48% lower odds of earning the same. The authors read this as short men making up for height with a larger share of the couple's income. Short men were also far more likely to have a wife taller than themselves, though my own model shows that most of that is arithmetic.

**The motive is the children.** The saying goes 爹矮矮一个，娘矮矮一窝: a short father makes one short child, a short mother makes a short brood. [Plenty of people check a match's height because of it](https://www.peopleapp.com/rmharticle/30022449518). The genetics are close to even between the parents, but the saying is not empty. Across 14 low- and middle-income countries, [a mother's height predicted a young child's height about twice as strongly as a father's](https://doi.org/10.3389/fnut.2021.650976), partly through conditions in the womb. And true or not, the belief is what people act on. Chiappori and his co-authors read short women as paying for a tall husband to get taller children. A short man who has made money has the same reason to pay for a tall wife, and in a province where almost everyone is short, he has more of it.

## What cuts against me

- In the same married-couple data, the husband's income does not significantly predict his wife's height, while his own height does. The estimate is positive and small. It averages over all husbands, so an effect among short men alone could be hidden in it.
- A study of an American dating site built a test for people hiding their true preferences and [found no evidence of it](https://fds.duke.edu/db/aas/Economics/faculty/dan.ariely/publications/265988). If that holds in China, the clicks of short men mean what they appear to mean.
- Nobody has measured the parents at 成外. I have a memory, and the model says chance alone would have shown me a same-height couple in about one pair in eight.

One regression would settle it: among short husbands only, does the wife's height rise with his income? The dull story says no, and the model predicts wives slightly below average. Mine says yes. The panel data to run it exist, and I have not found anyone who has.

## The takeaway

Most of what makes private school mothers look tall is ordinary. They are a centimetre or so taller than other women, they are in heels, and chance alone puts a short father next to a wife who looks as tall in about one couple in eight.

I do not think that is all of it. Men say they want a woman about 164 cm tall. Short men do not chase her on dating sites, because for most of them it would be a wasted click. Money changes that calculation, and it changes it most with women of medium height and above, who put a far lower price on a man's height than short women do. A school that charges what 成外 charges is where the short men with money are gathered. I think what I saw at the gate was partly what it looked like: a preference, held by people who could afford it.

## Method and limits

Every external figure was checked against the cited paper or report, or against its official summary. The selection formula, the model of the school gate and the assumption about shoes are mine, and so is the opinion.

- The Chengdu group aged 40 to 44 is the closest measured match to my classmates' parents, who were on average a few years older and probably slightly shorter.
- The national row for ages 18 to 44 is derived. The 2020 report gives 169.7 and 158.0 cm and says these were 1.2 and 0.8 cm above the 2015 report.
- The model assumes normal heights and one correlation, taken from Taiwanese couples surveyed in 2001 and 2002. The standard deviations are the one-standard-deviation steps of the dating experiment. The spread of log wages, 0.5 to 0.8, is my assumed range.
- *Marrying Up* is a working paper marked as preliminary. The American study is a working paper too.
- The Southwest University survey and the Nanjing survey are cited from press reports of them.

## Code

Two Python scripts reproduce the calculations and the figures.

- [height_model.py](files/code/height_model.py) runs the check against the Taiwanese couples, the selection formula and the school-gate model.
- [make_figs.py](files/code/make_figs.py) draws the two charts.

## Further reading

- Pierre-André Chiappori, David Ong, Yu Yang and Junsen Zhang, [*Marrying Up: Trading Off Spousal Income and Spousal Height*](https://aeaweb.org/conference/2018/preliminary/paper/rny6aE6i), working paper, 2017, and the [2021 slides](https://conference.iza.org/conference_files/DATA_2021/ong_d26296.pdf)
- Abigail Weitzman and Dalton Conley, [*From Assortative to Ashortative Coupling*](https://www.nber.org/papers/w20402), NBER working paper, 2014
- Hung-Lin Tao, ["Male-Taller and Male-Not-Too-Tall Norms in Taiwan"](https://doi.org/10.1177/1474704916671522), *Evolutionary Psychology*, 2016
- Peter Kuhn and Kailing Shen, ["Gender Discrimination in Job Ads: Evidence from China"](https://econpapers.repec.org/RePEc:oup:qjecon:v:128:y:2013:i:1:p:287-336), *Quarterly Journal of Economics*, 2013
- Wenshu Gao and Russell Smyth, ["Health Human Capital, Height and Wages in China"](https://econpapers.repec.org/RePEc:taf:jdevst:v:46:y:2010:i:3:p:466-484), *Journal of Development Studies*, 2010
- Günter Hitsch, Ali Hortaçsu and Dan Ariely, ["What makes you click? Mate preferences in online dating"](https://fds.duke.edu/db/aas/Economics/faculty/dan.ariely/publications/265988), *Quantitative Marketing and Economics*, 2010
- DT财经, [《数据告诉你：男女身高多少最受欢迎？》](https://www.huxiu.com/article/436336.html), 2021
- NCD Risk Factor Collaboration, ["Height and body-mass index trajectories of school-aged children and adolescents from 1985 to 2019"](https://doi.org/10.1016/S0140-6736(20)31859-6), *The Lancet*, 2020
