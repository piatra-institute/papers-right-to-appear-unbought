# The Right to Appear Unbought

Conspicuous Non-Commerciality as a Class Filter in Creative Fields.

In creative fields, low pay and anti-commercial rhetoric are read as evidence of devotion, yet the same observation (negligible art income and a stated indifference to money) arises from at least five situations: freedom from commerce, refusal of commerce, exclusion from commerce, dependence presented as devotion, and hobbyist indifference. Because these are indistinguishable individually, we model the field as a filter. In an agent-based model of 4,000 artists, parental wealth supplies a financial buffer and a recurring hidden subsidy, while talent and the propensity to produce scene value are drawn independently of wealth. Purity forgoes commercial income, and gatekeepers exclude the visibly commercial. Over ten years, expected survival is 0.61 for artists from the top wealth third and 0.14 for the bottom third, a ratio of 4.4, produced by the economic filter alone. Mean purity rises from 0.42 among entrants to 0.49 among survivors, so observed purity is partly a survivorship artifact; purity correlates with wealth at 0.58 and with talent at $-0.03$. Raising the field's purity norm from zero to its maximum increases the class survival ratio from 2.1 to 6.9. The field loses 69 percent of its scene and archival value to dropout, and platform attention correlates with cultural value at only 0.30. A recurring public income floor narrows the class survival gap from 0.48 to 0.33 and raises retained scene value from 0.31 to 0.50, more than a minimum fee or a one-off 18-month buffer grant. The model makes no claim about individual sincerity; wealth changes the cost of purity and who remains.

## Build

```bash
uv run build.py          # -> paper/PAPER.pdf  (vendored canonical recipe)
```

Requires `pandoc` and `xelatex` on PATH. From the workspace you can also run `papers build right-to-appear-unbought`.

Part of [piatra-papers](https://github.com/piatra-institute). See the workspace docs for the research and writing pipelines.
