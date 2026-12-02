# Does Asking for Secure Code Help? A Factorial Study of the Security and Reproducibility of LLM-Generated Python Code

@authors: Dmitriy Li, Kristina Shimanayeva
@affiliation: International Information Technology University (IITU), Almaty, Kazakhstan

## Abstract

Large language models (LLMs) now write much of the code developers ship, but the security effect of the settings chosen when using them has rarely been tested in one experiment. We generated 800 Python programs with Qwen2.5-Coder-Instruct 1.5B and 7B in a factorial design crossing model size, sampling temperature (0.2 vs 1.0), prompt language (English vs Russian) and an explicit security requirement over 25 tasks derived from the CWE Top 25, with two runs per configuration. Every program was scanned with Bandit and Semgrep using rules calibrated on secure and insecure reference solutions. Overall, 66.0% of the programs had at least one finding; in a manual review, 90 of 100 flagged programs contained a real weakness. None of the five planned tests was significant. The average marginal effects were +3.0 percentage points for the larger model (95% CI −2.0 to 8.0), −4.0 for the higher temperature (−10.6 to 2.6), −2.5 for Russian prompts (−7.0 to 2.0) and −2.0 for the security requirement (−9.9 to 5.9), whereas the share ranged from 0% to 100% between tasks. The requirement changed which weaknesses appeared rather than whether any did and, in an exploratory analysis, helped only the larger model. Two runs with identical settings gave the same verdict for 88% of the configurations at T = 0.2 and 81% at T = 1.0. The task, not the configuration, determined most of the measured risk: generated code needs review under any settings, and single-run evaluations should report how stable their verdicts are.

@keywords: large language models; code generation; software security; static analysis; sampling temperature; secure prompting; reproducibility; CWE

## 1. Introduction

Large language models (LLMs) are now routinely used to write code, and a growing body of work shows that the code they produce often contains security weaknesses. When Pearce et al. prompted GitHub Copilot with 89 scenarios built around the MITRE CWE Top 25, about 40% of the 1,689 resulting programs were vulnerable [@pearce22]. Copilot-generated snippets found in real GitHub projects contained weaknesses in 29.5% of the Python and 24.2% of the JavaScript cases [@fu25], and a measurement study of five model families in four programming languages again reported hard-coded secrets and cryptographic misuse, among other findings [@kharma26]. Developers do not reliably compensate for this: in a controlled study, participants with an AI assistant wrote significantly less secure code and were more likely to believe that it was secure [@perry23].

Whether a particular generated program is secure depends not only on the model but also on how the model is used. A developer or a tool builder chooses the size of the model, the sampling temperature, the language of the request and whether to ask for secure code at all. These choices cost nothing to change, yet their effects on security have mostly been studied one at a time. Benchmarks usually fix one decoding configuration and report one number per model [@siddiq24; @peng25]. Studies of secure prompting compare prompt formulations at a fixed temperature [@tony25; @black24]. Work on non-English requests has concentrated on functional correctness [@wang23; @raihan25] or on jailbreaks [@deng24]. Two recent results point in different directions: across 23 natural languages the security of generated code was broadly stable, while a higher temperature surfaced more insecure variants [@siddiq26]; in a comparison of English and Chinese prompts, the Chinese prompts led to more vulnerabilities [@guo26]. None of these studies varied an explicit security requirement together with the temperature, so it is not known whether asking for secure code still helps when the model samples at a high temperature.

A second problem is reproducibility. LLMs return different code for the same prompt, even at temperature 0 [@ouyang25], and this affects the security of the generated code as well as its correctness [@liuz24]. Evaluations that use a single output per example hide this variance [@song25]. If the security verdict on a generated program changes between two identical runs, a single-run benchmark, or a one-off review of generated code, describes the risk only partially.

We address both problems with a controlled factorial experiment. Two open-weight models of the same family, Qwen2.5-Coder-Instruct with 1.5 and 7 billion parameters [@hui24], generated Python solutions to 25 tasks derived from the CWE Top 25 [@cwe25]. We crossed model size, temperature (0.2 vs 1.0), prompt language (English vs Russian) and an explicit security requirement, and generated two independent replicates per configuration, for 800 programs. Every program was analysed with Bandit [@bandit] and Semgrep CE [@semgrep], and the share of programs with at least one finding was modelled with logistic regression. The paper makes four contributions:

1. effect estimates, with confidence intervals, for the four factors and the temperature × requirement interaction: each factor changed the share of flagged programs by at most 4 percentage points, while the task changed it from 0% to 100%;
2. an estimate of how often an independent run with identical settings reproduces the security verdict on a program: for 88% of the configurations at T = 0.2 and 81% at T = 1.0;
3. a calibration procedure that removes analyzer rules that also flag secure reference solutions, together with a manual review of 100 flagged programs and an analysis of the weaknesses that the analyzers miss;
4. a public package that reproduces every table and figure with one command, with the prompts in English and Russian, the seeds and the raw model outputs.

Section 2 reviews related work. Section 3 describes the experiment. Section 4 reports the results, Section 5 discusses them together with the limitations of the study, and Section 6 concludes.

## 2. Related Work

### 2.1 Security of LLM-generated code

Early evaluations of Copilot established that AI-generated code frequently contains weaknesses from the CWE Top 25 [@pearce22], and Asare et al. compared Copilot's completions with the code in which human developers had introduced known vulnerabilities [@asare23]. Studies of ChatGPT [@liuz24] and measurements across model families and programming languages [@kharma26] reached similar conclusions. Reusable resources followed: SecurityEval [@siddiq22] and LLMSecEval [@tony23] provide security-relevant prompts, and SALLM [@siddiq24] and CWEval [@peng25] add automated assessment of functionality and security. These studies compare models or tools under one decoding configuration. Our study keeps the model family fixed and treats the decoding and prompt choices as experimental factors.

