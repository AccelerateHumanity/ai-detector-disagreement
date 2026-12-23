# AI Detector Disagreement: 7 detectors, 330 humanized texts

Seven well-known AI detectors scored the same 330 AI-written texts, each rewritten by one of 10 "humanizer" tools.
**On 268 of 330 texts (81%), at least one detector called the text human while another called it AI.**

| Detector | Called the text human (score >= 0.5) |
|---|---|
| QuillBot | 81% |
| Grammarly | 79% |
| Copyleaks | 69% |
| GPTZero | 42% |
| Pangram | 35% |
| Originality.ai | 20% |
| ZeroGPT | 9% |

- All seven agreed the text was AI on 43 texts (13%); all seven called it human on 19 (6%).
- On 76% of texts, one detector was at least 80% sure the text was human while another was at least 80% sure it was AI.
- The split holds at other cutoffs: 77% to 84% of texts split the detectors at cutoffs from 0.2 to 0.8.

Write-up: [Why AI detectors disagree](https://endschool.today/ai-detectors-disagree) · Also on [Hugging Face](https://huggingface.co/datasets/HarleyChu/ai-detector-disagreement)

## Files

- `disagreement_per_text.csv`: one row per text: test id, humanizer, the 7 detector scores (chance the text is human: 1 = human, 0 = AI), and whether the detectors split at the 0.5 cutoff.
- `cutoff_sweep.csv`: share of texts that split the detectors at each cutoff from 0.1 to 0.9.
- `analysis.py`: reproduces every number above from the source data.

## Source and license

Scores come from the [AI Humanizer Benchmark](https://github.com/AIHumanizerBenchmark/AIHumanizerBenchmark), December 2026 cycle (33 texts x 10 humanizers x 7 detectors), licensed CC BY 4.0. The benchmark is run by the people who build UndetectedGPT, one of the 10 humanizers. This derived dataset is also CC BY 4.0. The 0.5 cutoff and the analysis are ours.

## Limits

- No human-written texts are in this set, so it says nothing about false accusations of human writing.
- These are AI texts deliberately rewritten to avoid detection; the rates do not describe ordinary student writing.
- Each vendor may apply its own threshold in its product; we report a range of cutoffs for that reason.

## Disclosure

Published by [EndSchool](https://endschool.today), which makes an AI humanizer and an [AI detector](https://endschool.today/detector). EndSchool was not one of the 10 humanizers in this data.

## Citation

```
@misc{endschool2026detectordisagreement,
  title  = {AI Detector Disagreement: 7 detectors, 330 humanized texts},
  author = {EndSchool},
  year   = {2026},
  url    = {https://endschool.today/ai-detectors-disagree},
  note   = {Derived from the AI Humanizer Benchmark, December 2026 cycle, CC BY 4.0}
}
```
