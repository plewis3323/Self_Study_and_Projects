# 5. AI for Science

Machine learning for experimental nuclear and particle physics, then the broader landmarks: neural operators, a physics foundation model, AlphaFold, and a review of scientific discovery.

The heavy-ion papers (Pang et al., Du et al.) are about the QCD equation of state and the order of the QCD transition. That is the physics sPHENIX is built to study. Both papers train on simulations, not on sPHENIX data.

Read top to bottom. Track 1 Foundations is enough background for the first half. Year is the arXiv submission year, or the journal year for the two Nature papers.

## Foundations

- [ ] **Searching for Exotic Particles in High-Energy Physics with Deep Learning.** Pierre Baldi, Peter Sadowski, and Daniel Whiteson. 2014. [arXiv:1402.4735](https://arxiv.org/abs/1402.4735).

  **Why it matters:** A deep network on a Higgs-boson search benchmark, set against the shallow classifiers then standard in collider analyses. The paper that made deep learning a particle-physics method rather than a borrowed computer-science result.

- [ ] **Weakly Supervised Classification in High Energy Physics.** Lucio Mwinmaarong Dery, Benjamin Nachman, Francesco Rubbo, and Ariel Schwartzman. 2017. [arXiv:1702.00414](https://arxiv.org/abs/1702.00414).

  **Why it matters:** Trains a classifier on mixed samples when the signal fraction of each sample is known, but no single event is labeled. Read it as the setup. The next paper is the version that does not need those fractions.

- [ ] **Classification without labels: Learning from mixed samples in high energy physics.** Eric M. Metodiev, Benjamin Nachman, and Jesse Thaler. 2017. [arXiv:1708.02949](https://arxiv.org/abs/1708.02949).

  **Why it matters:** CWoLa. A classifier trained to tell two mixed samples apart will concentrate on the signal-like events if the samples differ only in signal fraction. No signal simulation and no per-event labels. This is the method behind a family of weakly supervised resonance searches.

- [ ] **An equation-of-state-meter of QCD transition from deep learning.** Long-Gang Pang, Kai Zhou, Nan Su et al. 2016. [arXiv:1612.04262](https://arxiv.org/abs/1612.04262).

  **Why it matters:** A network trained on hydrodynamic heavy-ion events, labeled by the QCD equation of state, and asked to recover that equation of state from the final-state particles. Supervised learning on simulated collisions for the heavy-ion question. The labels are from the hydro model, not from data.

- [ ] **Machine learning and the physical sciences.** Giuseppe Carleo, Ignacio Cirac, Kyle Cranmer et al. 2019. [arXiv:1903.10563](https://arxiv.org/abs/1903.10563).

  **Why it matters:** A review of machine learning across the physical sciences as of 2019. Use it as a map, then come back to the collider and heavy-ion papers, which are the part of that map this list develops.

## Core / Intermediate

- [ ] **ParticleNet: Jet Tagging via Particle Clouds.** Huilin Qu and Loukas Gouskos. 2019. [arXiv:1902.08570](https://arxiv.org/abs/1902.08570). Code: [hqucms/ParticleNet](https://github.com/hqucms/ParticleNet).

  **Why it matters:** Tags a jet by treating it as an unordered set of particles, a point cloud, and applying edge convolution. The result does not depend on an arbitrary ordering of the constituents. Jet tagging on the particles themselves, rather than on an image of the jet.

- [ ] **Particle Transformer for Jet Tagging.** Huilin Qu, Congqiao Li, and Sitian Qian. 2022. [arXiv:2202.03772](https://arxiv.org/abs/2202.03772). Code: [jet-universe/particle_transformer](https://github.com/jet-universe/particle_transformer).

  **Why it matters:** The transformer version of the same idea. Attention over the particles in a jet, with pairwise interaction features. The standard transformer baseline for high-performance jet tagging.

- [ ] **CaloFlow: Fast and Accurate Generation of Calorimeter Showers with Normalizing Flows.** Claudius Krause and David Shih. 2021. [arXiv:2106.05285](https://arxiv.org/abs/2106.05285).

  **Why it matters:** A normalizing flow that samples calorimeter showers as a fast stand-in for GEANT4. Unlike the GAN surrogates it compares against, the flow has a tractable likelihood. This is the density-estimator approach to detector simulation.

- [ ] **The frontier of simulation-based inference.** Kyle Cranmer, Johann Brehmer, and Gilles Louppe. 2019. [arXiv:1911.01429](https://arxiv.org/abs/1911.01429).

  **Why it matters:** The map of methods that learn a likelihood, a likelihood ratio, or a posterior from a simulator. Read it before the next paper, and before any analysis whose likelihood is a generator plus a detector simulation rather than a formula.

- [ ] **Automatic Posterior Transformation for Likelihood-Free Inference.** David S. Greenberg, Marcel Nonnenmacher, and Jakob H. Macke. 2019. [arXiv:1905.07488](https://arxiv.org/abs/1905.07488). Code: [mackelab/sbi](https://github.com/mackelab/sbi).

  **Why it matters:** Automatic posterior transformation (APT), a sequential neural posterior estimator. A conditional density model, including a normalizing flow, learns the posterior from simulator draws and can change the proposal as it trains. This is the method class for a posterior when the forward model can only be sampled.

- [ ] **Identifying the nature of the QCD transition in relativistic collision of heavy nuclei with deep learning.** Yi-Lun Du, Kai Zhou, Jan Steinheimer et al. 2019. [arXiv:1910.11530](https://arxiv.org/abs/1910.11530).

  **Why it matters:** Classification rather than regression. Can a network tell a smooth QCD crossover from a first-order transition using the final state of a simulated heavy-ion collision? Pair it with the Pang equation-of-state paper. The events are simulated, not measured.

## Advanced / Frontier

- [ ] **OmniJet-α: The first cross-task foundation model for particle physics.** Joschka Birk, Anna Hallin, and Gregor Kasieczka. 2024. [arXiv:2403.05618](https://arxiv.org/abs/2403.05618).

  **Why it matters:** Pretrains a transformer on tokenized jets and tests whether that pretraining transfers across jet tasks. This is the Track 2 pretrain-then-adapt recipe on particle-physics objects.

- [ ] **Fourier Neural Operator for Parametric Partial Differential Equations.** Zongyi Li, Nikola Kovachki, Kamyar Azizzadenesheli et al. 2020. [arXiv:2010.08895](https://arxiv.org/abs/2010.08895). Code: [neuraloperator/neuraloperator](https://github.com/neuraloperator/neuraloperator).

  **Why it matters:** Learns a map between functions by parameterizing the integral kernel in Fourier space, so the network is not tied to the grid it was trained on. This is the neural-operator paper, for when the thing you want to replace is a PDE solver rather than a classifier.

- [ ] **Highly accurate protein structure prediction with AlphaFold.** John Jumper, Richard Evans, Alexander Pritzel et al. 2021. [doi:10.1038/s41586-021-03819-2](https://doi.org/10.1038/s41586-021-03819-2). Code: [google-deepmind/alphafold](https://github.com/google-deepmind/alphafold).

  **Why it matters:** Predicts a protein's three-dimensional structure from its amino-acid sequence at an accuracy that matched experimental structures in the CASP14 assessment. The landmark of a learned model taking over a scientific inference task that already had a large experimental program, which is the situation in heavy-ion physics as well.

- [ ] **Scientific discovery in the age of artificial intelligence.** Hanchen Wang, Tianfan Fu, Yuanqi Du et al. 2023. [doi:10.1038/s41586-023-06221-2](https://doi.org/10.1038/s41586-023-06221-2).

  **Why it matters:** A Nature review of AI across the scientific loop, from data and simulation through hypothesis and experiment. Read it last. It is the wide-angle picture, and the collider papers are the slice of it that matches this research.