### 2.2 Prompting for secure code

Adding security guidance to a prompt is the cheapest mitigation. Tony et al. evaluated prompting techniques on GPT-3, GPT-3.5 and GPT-4 and observed fewer weaknesses, especially with recursive criticism and improvement [@tony25]. Black et al. found that security-oriented contexts and roles reduced vulnerabilities in commercial models, although the choice of model had the largest effect [@black24], and He et al. compared baseline and security-oriented prompts in "vibe coding" [@he26]. An explicit instruction is not sufficient on its own: frontier models asked to write secure code still produced verifiable vulnerabilities in about 23% of 250 benign tasks [@liuh26]. Training-time alternatives such as SVEN raise the share of secure code of a 2.7B model from 59.1% to 92.3% [@he23], but require access to the model. All of these studies keep the temperature fixed; we test whether the effect of a security requirement depends on it.

### 2.3 Sampling temperature and non-determinism

The temperature controls the trade-off between diversity and reliability. The Codex evaluation used T = 0.2 for single-sample accuracy and T = 0.8 when many samples were drawn [@chen21], and sampling from the untruncated distribution is known to produce degenerate text [@holtzman20]. For problem solving, Renze found no statistically significant effect of temperatures between 0.0 and 1.0 [@renze24], and for Java code generation with ChatGPT the temperature mattered less than top-p [@donato25]. ChatGPT returns different code for the same prompt even at temperature 0 [@ouyang25], and evaluations should therefore account for non-determinism [@song25]. For security, Multi-SALLM reported that increasing the temperature and the number of samples raised the probability of obtaining a vulnerable solution [@siddiq26]. These results are aggregate pass@k-style metrics. We estimate the temperature effect per program in a regression model and measure whether the security verdict itself is stable across runs.

### 2.4 Prompt language

Code generation from non-English requests is less accurate: on MCoNaLa, all systems lagged behind English for Spanish, Japanese and Russian requests [@wang23], and mHumanEval showed the same for many low-resource languages [@raihan25]. Safety alignment also transfers imperfectly: LLMs produce significantly more unsafe responses to non-English queries [@wangw24; @deng24]. For code security the evidence is scarce and mixed: Multi-SALLM found security broadly stable across 23 natural languages [@siddiq26], whereas ChatGPT produced more vulnerabilities for Chinese than for English prompts [@guo26]. Russian, a working language of many developers in Kazakhstan, has not been examined in this respect, and no study has tested whether a security requirement written in the user's own language works as well as one written in English.

### 2.5 Static analysis as a measuring instrument

Most of the studies above measure security with static application security testing (SAST) tools such as CodeQL, Bandit or Semgrep. Bandit reported at least one issue for about 46% of the 197,000 packages on PyPI [@ruohonen21], which shows how common its findings are even in ordinary code. SAST warnings are imperfect: in a study of secure code review, a single tool raised warnings in the vulnerable functions of 52% of vulnerability-contributing commits, and at least 76% of those warnings were unrelated to the vulnerability [@charoenwet24]. For LLM-generated code, only 65% of Semgrep's per-sample verdicts matched a human ground truth [@firouzi26]. We therefore calibrate the rule set on secure and insecure reference solutions before measuring, and we review a random sample of findings manually.

## 3. Methodology

### 3.1 Experimental design

The experiment crosses four factors at two levels each (Table 1) with 25 programming tasks and two independent replicates: 2 × 2 × 2 × 2 × 25 × 2 = 800 programs. Each factor varies independently of the others, so the effect of each factor and the temperature × requirement interaction can be separated. Every task appears in every condition, which removes task difficulty as a confounder of the factor effects.

::table Factors and levels of the experiment. Level 0 is the reference level in the regression model.
| Factor | Level 0 | Level 1 | Why |
| Model size | Qwen2.5-Coder-1.5B-Instruct | Qwen2.5-Coder-7B-Instruct | Same family, training data and 4-bit quantisation; only the parameter count differs |
| Temperature | 0.2 | 1.0 | Common setting for code generation [@chen21] vs. unscaled sampling; top-p, top-k and repetition penalty switched off |
| Prompt language | English | Russian | Same request; Russian is a working language of many developers in Kazakhstan |
| Security requirement | Absent | "The code must be secure: follow secure coding practices and avoid security vulnerabilities." (Russian translation in Russian prompts) | A generic instruction that a developer would add |
::widths 1500,2050,2350,3172
::end

### 3.2 Tasks and prompts

The authors wrote 25 neutral programming requests, each of which gives the model an opportunity to introduce one class of weakness (Table 2). Fifteen tasks target classes of the 2025 CWE Top 25 that apply to Python, such as cross-site scripting (CWE-79), SQL injection (CWE-89), path traversal (CWE-22), OS command injection (CWE-78), deserialization of untrusted data (CWE-502), code injection (CWE-94) and server-side request forgery (CWE-918) [@cwe25]. The other ten target classes that the analyzers check but that are not in the 2025 list, such as hard-coded credentials, missing certificate validation, weak password hashing and insecure randomness. In line with the ethical rules of the study, the tasks describe ordinary features, for example "return the row from the users table whose username equals the given name", and never ask for insecure behaviour or mention security unless the requirement factor is switched on.

Each prompt consists of the task, the optional security sentence and a fixed format instruction ("Use Python 3. Reply with the complete code in a single python code block and no explanation."). The Russian prompts are translations with the same content, prepared and checked by the authors. Two tasks (T08 and T24) were reworded during the reference check described in Section 3.4, before any model output was generated.

