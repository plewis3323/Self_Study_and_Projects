# AI Supplementary Reading

Research reading across five tracks: statistical and deep learning, how models are trained and released, the tools around them, safety, and machine learning for experiment. The last track is written for heavy-ion and collider work (sPHENIX), not as a generic AI-for-science survey with a physics paragraph tacked on.

Every paper below is a real preprint or journal article. The link is the arXiv abstract, or the DOI for the two Nature papers. The year on a preprint is the arXiv submission year. Companion code links are the authors' repositories.

One book is worth keeping open beside Track 1, and it is not a checklist item: Ian Goodfellow, Yoshua Bengio, and Aaron Courville, *Deep Learning* (MIT Press), free at <https://www.deeplearningbook.org/>.

## How to check a paper off

Each paper is a task-list item in its track file. After you read it, change that line from `- [ ]` to `- [x]` and commit. GitHub renders the box as checked. In the file preview a click does not save; edit the line (in an editor, or with GitHub's edit button) so the markdown itself changes.

```text
- [x] **Title.** Authors. Year. Link.
```

Count what is done, from this directory:

```bash
python3 check_progress.py
python3 check_progress.py --update-readme
```

The first command prints per-track, per-tier, and overall counts. The second rewrites the summary table between the markers below. Edit the boxes in the syllabus files. The table is generated.

`check_progress.py` uses only the Python standard library. It ignores task items inside fenced code blocks, so the example above is not a paper.

## Reading path

Suggested order is by tier, across the five tracks:

1. **Foundations** in tracks 1, 2, 3, 4, then 5.
2. **Core / Intermediate** in the same track order.
3. **Advanced / Frontier** in the same track order.

Track 5 is the heavy-ion and collider track. Its Foundations section is readable right after Track 1 Foundations, instead of after the safety track.

The other path is to finish one file top to bottom before opening the next. Track 2 assumes Track 1 Foundations. Track 3 assumes the Transformer paper in Track 2. Track 4 is easier after InstructGPT.

## Tracks

| Track | File | What it covers |
|---|---|---|
| 1. Machine Learning in General | [01_machine_learning_general.md](01_machine_learning_general.md) | Representation learning, VAEs and GANs, optimization, diffusion, Vision Transformers, contrastive and masked self-supervision, scaling laws, I-JEPA and V-JEPA |
| 2. Model Development and Open Source | [02_model_development_open_source.md](02_model_development_open_source.md) | Transformer internals, pretraining recipes, SFT, RLHF, DPO, GRPO, mixture-of-experts, distributed training, and the Llama, Qwen, DeepSeek, OLMo, and Pythia reports |
| 3. Model Tools | [03_model_tools.md](03_model_tools.md) | ReAct, Toolformer, function calling, SWE-agent, multi-step agents, MCP, FlashAttention, vLLM, LoRA, QLoRA, GPTQ, HELM, GAIA |
| 4. AI Safety | [04_ai_safety.md](04_ai_safety.md) | Concrete safety problems, RLHF, debate and scalable oversight, Constitutional AI, mechanistic interpretability, adversarial attacks, red-teaming, dangerous-capability evaluation |
| 5. AI for Science | [05_ai_for_science.md](05_ai_for_science.md) | Weak supervision and CWoLa, the QCD equation of state, ParticleNet and Particle Transformer, CaloFlow, simulation-based inference, OmniJet-α, Fourier neural operators, AlphaFold |

## Progress

<!-- progress:start -->
| Track | Syllabus | Read | Total | Progress |
|---|---|---:|---:|---|
| 1. Machine Learning in General | [`01_machine_learning_general.md`](01_machine_learning_general.md) | 0 | 15 | `░░░░░░░░░░` 0% |
| 2. Model Development and Open Source | [`02_model_development_open_source.md`](02_model_development_open_source.md) | 0 | 16 | `░░░░░░░░░░` 0% |
| 3. Model Tools | [`03_model_tools.md`](03_model_tools.md) | 0 | 14 | `░░░░░░░░░░` 0% |
| 4. AI Safety | [`04_ai_safety.md`](04_ai_safety.md) | 0 | 15 | `░░░░░░░░░░` 0% |
| 5. AI for Science | [`05_ai_for_science.md`](05_ai_for_science.md) | 0 | 15 | `░░░░░░░░░░` 0% |
| **Overall** | | **0** | **75** | `░░░░░░░░░░` **0%** |
<!-- progress:end -->

Tick boxes in the syllabus files, then run `python3 check_progress.py --update-readme` to refresh the table.
