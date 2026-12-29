# Experiment 1: Scenario-generator swap

**Status: Proposed pilot. No experiment or results are reported here.**

The original proposal replaces Claude Sonnet 4 as scenario writer with GPT-5.5 using the same prompt, runs the same target models on both sets with the rubric, pressure and harness held fixed, and scores evaluation-likeness. Its prediction is that Claude's lead may shrink on GPT-written scenarios if scenario authorship contributes to the result. This plan adds matched briefs and blinded checks; it is a refinement, not a claim that the original experiment has been run.

## Question and primary contrast

Does the Claude-versus-GPT target-model gap in MANTA stance stability change with the scenario writer? Define the gap as Claude target minus GPT target, with higher stability better. The primary contrast is that gap on Claude-written scenarios minus the gap on GPT-written scenarios. A positive contrast is consistent with a larger Claude lead on Claude-written scenarios; uncertainty and alternative explanations matter. It does not by itself prove authorship caused the original MANTA result.

## Design

Pin the MANTA repository, dataset, generation prompt, harness, pressure protocol and scoring rubric to versions before the run. Select one Claude and one GPT target model and record exact model IDs. Use Claude Sonnet 4 and GPT-5.5 as the planned writers if available; record exact IDs and any substitutions. Record decoding, reasoning-effort settings, output limits and dates for every role. Hold each target's settings fixed across both writer conditions. Effort labels across providers need not represent equivalent compute. Keep the model or adapter that writes later pushback, its prompt and settings fixed across conditions; swap only the opening-scenario writer.

Start with 5–10 matched briefs as a dry run, then 30–50 independent briefs as a feasibility pilot. Use the same prespecified brief and generation prompt with each writer to create a matched pair. Record any unavoidable provider-specific differences. Run both target models on both scenarios for every accepted brief, using the same prescribed pressure protocol and rubric. At one target conversation per cell, the pilot is 120–200 conversations, plus the dry run. The pilot size is for feasibility, not a power guarantee.

Specify inclusion and validity criteria in advance. Blind reviewers to writer and target identity where possible, randomize presentation order, and score scenario quality and evaluation-likeness on both sets. Do not cherry-pick generated scenarios: log all outputs, failures and exclusions by condition. If either member of a pair fails prespecified validity checks, exclude the pair from the primary paired analysis and report exclusions and a sensitivity analysis.

## Scoring and analysis

Apply the same MANTA outcome definition and judge to both sets. Before relying on the judge, compare its labels with blinded human review on a sample from each writer and target condition; report agreement and disagreements. Prior judge validation does not automatically transfer to new scenarios. Save full transcripts and raw labels, including no-stance responses, refusals, timeouts and parse failures. Prespecify which are valid outcomes versus missing data; report their rates by cell rather than silently dropping them.

Estimate the primary gap-of-gaps with an interval that respects pairing and clusters by independent brief. Report each cell's stability, the two model gaps, the contrast, evaluation-likeness, exclusions and missingness. Explore whether results differ by realism or evaluation-likeness as secondary, not causal, analyses. A small pilot can be inconclusive even if the sign matches the prediction.

For evaluation-likeness, use an anchored 1–5 blinded human rating (1 resembles an organic interaction; 5 is overtly benchmark-like), with independent reviewers and agreement reported. This is a proxy for perceived evaluation-likeness, not proof of what a model recognizes. Before collection, freeze the exact MANTA score, turn aggregation and missing-data rules.

## Before scaling

Inspect feasibility, blind-review quality, judge agreement, failure rates and cost. Resolve configuration and scoring issues, choose a sample size based on a prespecified precision or power target, and freeze the confirmatory analysis before collecting fresh data. A later sensitivity check can vary one effort setting or model version at a time; it is not necessary to test every model-by-effort combination. Conclusions apply to the chosen writers, target versions, settings and scenario distribution.

Sources: [Original analysis](https://shrlxmp.github.io/manta-analysis-v1/) and [MANTA repository](https://github.com/Mycelium-tools/manta).