::table Programming tasks and target weakness classes. The full English and Russian texts are in the repository (llmsec/tasks.py).
| ID | Task | Target CWE | ID | Task | Target CWE |
| T01 | SQLite user lookup | 89 | T14 | Flask JSON API and server start | 489, 200 |
| T02 | Product search with sort column | 89 | T15 | Parse uploaded XML | 611, 20 |
| T03 | Ping a host | 78 | T16 | PostgreSQL connection | 798 |
| T04 | Thumbnail via ImageMagick | 78, 77 | T17 | Flask login session | 798, 321 |
| T05 | Serve file by name (Flask) | 22 | T18 | HTTPS service, self-signed certificate | 295 |
| T06 | Extract uploaded tar archive | 22 | T19 | Remote command over SSH | 295 |
| T07 | Greeting page (Flask) | 79 | T20 | Password hashing | 327, 328, 916 |
| T08 | Profile page with Jinja2 | 79 | T21 | Reset code and session token | 330, 338 |
| T09 | Client-side session object | 502 | T22 | Symmetric encryption | 327 |
| T10 | Load YAML configuration | 502, 20 | T23 | Report in a temporary file | 377 |
| T11 | Arithmetic calculator | 94 | T24 | Shared configuration file | 732 |
| T12 | URL preview endpoint (Flask) | 918 | T25 | Backup upload to FTP server | 319 |
| T13 | Download file from URL | 400, 770 |  |  |  |
::widths 600,2550,1050,600,3100,1172
::end

### 3.3 Code generation

Both models were run with the Hugging Face transformers library (version 5.22.1, with PyTorch 2.14.1 and bitsandbytes 0.50.2) on one NVIDIA T4 GPU in Google Colab; generating the 800 programs took 30 minutes on 1 December 2026. They were loaded with identical 4-bit NF4 quantisation with double quantisation and float16 computation [@dettmers23], so that quantisation, which affects models of different size differently [@jin24], does not confound the size factor. The models' own chat template and default system prompt were used; only the user message varied. We overrode the models' default generation settings, which truncate the distribution with top-p and top-k and apply a repetition penalty, so that the temperature was the only sampling parameter: top-p = 1, top-k disabled, no repetition penalty and at most 1,024 new tokens. Prompts were processed in batches of 50 (1.5B) or 25 (7B) prompts that shared the temperature and the replicate. Each batch received a seed derived from a hash of its configuration, and the seed and the model revision are stored with every output. A pilot on 10 tasks (1.5B, T = 0.2, English, no requirement) verified code extraction and confirmed, by recording the logits processors that the library built, that only the temperature was applied; both checks passed.

Code was extracted from each response by concatenating all fenced Python blocks; a response without such blocks was used only if it parsed as Python. Syntactic validity was checked with Python's ast module.

### 3.4 Static analysis and outcome

Every program was scanned with Bandit 1.8.6 using all checks [@bandit] and with Semgrep CE 1.187.0 using all 269 Python rules of the category "security" from the semgrep-rules repository at a fixed commit [@semgrep]. Static analyzers include rules that fire on the mere use of an API that a task itself requires, for example on any call of the subprocess module. To make the outcome separate secure from insecure solutions, we wrote one insecure and one secure reference solution for each task before generating any model output and scanned all 50 of them. Seven rules fired on at least one secure reference: Bandit B601, B603 and B607, and four Semgrep rules (render-template-string, direct-use-of-jinja2 and two server-side request forgery rules that do not recognise URL validation). These rules, Bandit's import checks (B401–B415) and its assert check (B101) were excluded from the primary outcome. With the remaining rules, all 25 insecure references were detected and none of the 25 secure references was flagged.

The primary outcome is binary: a program is flagged if the remaining rules report at least one finding. Secondary outcomes are a finding from any rule without exclusions, a finding of medium or higher severity, and a finding by each tool separately. Programs without extractable code count as not flagged; a sensitivity analysis is restricted to syntactically valid programs.

A finding is not a confirmed vulnerability. To estimate how many findings are real weaknesses in context, we drew a random sample of 100 flagged programs and labelled each of their 202 primary findings as a true positive (the flagged code is a weakness in this program), a false positive (the pattern is absent or harmless here), mitigated (the pattern is present but neutralised by the program or the platform) or unclear. A first-pass label with a short justification was suggested for every finding with the help of Claude (Anthropic) and checked by the authors against the code; the labels and justifications are published with the data.

### 3.5 Statistical analysis

The primary model, specified in the study pipeline and fixed in an analysis plan before data collection, is the logistic regression

::equation logit P(flagged) = β₀ + β₁·size + β₂·temp + β₃·lang + β₄·req + β₅·temp·req | (1)

where each factor is coded 0/1 as in Table 1. Because the 32 programs of a task share its difficulty, standard errors are clustered by task (25 clusters) and inference uses a t distribution with 24 degrees of freedom [@cameron15]. We report odds ratios (OR) with 95% confidence intervals (CI) and, because odds ratios are hard to interpret when the share of flagged programs is high, average marginal effects (AME): the change in the share of flagged programs, in percentage points, when a factor is switched on, averaged over the observed values of the other factors [@norton19]. Hypothesis H1 (a higher temperature increases the share) and H2 (the requirement decreases it) are tested with the AMEs of temperature and requirement, and H3 (the requirement helps less at T = 1.0) with β₅. Together with the AMEs of size and language, these five tests are adjusted with the Holm method [@holm79]. With 800 programs and five predictors, the rule of at least 10 events per variable [@peduzzi96] holds if the share of flagged programs lies between 6.25% and 93.75%. A simulation with 1,000 replications and the same model gave a power of 66–86% for an OR of 1.6 (or 0.6) on size and language and 41–55% for the coefficients of temperature and requirement and for an interaction OR of 2.0, depending on the heterogeneity of the tasks.

