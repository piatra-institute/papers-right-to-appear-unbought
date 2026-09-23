---
title: |
  The Right to Appear Unbought:\
  Conspicuous Non-Commerciality as a Class Filter in Creative Fields
author: PIATRA . INSTITUTE
date: June 2026
---

## Abstract

In creative fields, low pay and anti-commercial rhetoric are read as evidence of devotion, yet the same observation (negligible art income and a stated indifference to money) arises from at least five situations: freedom from commerce, refusal of commerce, exclusion from commerce, dependence presented as devotion, and hobbyist indifference. Because these are indistinguishable individually, we model the field as a filter. In an agent-based model of 4,000 artists, parental wealth supplies a financial buffer and a recurring hidden subsidy, while talent and the propensity to produce scene value are drawn independently of wealth. Purity forgoes commercial income, and gatekeepers exclude the visibly commercial. Over ten years, expected survival is 0.61 for artists from the top wealth third and 0.14 for the bottom third, a ratio of 4.4, produced by the economic filter alone. Mean purity rises from 0.42 among entrants to 0.49 among survivors, so observed purity is partly a survivorship artifact; purity correlates with wealth at 0.58 and with talent at $-0.03$. Raising the field's purity norm from zero to its maximum increases the class survival ratio from 2.1 to 6.9. The field loses 69 percent of its scene and archival value to dropout, and platform attention correlates with cultural value at only 0.30. A recurring public income floor narrows the class survival gap from 0.48 to 0.33 and raises retained scene value from 0.31 to 0.50, more than a minimum fee or a one-off 18-month buffer grant. The model makes no claim about individual sincerity; wealth changes the cost of purity and who remains.

## 1. Introduction

"I do it for the music" is among the most respected statements in any creative field and among the least informative. A wealthy artist declining a commercial offer says it. So does an unknown selector who has received no offers, an organizer sustaining a small scene without pay, an aspirant producing free promotional work in hope of later income, and a hobbyist who never wanted the activity to pay. All five report the same things to a survey, little or no income from art and a stated indifference to money, while their circumstances differ completely.

The statement is underidentified. It is compatible with freedom from commerce, in which feasible commercial options are declined; refusal of commerce, in which particular market forms are rejected on principle; exclusion from commerce, in which no real monetization was available; dependence presented as devotion, in which an artist who needs payment has learned that asking for it lowers standing and describes necessity as sacrifice; and hobbyist indifference. No quotation distinguishes these cases, because each artist can say the same words sincerely, and earnings distinguish them no better, because all five earn nothing. An observed purity posture combines an intrinsic disposition, a field convention, a status strategy, a material constraint and a branding choice, and no single observation recovers the components.

Commentary on the question usually turns to anecdote, condemning the artist with a trust fund and romanticizing the obscure one. Since individuals cannot be sorted, we model the field instead, and study the filter it applies: the rule that decides who can remain and who leaves. The hypothesis is that in fields where needing money is treated as vulgar, the filter selects heavily on wealth while appearing to select on devotion. Wealth buys the time, security and recurring support required to refuse money without leaving the field, and with them the ability to appear unbought. The counter-hypothesis carries equal weight: the same surface purity that functions as a status display at the top is, in the long tail, devotion, exploitation, survival or culturally indispensable scene maintenance. The model is built to represent both.

## 2. Background

Bourdieu described restricted cultural production as an inverted economy in which the disavowal of economic interest is itself a strategy, because the field converts visible disinterest into symbolic capital; the field need not require anyone to feign indifference, since it selects and rewards dispositions that already appear autonomous from calculation (Bourdieu, 1983). Abbing identified the resulting paradox: art is treated as a gift, sacred and selflessly motivated, while operating in a market, and this denial of economic rationality both attracts a permanent oversupply of labour and makes the resulting low pay appear culturally appropriate (Abbing, 2002). Veblen supplied the signalling mechanism: conspicuous leisure communicates status because only some people can afford visible exemption from necessity (Veblen, 1899). Conspicuous non-commerciality is its analogue in creative fields. Visible exemption from the need to monetize is a costly signal, and its cost differs across people.

