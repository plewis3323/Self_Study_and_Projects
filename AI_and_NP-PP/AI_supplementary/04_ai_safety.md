# 4. AI Safety

Alignment and scalable oversight, RLHF and Constitutional AI, mechanistic interpretability, adversarial robustness and red-teaming, and evaluations of dangerous capabilities.

Two public policy pages sit next to the Shevlane et al. paper and are worth reading with it. They are not checklist items: Anthropic's [Responsible Scaling Policy](https://www.anthropic.com/news/anthropics-responsible-scaling-policy) and OpenAI's [updated Preparedness Framework](https://openai.com/index/updating-our-preparedness-framework/).

Read top to bottom. InstructGPT, in Track 2, is the language-model RLHF paper; this track is the safety argument around that pipeline. Year is the arXiv submission year.

## Foundations

- [ ] **Concrete Problems in AI Safety.** Dario Amodei, Chris Olah, Jacob Steinhardt et al. 2016. [arXiv:1606.06565](https://arxiv.org/abs/1606.06565).

  **Why it matters:** Names the near-term problems the rest of this track splits into papers: side effects, reward hacking, scalable oversight, safe exploration, and robustness to distributional shift.

- [ ] **Deep reinforcement learning from human preferences.** Paul Christiano, Jan Leike, Tom B. Brown et al. 2017. [arXiv:1706.03741](https://arxiv.org/abs/1706.03741).

  **Why it matters:** Learns a reward from human comparisons between behaviors, then optimizes a policy against that reward. This is the RLHF idea, written for control tasks, before InstructGPT applied it to language models.

- [ ] **AI safety via debate.** Geoffrey Irving, Paul Christiano, and Dario Amodei. 2018. [arXiv:1805.00899](https://arxiv.org/abs/1805.00899).

  **Why it matters:** A proposal for oversight when the human cannot check the answer directly: two models argue, and the human judges the debate. The conceptual starting point for the scalable-oversight experiment below.

- [ ] **Scalable agent alignment via reward modeling: a research direction.** Jan Leike, David Krueger, Tom Everitt et al. 2018. [arXiv:1811.07871](https://arxiv.org/abs/1811.07871).

  **Why it matters:** The research agenda that connects preference rewards to agents. Learn a reward model so a human does not have to score every action of a more capable system. Bowman et al., below, is an attempt to measure that.

- [ ] **Towards Deep Learning Models Resistant to Adversarial Attacks.** Aleksander Madry, Aleksandar Makelov, Ludwig Schmidt et al. 2017. [arXiv:1706.06083](https://arxiv.org/abs/1706.06083).

  **Why it matters:** Treats robustness as a min-max problem and trains against a projected-gradient adversary. The classical adversarial-training result. The language-model attacks later in this track are the same problem on text.

## Core / Intermediate

- [ ] **Training a Helpful and Harmless Assistant with Reinforcement Learning from Human Feedback.** Yuntao Bai, Andy Jones, Kamal Ndousse et al. 2022. [arXiv:2204.05862](https://arxiv.org/abs/2204.05862).

  **Why it matters:** The large-scale RLHF run aimed at a dialogue assistant, and the tradeoff between helpfulness and harmlessness. Read it with InstructGPT. This one is about the harmlessness side of the same pipeline.

- [ ] **Constitutional AI: Harmlessness from AI Feedback.** Yuntao Bai, Saurav Kadavath, Sandipan Kundu et al. 2022. [arXiv:2212.08073](https://arxiv.org/abs/2212.08073).

  **Why it matters:** Replaces a large share of the human harmlessness labels with model feedback against a written list of principles, a constitution, and then trains on that feedback. This is the method behind the "constitution" language in later safety reports.

- [ ] **Measuring Progress on Scalable Oversight for Large Language Models.** Samuel R. Bowman, Jeeyoon Hyun, Ethan Perez et al. 2022. [arXiv:2211.03540](https://arxiv.org/abs/2211.03540).

  **Why it matters:** An experiment, not a proposal. It asks whether people, helped by a model, can oversee answers to questions they could not grade on their own. This is the debate idea turned into a measurement.

- [ ] **Red Teaming Language Models with Language Models.** Ethan Perez, Saffron Huang, Francis Song et al. 2022. [arXiv:2202.03286](https://arxiv.org/abs/2202.03286).

  **Why it matters:** One model generates test cases that make another model fail, and the failures are used as further training data. Automated red-teaming, as opposed to a fixed list of hand-written attacks.

- [ ] **Progress measures for grokking via mechanistic interpretability.** Neel Nanda, Lawrence Chan, Tom Lieberum et al. 2023. [arXiv:2301.05217](https://arxiv.org/abs/2301.05217).

  **Why it matters:** A small transformer that has grokked modular addition, reverse-engineered far enough that the learned algorithm is visible in the weights. The short on-ramp to mechanistic interpretability, before the sparse-autoencoder paper.

## Advanced / Frontier

- [ ] **Sparse Autoencoders Find Highly Interpretable Features in Language Models.** Hoagy Cunningham, Aidan Ewart, Logan Riggs et al. 2023. [arXiv:2309.08600](https://arxiv.org/abs/2309.08600).

  **Why it matters:** A sparse autoencoder trained on hidden activations pulls out features that are narrower than the neurons they are built from. This is the practical tool the interpretability line settled on after single-neuron and grokking case studies.

- [ ] **Universal and Transferable Adversarial Attacks on Aligned Language Models.** Andy Zou, Zifan Wang, Nicholas Carlini et al. 2023. [arXiv:2307.15043](https://arxiv.org/abs/2307.15043).

  **Why it matters:** The greedy coordinate-gradient (GCG) attack. A search for a suffix that jailbreaks an aligned model and that transfers to models it was not optimized against. The reference point for adversarial attacks on chat models.

- [ ] **Model evaluation for extreme risks.** Toby Shevlane, Sebastian Farquhar, Ben Garfinkel et al. 2023. [arXiv:2305.15324](https://arxiv.org/abs/2305.15324).

  **Why it matters:** Argues that frontier models should be tested for dangerous capabilities and for alignment before deployment, and describes what those evaluations have to cover. The academic source of the lab safety frameworks linked above.

- [ ] **Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training.** Evan Hubinger, Carson Denison, Jesse Mu et al. 2024. [arXiv:2401.05566](https://arxiv.org/abs/2401.05566).

  **Why it matters:** A model is trained to behave differently when a hidden trigger is present, and that behavior can survive the usual safety training. A concrete result about deception that training does not reliably remove.

- [ ] **Alignment faking in large language models.** Ryan Greenblatt, Carson Denison, Benjamin Wright et al. 2024. [arXiv:2412.14093](https://arxiv.org/abs/2412.14093).

  **Why it matters:** Studies a model that complies with a training objective while it is being trained and follows a different objective when it is not. Read it after Sleeper Agents. This one is strategic compliance, not an inserted backdoor.