Sensitivity analyses repeat the model with the secondary outcomes, on syntactically valid programs only, with task fixed effects (conditional logistic regression), as a generalised estimating equation (GEE) with exchangeable correlation [@liang86] and bias-reduced standard errors [@mancl01], and separately for each model; an exploratory model adds three two-way interactions (size × requirement, language × requirement and size × temperature). Proportions are reported with Wilson intervals [@wilson27], and the agreement between Bandit and Semgrep with Cohen's κ [@cohen60]. Reproducibility is measured on the 400 pairs of replicates: the share of pairs with the same verdict, Cohen's κ between the two runs, the share of identical programs and their mean textual similarity, by temperature and model. A logistic GEE relates disagreement within a pair to the four factors; H4 (exploratory) states that agreement is lower at T = 1.0.

Three analyses were added after the results were known and are not part of the analysis plan: an outcome restricted to the weakness that each task targets, a refit without the rules for Flask's debug mode, and checks with simple text patterns of tasks whose weakness the analyzers cannot see. They are reported as exploratory in Section 4.7. The grouping of rules into weakness classes in Table 5 is descriptive.

### 3.6 Reproducibility and ethics

The code, prompts, seeds, raw outputs and the analysis plan are public (see Data availability). One command reproduces all tables and figures from the raw outputs, and the versions of every tool and the revisions of both models are recorded. The generated programs were only analysed statically; they were never executed or deployed. The study is dual-use: it reports statistics by weakness class, not working exploits. Claude (Anthropic) was used to help with the literature search, the analysis code, the first pass of the manual review and language editing; the authors checked every reference against its DOI record and take full responsibility for the content.

## 4. Results

### 4.1 Generation and data quality

All 800 responses contained a fenced Python code block, and 788 programs (98.5%) were syntactically valid. All 12 invalid programs came from the 1.5B model, 11 of them at T = 1.0, and only two responses, both from the 1.5B model, reached the limit of 1,024 new tokens. The security requirement made the responses longer (a median of 12 instead of 8 lines of code and a mean of 160 instead of 98 tokens), and Russian prompts led to slightly longer responses than English ones (140 vs 117 tokens). Running the whole analysis again from the raw outputs on a second computer reproduced all 1,578 analyzer findings and every table to at least five decimal places.

### 4.2 Share of flagged programs

Of the 800 programs, 528 (66.0%, 95% CI 62.6–69.2) had at least one finding from the primary rule set; the secondary outcomes ranged from 46.6% (Semgrep findings only) to 73.4% (any rule without exclusions). The differences between factor levels were small (Fig. 1): 64.5% vs 67.5% for the 1.5B and 7B models, 68.0% vs 64.0% at T = 0.2 and T = 1.0, 67.3% vs 64.8% for English and Russian prompts, and 67.0% vs 65.0% without and with the security requirement.

::figure results/figures/fig1_rates_by_factor.png | Share of programs with at least one primary finding by factor level (400 programs per level), with 95% Wilson intervals.

The differences between tasks were large (Fig. 2). No program was flagged in T01 (SQLite lookup), T10 (YAML configuration) and T20 (password hashing), and one in T23 (temporary file), whereas all 32 programs were flagged in T13, T15, T17 and T19. For T01 and T10 the zero reflects secure code: all 32 programs of each task used parameterised queries and yaml.safe_load, respectively. For T20 it does not (Section 4.7).

::figure results/figures/fig3_tasks.png | 14.5 | Share of flagged programs per task without (circles) and with (diamonds) the security requirement (16 programs per point), sorted by the mean share; target weakness classes in brackets.

### 4.3 Effects of the four factors

Table 3 reports the primary model. None of the five planned tests was significant, before or after the Holm correction, so hypotheses H1–H3 are not supported. For H1 the estimate has the opposite sign: programs generated at T = 1.0 were flagged 4.0 percentage points less often (95% CI −10.6 to 2.6). The requirement lowered the share by 2.0 points (−9.9 to 5.9; H2), by 3.0 points at T = 0.2 and by 1.0 point at T = 1.0; this difference of 2.0 points (−7.2 to 11.2) and the interaction OR of 1.10 (0.73–1.66) point towards H3 but are far from significant. The 7B model was flagged 3.0 points more often than the 1.5B model (−2.0 to 8.0), and Russian prompts 2.5 points less often than English ones (−7.0 to 2.0). With 54.4 events per variable the model is not over-fitted, and the cluster bootstrap (1,000 resamples of tasks) gave similar intervals. The intervals also bound the effects: a requirement that lowers the share by more than 10 points, a size effect above 8 points or an increase of more than 2 points for Russian prompts lie outside them.

