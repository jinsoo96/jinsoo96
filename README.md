<div align="center">

# Hi, I'm Jinsoo Kim

<img alt="AI Engineer · Forward Deployed Engineer" src="assets/typing.svg" />

I design ontology engines, GraphRAG retrieval and the runtimes that carry AI agents.<br/>
I deliver them into the On-premise environments of bank, capital and retail customers, and verify them under the conditions they actually run in.

<p>
  <img alt="Agentic AI" src="assets/badges/kw-agentic-ai.svg" />
  <img alt="Ontology" src="assets/badges/kw-ontology.svg" />
  <img alt="GraphRAG" src="assets/badges/kw-graphrag.svg" />
  <img alt="Agent Harness" src="assets/badges/kw-agent-harness.svg" />
  <img alt="LLM Evals" src="assets/badges/kw-llm-evals.svg" />
  <img alt="MCP" src="assets/badges/kw-mcp.svg" />
  <img alt="FDE" src="assets/badges/kw-fde.svg" />
  <img alt="Python" src="assets/badges/kw-python.svg" />
  <img alt="Claude" src="assets/badges/kw-claude.svg" />
</p>

<p>
  <a href="https://blog.js-96.com"><img alt="Tech Blog" src="assets/badges/link-blog.svg" /></a>
  <a href="https://blog.js-96.com/cv/"><img alt="CV" src="assets/badges/link-cv.svg" /></a>
  <a href="https://www.linkedin.com/in/jinsoo-kim-942438301/"><img alt="LinkedIn" src="assets/badges/link-linkedin.svg" /></a>
  <a href="mailto:wlstn010203@gmail.com"><img alt="Gmail" src="assets/badges/link-gmail.svg" /></a>
  <a href="mailto:wlstn010203@khu.ac.kr"><img alt="KHU Mail" src="assets/badges/link-khu.svg" /></a>
  <a href="https://github.com/jinsoo96"><img alt="GitHub" src="assets/badges/link-github.svg" /></a>
</p>

</div>

## What I do

- **Ontology engine & search systems**: Building ontologies from documents, tables and databases without an LLM in the loop, keeping the graph natively in PostgreSQL, and answering in a single pass with the sources attached.
- **Agent harness research & development**: Designing the runtime around the model, deciding when it judges, retries and stops, what it remembers and which tools it sees, and packaging the result for PyPI, npm and MCP.
- **XGEN maintenance & enterprise delivery**: Bringing the platform into air-gapped and On-premise customer networks, resolving what surfaces there, and measuring again under the same conditions.

## Capabilities

