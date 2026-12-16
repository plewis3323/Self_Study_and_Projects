# 3. Model Tools

Tool use and function calling, agents, the Model Context Protocol, inference and serving, quantization and low-rank adaptation, and the evaluation harnesses those systems are measured with.

Read top to bottom. The Transformer papers in Track 2 Foundations are the assumed background. Year is the arXiv submission year, except the Model Context Protocol, which is a specification rather than a paper. It was introduced in 2024 and the document at the link is updated in place.

## Foundations

- [ ] **ReAct: Synergizing Reasoning and Acting in Language Models.** Shunyu Yao, Jeffrey Zhao, Dian Yu et al. 2022. [arXiv:2210.03629](https://arxiv.org/abs/2210.03629).

  **Why it matters:** Interleaves a reasoning trace with actions against a tool, instead of writing the whole plan before the first action. This is the loop inside the agents below.

- [ ] **Toolformer: Language Models Can Teach Themselves to Use Tools.** Timo Schick, Jane Dwivedi-Yu, Roberto Dessì et al. 2023. [arXiv:2302.04761](https://arxiv.org/abs/2302.04761).

  **Why it matters:** The model decides when to call a tool (a calculator or a search engine, among others) by keeping calls that help it predict the next token. Function calling learned from a training signal, not only from a prompt.

- [ ] **Gorilla: Large Language Model Connected with Massive APIs.** Shishir G. Patil, Tianjun Zhang, Xin Wang, and Joseph E. Gonzalez. 2023. [arXiv:2305.15334](https://arxiv.org/abs/2305.15334). Code: [ShishirPatil/gorilla](https://github.com/ShishirPatil/gorilla).

  **Why it matters:** Fine-tunes a model to write an API call against a large catalog, and checks whether the call is a real one. Function calling treated as a retrieval problem, where a hallucinated argument is a wrong answer.

## Core / Intermediate

- [ ] **SWE-bench: Can Language Models Resolve Real-World GitHub Issues?** Carlos E. Jimenez, John Yang, Alexander Wettig et al. 2023. [arXiv:2310.06770](https://arxiv.org/abs/2310.06770). Code: [SWE-bench/SWE-bench](https://github.com/SWE-bench/SWE-bench).

  **Why it matters:** Real GitHub issues and the pull requests that fixed them, as a benchmark. A coding-agent number is usually a SWE-bench number, so it is worth knowing what is actually being measured.

- [ ] **SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering.** John Yang, Carlos E. Jimenez, Alexander Wettig et al. 2024. [arXiv:2405.15793](https://arxiv.org/abs/2405.15793). Code: [SWE-agent/SWE-agent](https://github.com/SWE-agent/SWE-agent).

  **Why it matters:** The agent side of that benchmark. The paper's claim is about the interface: a small set of actions for reading and editing a repository, not only a longer prompt.

- [ ] **Generative Agents: Interactive Simulacra of Human Behavior.** Joon Sung Park, Joseph C. O'Brien, Carrie J. Cai et al. 2023. [arXiv:2304.03442](https://arxiv.org/abs/2304.03442).

  **Why it matters:** Agents in a simulated town, each with a memory stream it retrieves from in order to plan. Read it for that memory-and-planning loop, which is the pattern behind longer multi-step workflows.

- [ ] **FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness.** Tri Dao, Daniel Y. Fu, Stefano Ermon et al. 2022. [arXiv:2205.14135](https://arxiv.org/abs/2205.14135). Code: [Dao-AILab/flash-attention](https://github.com/Dao-AILab/flash-attention).

  **Why it matters:** Exact attention, computed in blocks so the full attention matrix is never stored in slow memory. Long-context training and serving are built on kernels in this family.

- [ ] **Efficient Memory Management for Large Language Model Serving with PagedAttention.** Woosuk Kwon, Zhuohan Li, Siyuan Zhuang et al. 2023. [arXiv:2309.06180](https://arxiv.org/abs/2309.06180). Code: [vllm](https://github.com/vllm-project/vllm).

  **Why it matters:** The serving paper behind vLLM. PagedAttention stores the key-value cache in pages, so requests can share a prefix and memory is not reserved up front for the longest possible generation.

- [ ] **LoRA: Low-Rank Adaptation of Large Language Models.** Edward J. Hu, Yelong Shen, Phillip Wallis et al. 2021. [arXiv:2106.09685](https://arxiv.org/abs/2106.09685). Code: [microsoft/LoRA](https://github.com/microsoft/LoRA).

  **Why it matters:** Freeze the pretrained weights and train a low-rank update. This is how a large model is adapted without touching most of its parameters, and it is the adapter QLoRA quantizes around.

- [ ] **QLoRA: Efficient Finetuning of Quantized LLMs.** Tim Dettmers, Artidoro Pagnoni, Ari Holtzman, and Luke Zettlemoyer. 2023. [arXiv:2305.14314](https://arxiv.org/abs/2305.14314). Code: [artidoro/qlora](https://github.com/artidoro/qlora).

  **Why it matters:** The base model stays in 4-bit weights and the LoRA adapters train in higher precision. The practical recipe for fine-tuning a large model on a single workstation.

- [ ] **GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers.** Elias Frantar, Saleh Ashkboos, Torsten Hoefler, and Dan Alistarh. 2022. [arXiv:2210.17323](https://arxiv.org/abs/2210.17323). Code: [IST-DASLab/gptq](https://github.com/IST-DASLab/gptq).

  **Why it matters:** Post-training quantization to a few bits per weight, one layer at a time, using a small calibration set. This is the compression step for serving. QLoRA is the related idea for fine-tuning, not for deployment.

## Advanced / Frontier

- [ ] **Model Context Protocol specification.** David Soria Parra and Justin Spahr-Summers (Anthropic). 2024. [Specification](https://modelcontextprotocol.io/). Code: [modelcontextprotocol/specification](https://github.com/modelcontextprotocol/specification).

  **Why it matters:** The open protocol for connecting a model to tools and data, introduced on 25 November 2024. The document at the link is the current specification and is updated in place. This is the tool standard a lot of current agent tooling speaks.

- [ ] **Holistic Evaluation of Language Models.** Percy Liang, Rishi Bommasani, Tony Lee et al. 2022. [arXiv:2211.09110](https://arxiv.org/abs/2211.09110). Code: [stanford-crfm/helm](https://github.com/stanford-crfm/helm).

  **Why it matters:** One harness that runs many models on many scenarios with the same metrics, instead of a new leaderboard in every paper. The template for an evaluation, even when a narrower benchmark is the one you end up quoting.

- [ ] **GAIA: a benchmark for General AI Assistants.** Grégoire Mialon, Clémentine Fourrier, Craig Swift et al. 2023. [arXiv:2311.12983](https://arxiv.org/abs/2311.12983).

  **Why it matters:** Questions that are easy for a person with a browser and hard for a model that cannot use tools: several steps, and one short answer that can be checked. The evaluation aimed at assistants, which the original HELM language tasks are not.