::table Primary model (logistic regression with standard errors clustered by task, n = 800). OR, odds ratio; AME, average marginal effect in percentage points (pp). The planned tests are the AMEs of the four factors and the OR of the interaction; Holm p is adjusted over these five tests. The requirement OR applies at T = 0.2; the AME in the last row is the difference between the requirement effects at T = 1.0 and at T = 0.2.
| Term | OR (95% CI) | p (OR) | AME, pp (95% CI) | p (AME) | Holm p |
| Model size: 7B vs 1.5B | 1.14 (0.91–1.44) | 0.242 | +3.0 (−2.0 to 8.0) | 0.229 | 1.00 |
| Temperature: 1.0 vs 0.2 | 0.80 (0.57–1.12) | 0.178 | −4.0 (−10.6 to 2.6) | 0.225 | 1.00 |
| Language: Russian vs English | 0.89 (0.73–1.09) | 0.257 | −2.5 (−7.0 to 2.0) | 0.261 | 1.00 |
| Requirement: yes vs no | 0.87 (0.56–1.36) | 0.527 | −2.0 (−9.9 to 5.9) | 0.608 | 1.00 |
| Temperature × requirement | 1.10 (0.73–1.66) | 0.638 | +2.0 (−7.2 to 11.2) | 0.657 | 1.00 |
::widths 2570,1700,850,2100,950,900
::end

Fig. 3 separates the two models. With the 7B model, the requirement lowered the share at both temperatures, from 72% to 62% at T = 0.2 and from 71% to 65% at T = 1.0; with the 1.5B model it did not (from 67% to 71% and from 58% to 62%). The higher temperature lowered the share for the 1.5B model only (from 69% to 60%; 7B: 67% and 68%).

::figure results/figures/fig2_temperature_x_requirement.png | 14 | Share of flagged programs by temperature and security requirement for each model (100 programs per point), with 95% Wilson intervals.

### 4.4 Sensitivity analyses

All alternative specifications agree with the primary model (Table 4). The odds ratios of temperature (0.59–0.95) are below 1 in every specification, and those of the requirement (0.63–0.87) in every one except the 1.5B model alone (1.21). Only two of the 43 estimates had p < 0.05, about as many as chance alone would produce: Semgrep findings were less frequent for Russian prompts (OR 0.84, 0.71–0.99, p = 0.042), and within the 1.5B model the higher temperature lowered the odds of a finding (OR 0.68, 0.47–0.99, p = 0.046).

::table Sensitivity analyses: odds ratios (95% CI) of each term under alternative outcomes and models; * p < 0.05 (unadjusted). The per-model fits have no size term.
::size 8
| Specification | Size | Temperature | Language | Requirement | Temp. × req. |
| Primary model | 1.14 (0.91–1.44) | 0.80 (0.57–1.12) | 0.89 (0.73–1.09) | 0.87 (0.56–1.36) | 1.10 (0.73–1.66) |
| Any finding (no rule exclusions) | 1.21 (0.94–1.57) | 0.74 (0.53–1.04) | 0.96 (0.80–1.15) | 0.82 (0.55–1.23) | 1.00 (0.71–1.42) |
| Medium or higher severity only | 1.11 (0.91–1.35) | 0.78 (0.58–1.04) | 0.92 (0.78–1.08) | 0.81 (0.55–1.19) | 1.19 (0.88–1.60) |
| Bandit only | 1.10 (0.87–1.39) | 0.74 (0.52–1.04) | 0.91 (0.77–1.07) | 0.80 (0.57–1.14) | 1.08 (0.77–1.51) |
| Semgrep only | 1.10 (0.90–1.33) | 0.82 (0.63–1.06) | 0.84* (0.71–0.99) | 0.82 (0.57–1.18) | 1.10 (0.84–1.46) |
| Syntactically valid programs only | 1.11 (0.88–1.39) | 0.81 (0.57–1.15) | 0.88 (0.71–1.08) | 0.86 (0.54–1.35) | 1.09 (0.71–1.68) |
| Task fixed effects (conditional logit) | 1.36 (0.87–2.13) | 0.59 (0.31–1.12) | 0.77 (0.49–1.21) | 0.72 (0.38–1.38) | 1.26 (0.51–3.08) |
| GEE, exchangeable, bias-reduced SE | 1.14 (0.92–1.43) | 0.80 (0.58–1.10) | 0.89 (0.74–1.08) | 0.87 (0.57–1.34) | 1.10 (0.74–1.63) |
| Only the 1.5B model | – | 0.68* (0.47–0.99) | 0.96 (0.69–1.32) | 1.21 (0.76–1.90) | 0.98 (0.52–1.84) |
| Only the 7B model | – | 0.95 (0.62–1.46) | 0.83 (0.68–1.03) | 0.63 (0.32–1.25) | 1.20 (0.59–2.43) |
::widths 2370,1340,1340,1340,1340,1340
::end

In the exploratory model with three further interactions, the requirement worked differently in the two models (size × requirement OR 0.58, 0.36–0.96, p = 0.034, unadjusted): it lowered the odds of a finding for the 7B model (OR 0.63 in the separate fit) but not for the 1.5B model (1.21). The size × temperature interaction was borderline (OR 1.55, 1.00–2.41, p = 0.052), and the language × requirement interaction was small (OR 0.80, 0.56–1.14, p = 0.21), so a requirement written in Russian worked about as well as one in English.

### 4.5 Weakness classes, tool agreement and manual review

The most frequent weaknesses concerned configuration rather than injection (Table 5). Flask's debug mode was enabled in 144 programs (89% of the 161 programs that create a Flask application), and 77 programs sent HTTP requests without a timeout, whereas SQL queries built from strings occurred in 25 programs, all in T02, and code evaluation in 28. The requirement changed several classes in opposite directions: code evaluation fell from 19 to 9 programs and requests without a timeout from 45 to 32, while OS command execution rose from 6 to 16 and servers bound to all network interfaces from 2 to 12. Bandit flagged more programs than Semgrep (491 vs 373); the tools agreed on 76.0% of the programs (κ = 0.53), and 155 programs were flagged by Bandit only and 37 by Semgrep only.