**Ontology & Retrieval** · [notes](https://blog.js-96.com/series/ontology-engineering/)<br/>
Building ontologies from documents, CSV files and relational databases, and answering from them with the evidence attached.<br/>
<code>Ontology&nbsp;modeling</code> <code>Build&nbsp;pipelines</code> <code>Incremental&nbsp;sync</code> <code>PostgreSQL&nbsp;graph&nbsp;store</code> <code>GraphRAG&nbsp;fusion</code> <code>BM25F&nbsp;·&nbsp;PPR&nbsp;·&nbsp;MMR&nbsp;ranking</code> <code>Citation&nbsp;tracking</code>

**Agent Engineering** · [notes](https://blog.js-96.com/series/agent-harness/)<br/>
Designing the runtime around the model: when to judge, retry and stop, what to remember, and which tools to show.<br/>
<code>Agent&nbsp;runtime&nbsp;design</code> <code>Judge&nbsp;·&nbsp;retry&nbsp;·&nbsp;termination&nbsp;policy</code> <code>Agent&nbsp;memory</code> <code>Context&nbsp;engineering</code> <code>Progressive&nbsp;tool&nbsp;disclosure</code> <code>MCP&nbsp;servers</code> <code>HITL&nbsp;approval</code> <code>OAuth&nbsp;2.1&nbsp;PKCE</code>

**LLM Evals** · [notes](https://blog.js-96.com/series/evaluation/)<br/>
Comparing models and agents under fixed conditions, with gold sets and judges that return the same verdict on reruns.<br/>
<code>Fixed&nbsp;gold&nbsp;sets</code> <code>LLM-as-a-Judge</code> <code>Controlled&nbsp;comparisons</code> <code>Verdict&nbsp;determinism</code> <code>RAGAS</code>

**Enterprise Delivery** · [notes](https://blog.js-96.com/series/fde/)<br/>
Building, deploying and maintaining XGEN inside customer networks, including responses to security vulnerability assessments for bank customers.<br/>
<code>Air-gapped&nbsp;k3s&nbsp;·&nbsp;Helm</code> <code>PII&nbsp;masking</code> <code>Guardrails</code> <code>Audit&nbsp;trails</code> <code>Vulnerability&nbsp;assessment&nbsp;response</code> <code>vLLM&nbsp;serving</code> <code>Dependency&nbsp;·&nbsp;SBOM&nbsp;review</code> <code>Next.js&nbsp;·&nbsp;FastAPI</code>

**Data Science**<br/>
Statistical, machine learning and deep learning research from my M.S. studies, centered on forecasting and prediction.<br/>
<code>Time-series&nbsp;forecasting</code> <code>DLinear&nbsp;·&nbsp;TimeMixer&nbsp;ensembles</code> <code>ML&nbsp;prediction</code> <code>Feature&nbsp;importance</code> <code>Clustering</code> <code>Text&nbsp;mining</code>

## Featured Projects

- **[xgen-omnifuse](https://github.com/jinsoo96/js-omnifuse)** &nbsp;[![PyPI](assets/badges/pypi.svg)](https://pypi.org/project/xgen-omnifuse/)<br/>
  Backend-agnostic one-shot **GraphRAG** retrieval that fuses vector search, graph traversal and HippoRAG expansion into a single synthesis.<br/>
  Result: on a public financial-regulation benchmark, strict multi-hop answers rose from **19 to 103 of 120**, with no LLM in the retrieval path.

- **[xgen-ontology-build](https://github.com/jinsoo96/js-ontology-build)** &nbsp;[![PyPI](assets/badges/pypi.svg)](https://pypi.org/project/xgen-ontology-build/)<br/>
  Turns documents, tables and database rows into an **ontology** that keeps the source of every fact, without an LLM by default.<br/>
  Result: output diff **0** against the product pipeline on a **14,924-chunk** real corpus.

- **[xgen-harness](https://github.com/jinsoo96/xgen-harness-executor)** &nbsp;[![PyPI](assets/badges/pypi.svg)](https://pypi.org/project/xgen-harness/)<br/>
  A 10-stage state-machine **agent execution engine** that compiles canvas agents into PyPI, npm and MCP packages.<br/>
  Result: under the same strict-citation judge, scores that had split between zero and full marks settled within **0.70 to 0.98**.

- **[Jermes](https://github.com/jinsoo96/jermes)** &nbsp;![Python](assets/badges/python-flat.svg)<br/>
  A self-improving agent that promotes a procedure to a skill only when its gain reproduces on held-out runs.<br/>
  Result: cumulative accuracy **44.2% → 88.9%** over 190 user questions.

- **[XGEN MAKER](https://github.com/jinsoo96/xgen-maker)** &nbsp;![Python](assets/badges/python-flat.svg)<br/>
  A development-automation harness that maps natural-language requests to the exact files and lines, through a code ontology spanning 23 repositories.<br/>
  Result: **R@10 0.837** on 2,827 human-merged MRs.

- **[Agethos](https://github.com/jinsoo96/agethos)** &nbsp;[![PyPI](assets/badges/pypi.svg)](https://pypi.org/project/agethos/)<br/>
  Personality, memory and emotion for LLM agents, shaped by a persona compiler that drafts, judges and repairs.<br/>
  Result: persona compile fidelity **0.930**.

## Recently Updated

<!-- recent-repos:start -->
- **[XGEN Aegis](https://github.com/jinsoo96/js-Aegis)** &nbsp;<sub>TypeScript · updated 2026.12.08</sub><br/>
  AI governance, management and control kept in one ontology and operated through chat.
- **[missile-studio](https://github.com/jinsoo96/missile-studio)** &nbsp;<sub>Python · updated 2026.11.27</sub><br/>
  A personal LLM studio that brings model providers, local MCP servers and remote agent servers into one place.
- **[OmniFuse](https://github.com/jinsoo96/js-omnifuse)** &nbsp;<sub>Python · updated 2026.11.06</sub><br/>
  Backend-agnostic one-shot GraphRAG that fuses vector and graph seeds into a single synthesis.
- **[xgen-ontology-build](https://github.com/jinsoo96/js-ontology-build)** &nbsp;<sub>Python · updated 2026.11.06</sub><br/>
  Builds a clean knowledge graph from documents and tables on any graph store, and searches it in one pass.
- **[js-image-studio](https://github.com/jinsoo96/js-image-studio)** &nbsp;<sub>Python · updated 2026.10.27</sub><br/>
  Prompt-driven image generation, LoRA training and harness-based review on a self-hosted GPU server through MCP.
- **[ALTERLENS](https://github.com/jinsoo96/alterlens)** &nbsp;<sub>TypeScript · updated 2026.10.12</sub><br/>
  A mobile web app that redraws the street and the people in the camera frame into another world in real time.
<!-- recent-repos:end -->

The full list, with releases and commit history, is on the [blog](https://blog.js-96.com/projects/).

## Tech Stack

<div align="center">

**Languages**<br/>
![Python](assets/badges/python.svg)
![TypeScript](assets/badges/typescript.svg)
![JavaScript](assets/badges/javascript.svg)
![SQL](assets/badges/sql.svg)

**AI & Data**<br/>
![Claude API](assets/badges/claude-api.svg)
![LangGraph](assets/badges/langgraph.svg)
![PyTorch](assets/badges/pytorch.svg)
![scikit-learn](assets/badges/scikit-learn.svg)
![Pandas](assets/badges/pandas.svg)

**Backend & Frontend**<br/>
![FastAPI](assets/badges/fastapi.svg)
![PostgreSQL](assets/badges/postgresql.svg)
![Next.js](assets/badges/nextjs.svg)
![React](assets/badges/react.svg)
![Tailwind](assets/badges/tailwind.svg)

**DevOps & Infra**<br/>
![Docker](assets/badges/docker.svg)
![Kubernetes](assets/badges/kubernetes.svg)
![Jenkins](assets/badges/jenkins.svg)
![GitLab](assets/badges/gitlab.svg)
![Redis](assets/badges/redis.svg)
![Cloudflare](assets/badges/cloudflare.svg)
![Linux](assets/badges/linux.svg)
![Git](assets/badges/git.svg)

</div>

## Background

**Experience**

- **Plateer Inc.** · AI Solution Research Institute, AI R&D Team · AI Engineer / FDE · 2026.01 – present<br/>
  XGEN maintenance and feature development · AI agent research · ontology engine and search systems · On-premise delivery for bank, capital and retail customers (FDE) · security vulnerability assessment response for bank customers
- **Shaveron** · Freelance Developer (FDE) · 2025.01 – 2025.07<br/>
  Dispatched to LG CNS Singlex Strategy/Operations Team · RAG chatbot prompts, retrieval and evaluation automation

**Education**

- M.S. Big Data Applied Science, Kyung Hee University · 2023.03 – 2025.02
- B.S. Statistics, Jeonbuk National University · 2016.03 – 2022.02

**Interests**: Agentic AI, Ontology & GraphRAG, LLM Evals, Multi-Agent Systems, Time-Series Forecasting

## Awards

- **2025** · Excellence Paper Award · Korea Society of Electronic Commerce & Smart Media Society
- **2024** · Excellence Paper Award · Korea Society of IT Services
- **2024** · Best Paper Award · Korea Intelligent Information Systems Society
- **2024** · Excellence Paper Award · Korean Academy of Management
- **2023** · Excellence Paper Award · Korea Society of Information Systems
- **2023** · Best Paper, Honorable Mention · KHU Big Data Graduate Student Conference
- **2023** · Grand Prize · Korea Knowledge Management Society Idea Competition

## Activity

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/jinsoo96/jinsoo96/stats/stats-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/jinsoo96/jinsoo96/stats/stats-light.svg" />
  <img width="480" alt="Activity in the last 12 months" src="https://raw.githubusercontent.com/jinsoo96/jinsoo96/stats/stats-dark.svg" />
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/jinsoo96/jinsoo96/stats/langs-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/jinsoo96/jinsoo96/stats/langs-light.svg" />
  <img width="330" alt="Most used languages" src="https://raw.githubusercontent.com/jinsoo96/jinsoo96/stats/langs-dark.svg" />
</picture>

</div>
