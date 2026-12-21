# attribution-modeling-toolkit

Compare five attribution models on the same synthetic customer journeys. The CLI prints conversion credit by channel and the Streamlit dashboard plots the results.

The goal is not to be "the" attribution tool. It's to be the repo a GTM engineer can hand to a stakeholder and say "here are the five models everyone argues about, on our data, run them yourself, see why they disagree."

## The GTM problem this solves

Marketing leaders argue about attribution models like religious affiliations. Most of the disagreement evaporates when both sides can pull up the same numbers and see exactly which conversions a different model would have credited differently. This toolkit puts that comparison on a screen.

## Models implemented

| Model | What it does |
|---|---|
| **First-touch** | 100% credit to the first touch in the path |
| **Last-touch** | 100% credit to the last touch in the path |
| **Linear** | Equal credit to every touch in the path |
| **Time-decay** | Exponentially weighted by recency to conversion |
| **Markov chain** | Removal-effect: each channel's credit = drop in conversion rate when it's removed from the graph |

The Markov chain model is the interesting one. It captures "this channel didn't close the deal but you would have lost the deal without it." The implementation is in `src/attribution/markov.py` and is the focus of the test suite.

## What changes when the model changes?

On the bundled journeys, paid social gets 8 conversions under first touch and zero under last touch. Direct moves from 1 to 11. A last-touch report hides how often paid social started a journey that later ended with a direct visit or another channel. These are different allocations of the same conversions. They cannot establish which channel caused a sale.

## Quick start

```bash
python -m pip install -r requirements.txt
python -m pip install -e .
python -m attribution.cli compare --input data/touchpoints.csv
streamlit run src/attribution/dashboard.py
```

The `compare` command outputs a per-channel credit table for all five models side-by-side. The Streamlit app lets you slice by date and channel and see how credit shifts.

## Architecture

```mermaid
flowchart LR
    A[touchpoints.csv<br/>user_id, channel, ts, converted] --> B[Build paths<br/>group by user]
    B --> C[First-touch]
    B --> D[Last-touch]
    B --> E[Linear]
    B --> F[Time-decay<br/>half-life configurable]
    B --> G[Markov chain<br/>removal effect]
    C --> H[Compare table]
    D --> H
    E --> H
    F --> H
    G --> H
    H --> I[Streamlit dashboard]
```

## Layout

```
src/attribution/
  paths.py        Build user paths from raw touchpoints
  models/
    simple.py     First, last, linear
    time_decay.py Half-life weighted
    markov.py     Transition matrix, removal-effect attribution
  compare.py      Side-by-side credit table
  dashboard.py    Streamlit app
  cli.py
data/
  touchpoints.csv 5,000-row synthetic dataset
tests/
```

## On the synthetic dataset

The sample data is generated to have *real* model disagreement — in particular, paid social drives a lot of intermediate touches but rarely the last one, so first-touch and last-touch models will tell different stories about it, and Markov will land somewhere in between. That's the point.

MIT.