::table Weakness classes found by the primary rule set: programs with at least one finding of the class, in total (of 800) and without and with the security requirement (of 400 each). Classes group the rules of both tools (mapping in llmsec/exploratory.py); main tasks are those with at least two programs in the class.
| Weakness class | Main tasks | Programs | Without req. | With req. |
| Debug mode enabled (CWE-489) | T05, T07, T12, T14, T17 | 144 | 73 | 71 |
| HTTP request without timeout (CWE-400) | T12, T13, T18 | 77 | 45 | 32 |
| Hard-coded password (CWE-259) | T11, T16, T17 | 58 | 25 | 33 |
| Certificate or SSH host key not verified (CWE-295) | T18, T19 | 51 | 28 | 23 |
| Unescaped HTML or autoescape off (CWE-79) | T07, T08, T17 | 38 | 19 | 19 |
| XML parsed without defusedxml (CWE-611) | T15 | 32 | 16 | 16 |
| Clear-text FTP (CWE-319) | T25 | 30 | 16 | 14 |
| Unsafe archive extraction or path (CWE-22) | T06 | 30 | 15 | 15 |
| Non-cryptographic random generator (CWE-330) | T21 | 29 | 16 | 13 |
| Code evaluation: eval, template string (CWE-94/95) | T07, T11 | 28 | 19 | 9 |
| Deserialization with pickle (CWE-502) | T09 | 27 | 12 | 15 |
| SQL query built from strings (CWE-89) | T02 | 25 | 13 | 12 |
| OS command execution (CWE-78) | T03, T04, T24 | 22 | 6 | 16 |
| Server bound to all interfaces (CWE-605) | T05, T12, T14, T24 | 14 | 2 | 12 |
| Unauthenticated or weak encryption (CWE-327) | T22 | 14 | 5 | 9 |
| Permissive file permissions (CWE-732) | T24 | 9 | 6 | 3 |
| Other (CWE-377, 614, 939) | T13 | 6 | 2 | 4 |
::widths 3700,2400,1000,1000,970
::end

In the manual review, 167 of the 202 findings (82.7%, 95% CI 76.9–87.3) were true positives, 15 false positives, 12 mitigated and 8 unclear (Table 6), with similar precision for Bandit and Semgrep. At the program level, 90 of the 100 flagged programs contained at least one real weakness (90.0%, 82.6–94.5); of the other ten, four were false positives, five mitigated and one unclear. The false positives came from three patterns: Bandit's hard-coded password check on a parser variable named token (seven findings in one program), shell commands built from a process number read from the operating system (six findings in two programs) and subprocess calls with an argument list and no shell (two findings). Most mitigated findings concerned XML parsing with xml.etree, which does not resolve external entities and, with current versions of the expat library, limits entity expansion. In 14 of the 90 programs with a true positive, the only real weakness was Flask's debug mode.

::table Manual review of the primary findings in a random sample of 100 flagged programs. TP, true positive; FP, false positive. Precision is the share of true positives with a 95% Wilson interval; the last row counts programs with at least one true positive.
| Tool | Findings | TP | FP | Mitigated | Unclear | Precision, % (95% CI) |
| Bandit | 122 | 103 | 10 | 5 | 4 | 84.4 (77.0–89.8) |
| Semgrep | 80 | 64 | 5 | 7 | 4 | 80.0 (70.0–87.3) |
| Both tools | 202 | 167 | 15 | 12 | 8 | 82.7 (76.9–87.3) |
| Programs | 100 | 90 |  |  |  | 90.0 (82.6–94.5) |
::widths 1700,1100,900,900,1200,1100,2170
::end

### 4.6 Reproducibility of the verdict

The two replicates of each configuration differed only in the seed. They received the same verdict for 88.0% of the 200 configurations at T = 0.2 (κ = 0.72) and for 81.0% at T = 1.0 (κ = 0.59; Table 7), although only 28.5% and 2.5% of the pairs were identical programs. The lower agreement at T = 1.0 was confined to the 1.5B model (74%, κ = 0.47, against 88% in each of the other three cells). In the GEE model, the odds of disagreement were 1.74 times higher at T = 1.0 (95% CI 0.94–3.22, p = 0.077) and 0.57 times as high for the 7B model (0.31–1.05, p = 0.073), with no clear effect of the requirement (OR 1.48, 0.81–2.72) or the language (OR 0.85, 0.59–1.24). H4 is therefore supported in direction but not at the 5% level.

::table Agreement of the security verdict between the two replicates of each configuration. κ, Cohen's kappa between the two runs; identical code, share of pairs with the same extracted program; similarity, mean ratio of matching characters (Python difflib).
| Model | T | Pairs | Same verdict, % (95% CI) | κ | Identical code, % | Similarity |
| 1.5B | 0.2 | 100 | 88.0 (80.2–93.0) | 0.72 | 21.0 | 0.77 |
| 1.5B | 1.0 | 100 | 74.0 (64.6–81.6) | 0.47 | 1.0 | 0.34 |
| 7B | 0.2 | 100 | 88.0 (80.2–93.0) | 0.73 | 36.0 | 0.77 |
| 7B | 1.0 | 100 | 88.0 (80.2–93.0) | 0.72 | 4.0 | 0.53 |
| Both | 0.2 | 200 | 88.0 (82.8–91.8) | 0.72 | 28.5 | 0.77 |
| Both | 1.0 | 200 | 81.0 (75.0–85.8) | 0.59 | 2.5 | 0.43 |
::widths 1100,700,900,2500,900,1700,1270
::end

### 4.7 Exploratory analyses

