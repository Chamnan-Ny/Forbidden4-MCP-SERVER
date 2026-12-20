# DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DBE2BD5B2DCD39A4`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/ApoorvCTF/2025/ai/Crime_Coefficient_GRPO_s_Hidden_Verdict/Deepseek_paper.pdf
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/ApoorvCTF/2025/ai/Crime_Coefficient_GRPO_s_Hidden_Verdict/Deepseek_paper.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Ctfs
**Difficulty:** 

## Description

• Reasoning tasks : (1) DeepSeek-R1 achieves a score of 79.8% Pass@1 on AIME 2024, slightly surpassing OpenAI-o1-1217. On MATH-500, it attains an impressive score of 97.3%, performing on par with OpenAI-o1-1217 and significantly outperforming other models. (2) On coding-related tasks, DeepSeek-R1 demonstrates expert level in code competition tasks, as it achieves 2,029 Elo rating on Codeforces outperforming 96.3% human participants in the competition. For engineering-related tasks, DeepSeek-R1 performs slightly better than DeepSeek-V3, which could help developers in real world tasks. • Knowledge : On benchmarks such as MMLU, MMLU-Pro, and GPQA Diamond, DeepSeek- R1 achieves outstanding results, significantly outperforming DeepSeek-V3 with scores of 90.8% on MMLU, 84.0% on MMLU-Pro, and 71.5% on GPQA Diamond. While its performance is slightly below that of OpenAI-o1-1217 on these benchmar

## Concept

• Reasoning tasks : (1) DeepSeek-R1 achieves a score of 79.8% Pass@1 on AIME 2024, slightly surpassing OpenAI-o1-1217. On MATH-500, it attains an impressive score of 97.3%, performing on par with OpenAI-o1-1217 and significantly outperforming other models. (2) On coding-related tasks, DeepSeek-R1 demonstrates expert level in code competition tasks, as it achieves 2,029 Elo rating on Codeforces outperforming 96.3% human participants in the competition. For engineering-related tasks, DeepSeek-R1 performs slightly better than DeepSeek-V3, which could help developers in real world tasks. • Knowledge : On benchmarks such as MMLU, MMLU-Pro, and GPQA Diamond, DeepSeek- R1 achieves outstanding results, significantly outperforming DeepSeek-V3 with scores of 90.8% on MMLU, 84.0% on MMLU-Pro, and 71.5% on GPQA Diamond. While its performance is slightly below that of OpenAI-o1-1217 on these benchmar

## Objective

Codeforces GPQA Diamond

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reinforcement Learning
- 3. Experiment
- X. Feng, Z. Wan, M. Wen, S. M. McAleer, Y. Wen, W. Zhang, and J. Wang. Alphazero-like
- X. Du, M. R. G. Madani, C. Barale, R. McHardy, J. Harris, J. Kaddour, E. van Krieken, and

## Tools

python

## Phases

### exploitation: Reinforcement Learning

DeepSeek-AI

**Expected:** research@deepseek.com

### analysis: 3. Experiment

Benchmarks We evaluate models on MMLU (Hendrycks et al., 2020), MMLU-Redux (Gema et al., 2024), MMLU-Pro (Wang et al., 2024), C-Eval (Huang et al., 2023), and CMMLU (Li et al., 2023), IFEval (Zhou et al., 2023), FRAMES (Krishna et al., 2024), GPQA Diamond (Rein et al., 2023), SimpleQA (OpenAI, 2024c), C-SimpleQA (He et al., 2024), SWE-Bench Verified (OpenAI, 11 1 2 2024d), Aider , LiveCodeBench (Jain et al., 2024) (2024-08 – 2025-01), Codeforces , Chinese 3 National High School Mathematics Olymp

**Expected:** https://aider.chat
...
https://codeforces.com
...
https://www.cms.org.cn/Home/comp/comp/cid/12.html

### analysis: X. Feng, Z. Wan, M. Wen, S. M. McAleer, Y. Wen, W. Zhang, and J. Wang. Alphazero-like

tree-search can guide large language model decoding and training, 2024. URL . L. Gao, J. Schulman, and J. Hilton. Scaling laws for reward model overoptimization, 2022. URL . A. P. Gema, J. O. J. Leang, G. Hong, A. Devoto, A. C. M. Mancino, R. Saxena, X. He, Y. Zhao,

