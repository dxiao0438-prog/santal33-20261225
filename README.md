# santal33-20261225

![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)
![python](https://img.shields.io/badge/python-3.x-green)
![license](https://img.shields.io/badge/license-MIT-lightgrey)

Santal 33 at the Kitchen Table: a beginner's DIY perfume recipe inspired
by the publicly known notes of Santal 33 — sandalwood, cardamom, iris,
violet, ambrox, leather, papyrus and cedar — with grams per ingredient
for a 100 gram batch (82 g perfumer's alcohol + 18 g scent), simple
mixing and maceration steps, a 4–6 week curing time, and a patch-test
safety warning.

Run `python3 main.py`; it writes the recipe (under 1000 characters) to
`/output/entry.txt`. Deterministic: the same fixed recipe on every run,
no clock, no network, no input. The ingredient grams live in a table in
`main.py` and are summed in code, so the 100 g total is checked on
every run.