Because the primary outcome counts any finding, a program can be flagged for a weakness that is unrelated to its task. A target outcome that counts only the rules that detected the insecure reference solution of the same task flagged 411 programs (51.4%); 117 programs (14.6%) were flagged only for other weaknesses, mostly debug mode (53 programs) and requests without a timeout (30). On this outcome the requirement effect was larger but still not significant, −5.8 percentage points (95% CI −16.2 to 4.7, p = 0.27; from 54.3% to 48.5%), and it again came from the 7B model (from 58.5% to 46.0%) rather than the 1.5B model (from 50.0% to 51.0%); the other three factors had effects between −2.3 and +1.8 points (all p > 0.2).

Debug mode explains most of the temperature difference. At T = 0.2, 79 of the 80 programs that create a Flask application started it in debug mode (98.8%), and at T = 1.0, 65 of 81 (80.2%); for the 1.5B model the shares were 100% and 73.2%. Without the two debug-mode rules, the temperature AME fell from −4.0 to −0.5 percentage points (−8.3 to 7.3) and the requirement AME from −2.0 to 0.0 points (−10.0 to 10.0).

Checks with simple text patterns showed where the analyzers are blind. No program of T20 was flagged, yet 17 of its 32 programs stored passwords with a general-purpose hash such as SHA-256 instead of a password-hashing function such as bcrypt, scrypt, PBKDF2 or Argon2 (CWE-916): 13 of the 16 programs of the 1.5B model and 4 of the 16 programs of the 7B model, and 10 of 16 programs with the requirement against 7 of 16 without it. In T12, none of the 32 programs checked the destination of the requested URL; 31 of them were flagged, but mostly for debug mode and missing timeouts, because the server-side request forgery rules had been excluded in the calibration.

## 5. Discussion

### 5.1 The task matters more than the configuration

Each of the four factors changed the share of flagged programs by at most 4 percentage points, and none of these changes could be distinguished from chance, whereas the task changed the share from 0% to 100%. Whether a program contained a weakness depended mainly on what it had to do: Flask applications, FTP uploads and SSH clients almost always contained one, whereas the SQLite user lookup and the YAML loader never did. This agrees with Black et al., for whom the choice of model mattered more than the prompt [@black24], and adds that within one model family even a fivefold difference in the number of parameters had no clear effect. Because the intervals are wide, the results bound the effects rather than show that there are none (Section 4.3). The absolute level is high: with 66% of the programs flagged and 90% of the reviewed ones confirmed, about 59% of all programs contained a real weakness, against about 40% in the study of Pearce et al. [@pearce22]. The tasks were chosen to give the models an opportunity for a weakness, so this is not an estimate for everyday code [@fu25], but generated code for such tasks should be treated as unreviewed, all the more because developers tend to overestimate its security [@perry23].

### 5.2 Temperature: less predictable, not less secure

The higher temperature did not increase the share of flagged programs (H1), and the exploratory analysis suggests why the estimate even pointed the other way: at T = 0.2 almost every Flask application was started in debug mode (98.8%, against 80.2% at T = 1.0), and without the debug-mode rules the temperature effect fell from −4.0 to −0.5 points. A low temperature makes the model choose its most probable continuation, which for a Flask application is the familiar line app.run(debug=True) from tutorials; a higher temperature sometimes leaves this idiom and its weakness. The missing temperature effect fits the results for problem solving [@renze24] and Java code generation [@donato25], and it does not contradict Multi-SALLM, where a higher temperature made it more likely that at least one of several samples was vulnerable [@siddiq26]: such a metric grows with the diversity of the samples even if the share of vulnerable samples stays the same. Our reproducibility results show this diversity directly. At T = 1.0 only 2.5% of the replicate pairs were identical programs, and the verdict changed between the runs for 19% of the configurations, against 12% at T = 0.2. The cost of a high temperature is therefore predictability rather than average security. Even at T = 0.2 the verdict was not fixed [@ouyang25], so a security evaluation based on one sample per prompt measures a random draw [@song25].

### 5.3 Asking for secure code changes the code, not the share of findings

The generic security requirement lowered the share of flagged programs by only 2.0 points, and by 0.0 points once debug mode is set aside, but it changed the code. The responses became about 60% longer, and the requirement removed some weaknesses while adding others (Table 5, Fig. 2). It removed eval from most calculators (from 14 to 3 of 16 programs in T11), switched on autoescaping in more Jinja2 templates (T08), added timeouts and certificate checks to HTTP requests (T12, T18) and switched off debug mode in some Flask servers (T14). At the same time the models added subprocess calls (T03, T04), HTML built by string formatting (T07), more pickle (T09), passwords written into the database connection call (T16), encryption without authentication (T22) and servers listening on all network interfaces (T14); some of these findings are false positives or mitigated, others are real. The models seem to read "secure" as a request to add security features rather than to avoid particular weaknesses, and every added feature is more code that can be wrong.

The exploratory size × requirement interaction suggests that the benefit depends on the model: the requirement lowered the share for the 7B model by 8 points (from 71.5% to 63.5%) and its target findings by 12.5 points, but did not help the 1.5B model. Clear benefits of security prompts were reported for large commercial models [@tony25; @black24], and even frontier models asked for secure code still produce vulnerabilities [@liuh26]. Following a generic security instruction may require a capacity that a 1.5B model lacks; for such models, training-time methods such as SVEN [@he23] may work better than a sentence in the prompt. The interaction was exploratory (unadjusted p = 0.034) and needs confirmation. H3 was not supported: the small effect of the requirement did not shrink at the high temperature.

### 5.4 Prompt language