**Expected:** https:
...
//arxiv.org/abs/2309.17179
...
https://arxiv.org/abs/2210.10760

### analysis: X. Du, M. R. G. Madani, C. Barale, R. McHardy, J. Harris, J. Kaddour, E. van Krieken, and

P. Minervini. Are we done with mmlu? CoRR, abs/2406.04127, 2024. URL . Google. Our next-generation model: Gemini 1.5, 2024. URL . Y. He, S. Li, J. Liu, Y. Tan, W. Wang, H. Huang, X. Bu, H. Guo, C. Hu, B. Zheng, et al. Chi- nese simpleqa: A chinese factuality evaluation for large language models. arXiv preprint arXiv:2411.07140, 2024. D. Hendrycks, C. Burns, S. Basart, A. Zou, M. Mazeika, D. Song, and J. Steinhardt. Measuring massive multitask language understanding. arXiv preprint arXiv:2009.033

**Expected:** https://doi.or
...
g/10.48550/arXiv.2406.04127
...
https://blog.google/techno
...
logy/ai/google-gemini-next-generation-model-february-2024
...
https://doi.org/10.48550/arXiv.2403.07974
...
https://doi.org/10.485
...
50/arXiv.2409.12941

### analysis: I. Sutskever, and K. Cobbe. Let’s verify step by step. arXiv preprint arXiv:2305.20050, 2023.

B. Y. Lin. ZeroEval: A Unified Framework for Evaluating Language Models, July 2024. URL . MAA. American invitational mathematics examination - aime. In American Invitational Mathematics Examination - AIME 2024, February 2024. URL . OpenAI. Hello GPT-4o, 2024a. URL . OpenAI. Learning to reason with llms, 2024b. URL . OpenAI. Introducing SimpleQA, 2024c. URL . OpenAI. Introducing SWE-bench verified we’re releasing a human-validated subset of swe- bench that more, 2024d. URL . Qwen. Qwq: Reflect de

**Expected:** https://github.com/WildEval/ZeroEval
...
https://maa.org/math
...
-competitions/american-invitational-mathematics-examination-aime
...
https://openai.com/index/hello-gpt-4o/
...
https://openai.com/index/learnin
g-to-reason-with-llms/
...
https://openai.com/index/introducing
...
-simpleqa/
...
https://openai.com/index/introducing-swe-bench
...
-verified/
...
https://qwenlm
...
.github.io/blog/qwq-32b-preview/
...
https://qwenlm.github.io/b
...
log/qwen2.5
...
http://arxiv.org/abs/1712.01815
...
https://doi.org/10.1038/nature24270
...
https://arxiv.org/abs/2408.033
...
14

### analysis: URL

. C. S. Xia, Y. Deng, S. Dunn, and L. Zhang. Agentless: Demystifying llm-based software engineering agents. arXiv preprint, 2024. H. Xin, Z. Z. Ren, J. Song, Z. Shao, W. Zhao, H. Wang, B. Liu, L. Zhang, X. Lu, Q. Du, W. Gao, Q. Zhu, D. Yang, Z. Gou, Z. F. Wu, F. Luo, and C. Ruan. Deepseek-prover-v1.5: Harnessing proof assistant feedback for reinforcement learning and monte-carlo tree search, 2024. URL . J. Zhou, T. Lu, S. Mishra, S. Brahma, S. Basu, Y. Luan, D. Zhou, and L. Hou. Instruction-foll

**Expected:** https://doi.org/10.48550/arXiv.2406.01574
...
https://arxiv.org/abs/2408.08152

## Failed Approaches / Negative Results

- In the early stages of developing DeepSeek-R1, we also encountered failures and setbacks along the way. We share our failure experiences here to provide insights, but this does not imply that these approaches are incapable of developing effective reasoning models. Process Reward Model (PRM) PRM is a reasonable method to guide the model toward better approaches for solving reasoning tasks (Lightman et al., 2023; Uesato et al., 2022; Wang et al., 2023). However, in practice, PRM has three main limitations that may hinder its ultimate suc- cess. First, it is challenging to explicitly define a fin

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/ApoorvCTF/2025/ai/Crime_Coefficient_GRPO_s_Hidden_Verdict/Deepseek_paper.pdf`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/ApoorvCTF/2025/ai/Crime_Coefficient_GRPO_s_Hidden_Verdict/Deepseek_paper.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