Low earnings are the norm in the arts. The UK Musicians' Census reported average music income of about £20,700, with a large minority below £14,000 and a majority relying on income from outside music (Musicians' Union and Help Musicians, 2023), and visual artists report lower medians (Design and Artists Copyright Society, 2024). Entry is sharply graded by class. People from the highest professional origins enter core creative work at roughly four times the rate of those from working-class origins, an advantage that education narrows without removing (Brook, Miles, O'Brien and Taylor, 2023), and the broader class ceiling in elite and cultural occupations is well documented (Friedman and Laurison, 2019; Brook, O'Brien and Taylor, 2020). The hidden subsidies that make low-paid careers survivable are common: unpaid work is nearly universal in cultural labour and is experienced as exploitation by those who cannot afford it and as investment by those who can (Brook, O'Brien and Taylor, 2018), and unpaid internships, disproportionately taken by those with parental support, control access to nominally open fields (Sutton Trust, 2025). Research on creative labour has described the surrounding institutions: artistic labour markets that transfer risk to individuals (Menger, 2006), autonomy granted and then captured by firms (Banks, 2010; Hesmondhalgh and Baker, 2011), aspirational and venture labour that converts hope into unpaid value (Duffy, 2017; Neff, 2012), free labour harvested by digital platforms (Terranova, 2000), the datafied curation imposed by platformization (Nieborg and Poell, 2018), and the subcultural capital through which underground scenes enforce their own exclusions (Thornton, 1995; Hebdige, 1979; McRobbie, 2016). These components have not previously been combined into a single filter and run forward to examine what a purity norm does to a population over time.

## 3. Model

The model is an agent-based field of 4,000 artists, each with a parental-wealth percentile. Wealth provides two forms of insulation. The first is a financial buffer, the number of months an artist can survive without art income, with the heavy right skew of real wealth: the bottom decile holds a fraction of a month and the top decile several years. The second is a recurring hidden subsidy (inherited housing that lowers rent, family transfers, a day job obtained through elite networks), modelled as a monthly income that rises steeply with wealth. A buffer is a stock that depletes, whereas a subsidy is a flow that does not, and only a flow allows a purity posture to be sustained indefinitely.

Talent, the propensity to produce scene value through curation, archiving and organizing, and commercial skill are all drawn independently of parental wealth, so no result can arise from an assumption that wealthier artists are more gifted, more devoted or more entrepreneurial. Each artist adopts a public purity posture between zero and one, higher values meaning more anti-commercial. The posture rises with the artist's buffer and the field's purity norm, falls with financial need, and includes an intrinsic disposition drawn for each artist, so that purity is not a deterministic function of wealth. Art income falls as purity rises and is multiplied by inherited attention. Cultural value is computed separately and is dominated by scene and archival contribution, with mass attention a small component, so that platform reach and cultural value can diverge.

The field runs as a survival filter over ten years with two exits. An artist exits economically when the monthly shortfall created by its purity posture, net of subsidy and any public funding, exhausts its buffer. An artist also exits through gatekeeping: in a field with a strong purity norm, visibly commercial artists face an exclusion hazard. The two exits catch opposite types. A poor artist who chooses purity runs out of money; a poor artist who commercializes to survive faces exclusion by gatekeepers. Only artists who can afford purity, and the few whose inherited attention yields income without appearing commercial, avoid both, and wealthy artists avoid both routinely. Survival probabilities below are expectations over the gatekeeping lottery, computed per artist as the product of economic survival and the probability of escaping exclusion; a single random draw of the lottery gives the same qualitative results with sampling noise.

## 4. Results

### 4.1 Class gradient and survivorship purity

At the baseline purity norm of 0.7, the field produces a class gradient from economics alone. Artists from the top wealth third survive the decade with expected probability 0.61 and those from the bottom third with 0.14, a ratio of 4.4. The sign of the gap is built into the model, since wealth supplies the buffer and subsidy that outlast a standing shortfall. Its magnitude is not, and neither is any difference in ability or sincerity, because talent and scene value are independent of wealth. The gradient is the effect of an economic filter with no class difference in merit anywhere in the model, and its size is close to the roughly fourfold British gap in creative-career entry, to which the model was not fitted. A field can reproduce the observed class composition of the arts with no class difference in talent.

The field's mean purity posture rises from 0.42 among all entrants to 0.49 among expected survivors. Survivors are the entrants minus those the filter removed, and the removed were disproportionately poor artists who chose a purity they could not afford. Observed purity at the population level is therefore partly a survivorship artifact. Purity correlates with wealth at 0.58, the strength built into the choice rule by making the posture cheaper for the buffered, and with talent at $-0.03$, the link the field's own account implies and the model does not contain (Figure 1). The mean purity of high-buffer artists exceeds that of low-buffer artists by 0.34 on the unit scale, a measure of how much visible devotion reflects affordability.

![Correlations at entry in the baseline field between purity and wealth (0.58), purity and talent ($-0.03$), and platform attention and cultural value (0.30). Purity tracks the financial buffer and is unrelated to talent, and attention is a weak proxy for cultural value because cultural value is dominated by scene and archival contribution that platform metrics do not record.](../simulation/output/figures/invisibility.png){width=80%}

### 4.2 The purity norm as a class filter

If purity filters on wealth, a stronger field preference for purity should increase class exclusion. Sweeping the purity norm from zero to one, the expected class survival ratio rises monotonically from 2.1 to 6.9, a factor of 3.3 (Figure 2). A stronger norm raises the symbolic penalty on visible commerce, which pushes poor artists toward both exits at once: choosing purity raises the risk of economic exit, and choosing commerce raises the risk of exclusion. Wealthy artists, whose subsidy makes purity nearly free, are affected by neither. A norm experienced as an aesthetic commitment, a refusal to let the market corrupt the work, operates as a means test that admits those who can bear the cost of appearing not to need payment.

![Left: expected ratio of top-third to bottom-third survival against the field's purity norm, rising from 2.1 to 6.9. Right: mean purity posture of entrants and of expected survivors; survivors are purer than entrants at every norm level, and the difference grows with the norm.](../simulation/output/figures/filter.png){width=100%}

The model therefore predicts stronger class exclusion in fields with stronger purity norms, a prediction that cross-field empirical work can test and that comparative class-ceiling research already suggests (Friedman and Laurison, 2019). It also bears on the observation that underground scenes are themselves elitist. Subcultural capital is another currency that artists without a buffer cannot always accumulate (Thornton, 1995), and a scene's purity norm filters members by who can afford obscurity, as a prestige field's norm filters by who can afford to refuse a deal.

### 4.3 Loss of scene value

The filter also discards scene maintenance. It removes artists who cannot sustain unpaid work, and because the propensity for curation, archiving and organizing is independent of wealth, it discards that labour at the rate it discards poor artists. Over the decade the field loses 69 percent of its total scene and archival value to dropout. The artists who hold that value are often not visible: platform attention correlates with cultural value at only 0.30, and the stewards with high cultural value and low attention, 7 percent of the population, leave at a rate of 0.79. Metrics that determine who appears viable record neither a curator's years of work nor the maintenance of a small scene, and the field loses these artists first.

At the two ends of the distribution the outcomes diverge. The artist the filter retains is the one who can afford purity; the artist it discards is often the one maintaining the scene. Both can express identical anti-commercial views, and a field reading earnings and reach cannot distinguish them. The same purity that serves as a status marker at the top is, at the bottom, an uncompensated public good that the field is least able to replace.

### 4.4 Policy comparison

If the cost of non-payment drives the filter, effective interventions change who can bear that cost. A recurring public income floor of half the monthly survival cost, offered to all artists regardless of purity, raises expected survival of the bottom wealth third from 0.14 to 0.35, narrows the class survival gap from 0.48 to 0.33 and raises the share of scene value retained from 0.31 to 0.50 (Figure 3). A minimum fee for paid work narrows the gap by a similar amount, to 0.34, but retains less scene value, 0.43, because it helps artists by rewarding the commercial work the fee applies to, which scene maintenance is not. A one-off buffer grant of 18 months for low-wealth artists narrows the gap only to 0.42.

The ranking follows from the model's structure. Wealthy artists survive on a recurring subsidy, and a stock depletes against a standing shortfall while a flow does not. An 18-month grant gives a poor artist a buffer comparable to that of a middle-wealth family and then leaves them facing a monthly deficit with an exhausted account. The effective intervention supplies, publicly, the recurring support that inherited wealth supplies privately: it pays the standing cost of appearing not to need payment.

![Expected class survival gap (top minus bottom wealth third, red) and share of scene value retained (green) under each policy. A recurring income floor narrows the gap most and retains the most scene value; a minimum fee narrows the gap by a similar amount but retains less, because it rewards commercial work; a one-off 18-month buffer grant changes little, because a stock depletes against a recurring shortfall.](../simulation/output/figures/policy.png){width=80%}

## 5. Limitations

The model does not show that any wealthy artist is insincere. Sincerity is not represented, and cannot be, because the identification problem in Section 1 is real: individual purity is compound, and a population model does not recover a person's motive. The model shows that wealth changes the cost of a purity posture, the probability of surviving it, the credibility the field attaches to it and, through these, the class composition of those who remain. A wealthy artist who works for love may mean it fully; the field would retain that artist either way and lose the unfunded counterpart either way, and the selection is difficult to see from inside because it resembles taste.

The model also does not treat obscurity as virtue. The same low income is a luxury at one end of the wealth distribution and exploitation, devotion or stewardship at the other, and the model distinguishes these by tracking buffers, subsidies, exits and the cultural value lost when unbuffered artists leave. The magnitudes are illustrative, anchored to public figures and not estimated for any named scene; the ratio of 4.4 and the loss of 69 percent are properties of a stipulated field. The purity choice is a fixed rule without learning, the gatekeeping hazard is linear in visible commerce, and artists do not re-enter after exit. The baseline class survival ratio is sensitive to the gatekeeping lottery in a single draw (4.99 in the seeded realization against an expectation of 4.44), which is why expected values are reported.

## 6. Conclusion

A field that makes non-payment a condition of belonging runs a means test without recognizing it. The test admits people who can afford to appear unbought and disproportionately removes people doing the maintenance work on which the field depends. The relevant question about a scene concerns who in it can afford purity, and what the scene loses when it treats affordability as devotion.

## Reproducibility

The simulation is in `simulation/` (`analyses.py`, `figures.py`, `run_all.py`) and runs with `uv run python run_all.py`, seeded with 71540; it writes every modelled number to `simulation/output/results.json` and the figures to `simulation/output/figures/`. Results are reported both for the seeded realization of the gatekeeping lottery and as expectations over it. The run checks that the expected class ratio rises monotonically with the purity norm, that survivors are purer than entrants at every norm, and that the income floor is the best of the three policies on both the class gap and retained scene value.

## References

Abbing, H. (2002). *Why Are Artists Poor? The Exceptional Economy of the Arts*. Amsterdam University Press.

Banks, M. (2010). Autonomy guaranteed? Cultural work and the art-commerce relation. *Journal for Cultural Research*, 14(3), 251–269.

Bourdieu, P. (1983). The field of cultural production, or: the economic world reversed. *Poetics*, 12(4–5), 311–356.

Brook, O., Miles, A., O'Brien, D., and Taylor, M. (2023). Social mobility and openness in creative occupations since the 1970s. *Sociology*, 57(4), 789–810.

Brook, O., O'Brien, D., and Taylor, M. (2018). *Panic! Social Class, Taste and Inequalities in the Creative Industries*. Create London and Arts Emergency.

Brook, O., O'Brien, D., and Taylor, M. (2020). *Culture Is Bad for You: Inequality in the Cultural Industries*. Manchester University Press.

Design and Artists Copyright Society. (2024). *Artists' Earnings Report*. DACS.

Duffy, B. E. (2017). *(Not) Getting Paid to Do What You Love: Gender, Social Media, and Aspirational Work*. Yale University Press.

Friedman, S., and Laurison, D. (2019). *The Class Ceiling: Why It Pays to Be Privileged*. Policy Press.

Hebdige, D. (1979). *Subculture: The Meaning of Style*. Methuen.

Hesmondhalgh, D., and Baker, S. (2011). *Creative Labour: Media Work in Three Cultural Industries*. Routledge.

McRobbie, A. (2016). *Be Creative: Making a Living in the New Culture Industries*. Polity Press.

Menger, P.-M. (2006). Artistic labor markets: contingent work, excess supply and occupational risk management. In V. A. Ginsburgh and D. Throsby (Eds.), *Handbook of the Economics of Art and Culture* (Vol. 1, pp. 765–811). Elsevier.

Musicians' Union and Help Musicians. (2023). *The UK Musicians' Census*. Musicians' Union and Help Musicians.

Neff, G. (2012). *Venture Labor: Work and the Burden of Risk in Innovative Industries*. MIT Press.

Nieborg, D. B., and Poell, T. (2018). The platformization of cultural production: theorizing the contingent cultural commodity. *New Media & Society*, 20(11), 4275–4292.

Sutton Trust. (2025). *Unpaid and Underpaid Internships*. The Sutton Trust.

Terranova, T. (2000). Free labor: producing culture for the digital economy. *Social Text*, 18(2), 33–58.

Thornton, S. (1995). *Club Cultures: Music, Media and Subcultural Capital*. Polity Press.

Veblen, T. (1899). *The Theory of the Leisure Class: An Economic Study of Institutions*. Macmillan.