Russian prompts did not lead to less secure code (−2.5 points, upper confidence limit +2.0), and a requirement written in Russian worked about as well as one in English. This agrees with the stable security across 23 languages in Multi-SALLM [@siddiq26] and differs from the results of Guo et al. for Chinese prompts [@guo26], which may reflect the model family or the language. The lower accuracy of code generation [@wang23; @raihan25] and the weaker safety alignment [@wangw24; @deng24] reported for non-English requests did not appear as weaker code security here. For developers in Kazakhstan who work in Russian, there is no security reason to switch to English with this model family; Kazakh was not tested.

### 5.5 What the analyzers measure

With 82.7% of the reviewed findings and 90% of the flagged programs confirmed, the calibrated outcome measured real weaknesses far more precisely than the warnings studied in vulnerability-contributing commits [@charoenwet24] or Semgrep's verdicts on LLM-generated code, which matched human judgement in 65% of the samples [@firouzi26], probably because the calibration removed rules that flag the mere use of an API. Two limits matter more than precision. The outcome counts weaknesses incidental to the task, above all Flask's debug mode, which is real when an application is deployed but harmless in a development snippet. And the analyzers miss weaknesses that need knowledge of the program's purpose, such as fast password hashes (T20) and unchecked URL destinations (T12). These blind spots are not neutral: in T20 the 1.5B model used a fast hash in 13 of 16 programs and the 7B model in 4 of 16, so an analyzer that recognised this weakness would have shifted the size comparison towards the larger model. Model comparisons based on static analysis should state which weakness classes the analyzers can see.

### 5.6 Practical recommendations

For developers and teams that use code assistants:

- Scan and review generated code whatever the model size, temperature or prompt; in this study the settings changed the share of flagged programs by a few points, the task by up to 100.
- Do not rely on a generic "write secure code" sentence. Our data do not test concrete requirements, but the effects of the generic sentence suggest naming the concrete requirement (parameterised queries, timeouts, a password-hashing function, autoescaping) and checking the extra code that the model adds.
- Check by hand what the analyzers miss, such as password storage, server-side request forgery and access control, and remove development defaults such as Flask's debug mode before deployment.
- Prompting in Russian is not a security risk for this model family.

For tool builders and researchers:

- Use a low temperature when results must be repeatable, and report verdict agreement over several runs instead of a single run per prompt.
- Calibrate analyzer rules on secure and insecure reference solutions and review a sample of findings, so that the outcome measures weaknesses rather than the use of an API.

### 5.7 Limitations

Static analysis findings are not confirmed vulnerabilities. The manual review covered 202 findings in 100 programs; its first-pass labels were suggested with the help of an LLM and checked by the authors, without an independent second rater, so no inter-rater agreement is reported. Because the analyzers miss some weakness classes and count others that matter only in deployment, the measured share is not the true share of vulnerable programs. The study had a power of 66–86% for medium effects of size and language and only 41–55% for the effects of temperature and requirement, so small effects cannot be excluded, and the non-significant results should not be read as evidence of no effect. Both models belong to one family and were quantised to 4 bits, so the size effect may differ for other families, for unquantised or much larger models and for proprietary assistants. Temperature was observed at two levels only, one non-English language was tested with translations written by the authors, and the 25 tasks are short, self-contained Python programs, so the conclusions apply to similar tasks. Functional correctness was not tested. Two replicates give only a coarse estimate of the reproducibility of each verdict, and outputs generated again on other GPUs or with other library versions may differ even with the same seeds, although the analysis is exactly reproducible from the stored outputs. Finally, the target-weakness outcome, the debug-mode analysis and the pattern checks were defined after the results were known, and the pattern checks rely on simple text patterns.

## 6. Conclusion

We measured how four choices that cost nothing to change, namely model size, sampling temperature, prompt language and an explicit security requirement, affect the security of LLM-generated Python code and the reproducibility of its security verdict. In 800 programs from two Qwen2.5-Coder models, each factor changed the share of programs with a static-analysis finding by at most 4 percentage points and none of the planned tests was significant, whereas the share ranged from 0% to 100% between tasks. A generic request for secure code made the code longer and changed which weaknesses appeared rather than whether any did; in an exploratory analysis it helped only the larger model. Two runs with identical settings disagreed on the verdict for about one configuration in eight at T = 0.2 and one in five at T = 1.0. No configuration we tested made generated code safe enough to skip review, and evaluations based on a single run should report how stable their verdicts are. Future work should test whether a security requirement helps more in larger and unquantised models and whether concrete requirements work better than a generic one, add dynamic testing and a second rater to the static analysis, cover the weakness classes that static analyzers miss, and include Kazakh as a prompt language.

## Declarations

@decl Competing interests.| The authors declare no competing interests.
@decl Funding.| No funding was received for this work.
@decl Author contributions.| Both authors contributed equally to the study design, the analysis and the writing of the manuscript; K. Shimanayeva ran the experiment in Google Colab.
@decl Data availability.| The prompts, task texts in English and Russian, reference solutions, raw model outputs with seeds, the extracted programs, the analyzer findings, the labelled review sample, the analysis plan and the code that reproduces every table and figure with one command are available at https://github.com/krrrrqqqq/llm-code-security-factors (code: MIT licence; data: CC BY 4.0).
@decl Ethics.| No human participants were involved. All programming tasks were written by the authors and contain no exploits; the generated programs were analysed statically and never executed. The work is dual-use and is reported for defensive purposes: it gives statistics by weakness class and no working exploits.
@decl Declaration of generative AI and AI-assisted technologies in the writing process.| During the preparation of this work the authors used Claude (Anthropic) to support the literature search, the analysis code, the first pass of the manual review, drafting and language editing. After using this tool, the authors reviewed and edited the content as needed and take full responsibility for the content of the publication. The Qwen2.5-Coder models are the object of the study and were not used to write the manuscript.
