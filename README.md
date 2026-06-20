# right-to-appear-unbought

In creative fields, low pay and anti-commercial rhetoric read as devotion, but the same surface is produced by freedom from commerce, refusal, exclusion, dependence concealed as devotion, or hobbyism, which are identical at the individual level. So the field, not the artist, is the unit, and it is modelled as a survival filter: an agent-based "Purity / Scene Machine" of 4,000 artists whose talent and scene-value propensity are drawn independently of parental wealth. The model reproduces the empirical ~4-7x class gradient as output from an economic filter alone (4.99x), shows that observed "luxury purity" is a survivorship artifact (the poor-devoted drop out, so the field looks purer than its entrants), shows a purity norm acting as a class filter (the gradient amplifies ~3x as the norm strengthens), and shows the field losing ~69% of its scene value to dropout while attention stays a weak proxy for cultural value. A recurring public income floor preserves both class diversity and scene value better than a one-off buffer, because a stock depletes against a standing shortfall while the wealthy's hidden subsidy is a flow. The model never claims any individual is insincere: the question is not who is pure but who can afford to be. Ships a runnable simulation whose output carries every modelled number.

## Build

```bash
uv run build.py          # -> paper/PAPER.pdf  (vendored canonical recipe)
```

Requires `pandoc` and `xelatex` on PATH. From the workspace you can also run
`papers build right-to-appear-unbought`.

Part of [piatra-papers](https://github.com/piatra-institute). See the workspace
docs for the research and writing pipelines.
