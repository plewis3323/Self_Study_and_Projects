# 2. Model Development and Open Source

How a modern language model is actually built: the Transformer and the pieces inside it, pretraining recipes, post-training (supervised fine-tuning, RLHF, DPO, and reinforcement learning on verifiable tasks, including GRPO), mixture-of-experts, distributed training, and the open reports that write the recipe down (Llama, Qwen, DeepSeek, OLMo, Pythia).

Read top to bottom. Track 1 Foundations is the assumed background. Year is the arXiv submission year.

## Foundations

- [ ] **Attention Is All You Need.** Ashish Vaswani, Noam Shazeer, Niki Parmar et al. 2017. [arXiv:1706.03762](https://arxiv.org/abs/1706.03762).

  **Why it matters:** The Transformer. Every model in the rest of this track is this architecture plus a training recipe. Read it for self-attention, multi-head attention, and the encoder–decoder layout before the later papers strip it down to a decoder only.

- [ ] **RoFormer: Enhanced Transformer with Rotary Position Embedding.** Jianlin Su, Yu Lu, Shengfeng Pan et al. 2021. [arXiv:2104.09864](https://arxiv.org/abs/2104.09864).

  **Why it matters:** Rotary position embeddings. Attention depends on the relative offset of two tokens through a rotation. This is the position encoding used in the Llama, Qwen, and DeepSeek models in the frontier section.

- [ ] **Language Models are Few-Shot Learners.** Tom B. Brown, Benjamin Mann, Nick Ryder et al. 2020. [arXiv:2005.14165](https://arxiv.org/abs/2005.14165).

  **Why it matters:** GPT-3. A large decoder-only Transformer, trained only to predict the next token, follows new tasks from a few examples in the prompt and no gradient update. This is the pretraining result the later alignment papers start from.

- [ ] **Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer.** Colin Raffel, Noam Shazeer, Adam Roberts et al. 2019. [arXiv:1910.10683](https://arxiv.org/abs/1910.10683).

  **Why it matters:** T5. Every task is cast as text-to-text, and the paper measures the pretraining recipe itself: the C4 corpus, span corruption, model size, and compute. The best single experimental paper on how a pretraining run is chosen.

- [ ] **Megatron-LM: Training Multi-Billion Parameter Language Models Using Model Parallelism.** Mohammad Shoeybi, Mostofa Patwary, Raul Puri et al. 2019. [arXiv:1909.08053](https://arxiv.org/abs/1909.08053). Code: [NVIDIA/Megatron-LM](https://github.com/NVIDIA/Megatron-LM).

  **Why it matters:** Model parallelism inside one Transformer layer, splitting the large matrix multiplies across GPUs. This is half of how a model that does not fit on one device gets trained. ZeRO, next tier, is the other half.

## Core / Intermediate

- [ ] **ZeRO: Memory Optimizations Toward Training Trillion Parameter Models.** Samyam Rajbhandari, Jeff Rasley, Olatunji Ruwase, and Yuxiong He. 2019. [arXiv:1910.02054](https://arxiv.org/abs/1910.02054). Code: [DeepSpeed](https://github.com/microsoft/DeepSpeed).

  **Why it matters:** Partitions optimizer states, gradients, and parameters across data-parallel ranks, so training does not keep a full replica on every GPU. Megatron plus ZeRO is the basic distributed-training picture.

- [ ] **Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer.** Noam Shazeer, Azalia Mirhoseini, Krzysztof Maziarz et al. 2017. [arXiv:1701.06538](https://arxiv.org/abs/1701.06538).

  **Why it matters:** A learned gate sends each input to a few expert subnetworks, so the model can be large while each example only pays for the experts it uses. The Qwen2 mixture-of-experts model and DeepSeek-V3 are this idea at modern scale.

- [ ] **Training language models to follow instructions with human feedback.** Long Ouyang, Jeff Wu, Xu Jiang et al. 2022. [arXiv:2203.02155](https://arxiv.org/abs/2203.02155).

  **Why it matters:** InstructGPT. The original post-training stack: supervised fine-tuning on demonstrations, a reward model from human comparisons, then reinforcement learning against that reward. Later methods replace one of these stages. They do not skip the problem this paper posed.

- [ ] **Direct Preference Optimization: Your Language Model is Secretly a Reward Model.** Rafael Rafailov, Archit Sharma, Eric Mitchell et al. 2023. [arXiv:2305.18290](https://arxiv.org/abs/2305.18290).

  **Why it matters:** DPO. The same preference pairs update the policy directly, with a closed-form objective, and without fitting a reward model or running a reinforcement-learning loop. A widely used replacement for the RL stage of InstructGPT.

- [ ] **DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models.** Zhihong Shao, Peiyi Wang, Qihao Zhu et al. 2024. [arXiv:2402.03300](https://arxiv.org/abs/2402.03300). Code: [DeepSeek-Math](https://github.com/deepseek-ai/DeepSeek-Math).

  **Why it matters:** Introduces Group Relative Policy Optimization (GRPO). A group of sampled answers is scored, and the policy is updated from their relative rewards, without a separate value-function critic. Read it immediately before DeepSeek-R1.

## Advanced / Frontier

- [ ] **Pythia: A Suite for Analyzing Large Language Models Across Training and Scaling.** Stella Biderman, Hailey Schoelkopf, Quentin Anthony et al. 2023. [arXiv:2304.01373](https://arxiv.org/abs/2304.01373). Code: [EleutherAI/pythia](https://github.com/EleutherAI/pythia).

  **Why it matters:** Sixteen models from 70M to 12B parameters, trained on the same public data in the same order, with 154 saved checkpoints each and the code to rebuild the dataloader. The suite to use when the question is how a behavior appears during training.

- [ ] **OLMo: Accelerating the Science of Language Models.** Dirk Groeneveld, Iz Beltagy, Pete Walsh et al. 2024. [arXiv:2402.00838](https://arxiv.org/abs/2402.00838). Code: [allenai/OLMo](https://github.com/allenai/OLMo).

  **Why it matters:** Released with the weights, the training data, and the training and evaluation code, not weights alone. The paper's point is that those three together are what make a model something you can study.

- [ ] **The Llama 3 Herd of Models.** Aaron Grattafiori, Abhimanyu Dubey, Abhinav Jauhri et al. 2024. [arXiv:2407.21783](https://arxiv.org/abs/2407.21783). Code: [meta-llama/llama3](https://github.com/meta-llama/llama3).

  **Why it matters:** The public write-up of a full modern stack: a dense Transformer up to 405B parameters, a context window up to 128K tokens, pretrained and post-trained releases, tool use, and Llama Guard 3. Use it as the template for what an open model report contains.

- [ ] **Qwen2 Technical Report.** An Yang, Baosong Yang, Binyuan Hui et al. 2024. [arXiv:2407.10671](https://arxiv.org/abs/2407.10671). Code: [QwenLM/Qwen2](https://github.com/QwenLM/Qwen2).

  **Why it matters:** A second, independent open blueprint. Dense models and a mixture-of-experts model, from 0.5B to 72B parameters, in base and instruction-tuned versions. Read it next to Llama 3 and compare what each report chooses to disclose.

- [ ] **DeepSeek-V3 Technical Report.** DeepSeek-AI, Aixin Liu, Bei Feng et al. 2024. [arXiv:2412.19437](https://arxiv.org/abs/2412.19437). Code: [DeepSeek-V3](https://github.com/deepseek-ai/DeepSeek-V3).

  **Why it matters:** A mixture-of-experts model with 671B total parameters and 37B active per token, using multi-head latent attention, pretrained on 14.8 trillion tokens, then supervised-fine-tuned and trained with reinforcement learning. This is the architecture report. The reasoning post-training is the next paper.

- [ ] **DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning.** DeepSeek-AI, Daya Guo, Dejian Yang et al. 2025. [arXiv:2501.12948](https://arxiv.org/abs/2501.12948). Code: [DeepSeek-R1](https://github.com/deepseek-ai/DeepSeek-R1).

  **Why it matters:** Reinforcement learning on tasks whose answers can be checked (mathematics, coding competitions, STEM), without human-written reasoning traces. Read it next to DeepSeekMath, which introduced GRPO for training on checkable answers.
