# 1. Machine Learning in General

Statistical and deep learning, representation learning, optimization, scaling, and self-supervised predictive models, including joint-embedding predictive architectures (JEPA). Read top to bottom.

Change `- [ ]` to `- [x]` on a paper's line after you read it. The note under a paper is a reason to read it, not a substitute.

Year is the arXiv submission year.

## Foundations

- [ ] **Representation Learning: A Review and New Perspectives.** Yoshua Bengio, Aaron Courville, and Pascal Vincent. 2012. [arXiv:1206.5538](https://arxiv.org/abs/1206.5538).

  **Why it matters:** The review that separates features you design from features a model learns. That split is the frame for pretraining, self-supervision, and the jet representations in Track 5.

- [ ] **Auto-Encoding Variational Bayes.** Diederik P Kingma and Max Welling. 2013. [arXiv:1312.6114](https://arxiv.org/abs/1312.6114).

  **Why it matters:** Introduces the variational autoencoder and the reparameterization trick that lets a deep latent-variable model train by ordinary gradients. The same density-estimation goal shows up again in the calorimeter flows.

- [ ] **Generative Adversarial Networks.** Ian J. Goodfellow, Jean Pouget-Abadie, Mehdi Mirza et al. 2014. [arXiv:1406.2661](https://arxiv.org/abs/1406.2661).

  **Why it matters:** The generator-versus-discriminator game. Early fast calorimeter simulators used this objective; CaloFlow, in Track 5, is the later comparison that argues for a tractable likelihood instead.

- [ ] **Adam: A Method for Stochastic Optimization.** Diederik P. Kingma and Jimmy Ba. 2014. [arXiv:1412.6980](https://arxiv.org/abs/1412.6980).

  **Why it matters:** The adaptive optimizer almost every network in this list was trained with. Worth reading once so learning-rate schedules and training instability are not black boxes.

- [ ] **Deep Residual Learning for Image Recognition.** Kaiming He, Xiangyu Zhang, Shaoqing Ren, and Jian Sun. 2015. [arXiv:1512.03385](https://arxiv.org/abs/1512.03385).

  **Why it matters:** Residual connections are what made very deep networks trainable. The skip connection inside a Transformer block is the same idea.

## Core / Intermediate

- [ ] **Denoising Diffusion Probabilistic Models.** Jonathan Ho, Ajay Jain, and Pieter Abbeel. 2020. [arXiv:2006.11239](https://arxiv.org/abs/2006.11239).

  **Why it matters:** The paper that made denoising diffusion a practical generative model. A large share of later high-fidelity generators train with this objective, or with a close score-based relative.

- [ ] **An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale.** Alexey Dosovitskiy, Lucas Beyer, Alexander Kolesnikov et al. 2020. [arXiv:2010.11929](https://arxiv.org/abs/2010.11929).

  **Why it matters:** A plain Transformer on image patches, with no convolutional backbone, matches convolutional nets when the data is large enough. DINO, JEPA, and the particle transformers are this architecture family.

- [ ] **A Simple Framework for Contrastive Learning of Visual Representations.** Ting Chen, Simon Kornblith, Mohammad Norouzi, and Geoffrey Hinton. 2020. [arXiv:2002.05709](https://arxiv.org/abs/2002.05709).

  **Why it matters:** SimCLR. Two augmented views of the same example should match, and other examples should not. This is the contrastive baseline the joint-embedding papers below are written against.

- [ ] **Emerging Properties in Self-Supervised Vision Transformers.** Mathilde Caron, Hugo Touvron, Ishan Misra et al. 2021. [arXiv:2104.14294](https://arxiv.org/abs/2104.14294).

  **Why it matters:** DINO. Self-distillation on a Vision Transformer, with no negative pairs. The attention maps pick out objects even though the training signal never mentions them. This is the step from contrastive learning to the joint-embedding models.

- [ ] **Masked Autoencoders Are Scalable Vision Learners.** Kaiming He, Xinlei Chen, Saining Xie et al. 2021. [arXiv:2111.06377](https://arxiv.org/abs/2111.06377).

  **Why it matters:** Mask most of the image and reconstruct the pixels. The vision analogue of masked-token pretraining, and the comparison point for JEPA, which predicts representations instead of pixels.

## Advanced / Frontier

- [ ] **Scaling Laws for Neural Language Models.** Jared Kaplan, Sam McCandlish, Tom Henighan et al. 2020. [arXiv:2001.08361](https://arxiv.org/abs/2001.08361).

  **Why it matters:** The empirical power laws relating loss to parameters, data, and compute. This is the plot used to decide whether a bigger model is worth the training run.

- [ ] **Training Compute-Optimal Large Language Models.** Jordan Hoffmann, Sebastian Borgeaud, Arthur Mensch et al. 2022. [arXiv:2203.15556](https://arxiv.org/abs/2203.15556).

  **Why it matters:** The Chinchilla result. For a fixed compute budget the earlier scaling laws produced models that were too big and under-trained. Later open-model reports use this when they choose how much data to train on.

- [ ] **Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture.** Mahmoud Assran, Quentin Duval, Ishan Misra et al. 2023. [arXiv:2301.08243](https://arxiv.org/abs/2301.08243). Code: [facebookresearch/ijepa](https://github.com/facebookresearch/ijepa).

  **Why it matters:** I-JEPA. From one context block, predict the representations of masked target blocks in the same image, with no pixel reconstruction and no hand-built negatives. This is the joint-embedding predictive architecture worked out for images.

- [ ] **Revisiting Feature Prediction for Learning Visual Representations from Video.** Adrien Bardes, Quentin Garrido, Jean Ponce et al. 2024. [arXiv:2404.08471](https://arxiv.org/abs/2404.08471). Code: [facebookresearch/jepa](https://github.com/facebookresearch/jepa).

  **Why it matters:** Introduces V-JEPA, trained only by predicting masked video features: no pretrained image encoder, no text, no negative pairs, and no pixel reconstruction. A frozen backbone from that objective transfers to both motion and appearance tasks.

- [ ] **DINOv2: Learning Robust Visual Features without Supervision.** Maxime Oquab, Timothée Darcet, Théo Moutakanni et al. 2023. [arXiv:2304.07193](https://arxiv.org/abs/2304.07193). Code: [facebookresearch/dinov2](https://github.com/facebookresearch/dinov2).

  **Why it matters:** Scales the DINO objective with a curated data pipeline. The practical reference for self-supervised pretraining followed by a frozen backbone, rather than fine-tuning the whole network for every task.
