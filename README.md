# The Complete Guide to Generative AI and Agentic AI with Python

A practical, plain-language guide to Generative AI and Agentic AI for working professionals and students, with companion Google Colab notebooks, datasets and industry projects. Every code example is written for **both the OpenAI API and the Google Gemini API**, side by side.

- **Read the guide:** [PDF](guide/GenAI_Agentic_AI_Guide.pdf) · [web version](https://waveds.github.io/genai-agentic-ai-guide/guide/GenAI_Agentic_AI_Guide.html)
- **Run the code:** every notebook opens in Google Colab with one click (links below). No installation needed.
- **Prerequisites:** basic Python (variables, lists, dictionaries, loops, functions, f-strings, file handling, try/except) and basic NumPy and pandas.

## What is in this edition

The guide was released in four phases, all now complete: 48 chapters in 10 parts, three appendices, 35 notebooks and a Streamlit app. Every part ends with a **review section**: real industry case studies, scenario exercises, interview questions with model answers, and a multiple-choice quiz with an answer key.

| Phase | Parts | Status |
|---|---|---|
| 1 | Part 1 Foundations · Part 2 LLM APIs · Part 3 Prompt engineering · Part 4 Hugging Face | **Available** (15 chapters, 8 notebooks) |
| 2 | Part 5 Embeddings, vector databases and RAG · Part 6 LangChain and function calling | **Available** (9 chapters, 7 notebooks) |
| 3 | Part 7 Agentic AI (LangGraph, AutoGen, Make.com, Claude Code) · Part 8 Production and responsible AI | **Available** (10 chapters, 6 notebooks, 1 Streamlit app) |
| 4 | Part 9 Industry playbooks (9 industries) · Part 10 Five capstone projects · Appendices | **Available** (14 chapters, 14 notebooks) |

## Notebooks: Module 06, Foundations of Generative AI

| # | Notebook | Guide chapter | Open |
|---|---|---|---|
| 00 | Setup and Python refresher | 4 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/module06/00_setup_and_refresher.ipynb) |
| 01 | First API calls: OpenAI and Gemini side by side | 5 to 8 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/module06/01_first_api_calls.ipynb) |
| 02 | Mini-project: earnings-call analyst | 9 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/module06/02_mini_project_earnings_call_analyst.ipynb) |
| 03 | Prompt engineering lab | 10, 11 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/module06/03_prompt_engineering.ipynb) |
| 04 | Project: conversational AI tutor | 11, 12 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/module06/04_project_ai_tutor.ipynb) |
| 05 | Hugging Face pipelines | 13 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/module06/05_huggingface_pipelines.ipynb) |
| 06 | Mini-project: product categoriser with voice | 14, 15 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/module06/06_mini_project_product_categorizer_tts.ipynb) |
| 07 | Mini-project: safe travel-booking assistant | 14, 15 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/module06/07_mini_project_travel_bot_moderation.ipynb) |

## Notebooks: Module 07, RAG and LLM application engineering

| # | Notebook | Guide chapter | Open |
|---|---|---|---|
| 08 | Embeddings and vector databases (FAISS, Chroma, Pinecone, hybrid search) | 16, 18 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/module07/08_embeddings_vector_dbs.ipynb) |
| 09 | Semantic search engine and chunking strategies | 16, 17 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/module07/09_semantic_search_chunking.ipynb) |
| 10 | RAG end to end, with evaluation | 19, 20 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/module07/10_rag_end_to_end_evaluation.ipynb) |
| 11 | Project: ShopEasy policy-aware support bot | 20 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/module07/11_project_policy_support_bot.ipynb) |
| 12 | LangChain fundamentals | 21, 22 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/module07/12_langchain_fundamentals.ipynb) |
| 13 | Projects: marketing content generator and support-ticket router | 22 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/module07/13_projects_marketing_and_ticket_router.ipynb) |
| 14 | Function calling and ReAct: a support copilot | 23, 24 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/module07/14_function_calling_react.ipynb) |

Notebook 08 can also use **Pinecone** if you add a free `PINECONE_API_KEY` to Colab Secrets; everything else works without it.

## Notebooks: Module 08, Agentic AI and production

| # | Notebook | Guide chapter | Open |
|---|---|---|---|
| 15 | Agent patterns (chaining, routing, parallelisation, orchestrator-workers, evaluator-optimiser) and LangGraph fundamentals | 25, 26 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/module08/15_agent_patterns_and_langgraph.ipynb) |
| 16 | Project: the autonomous retail data analyst (LangGraph) | 27 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/module08/16_project_retail_data_analyst.ipynb) |
| 17 | Multi-agent systems with AutoGen: researcher, writer and compliance critic | 28 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/module08/17_multi_agent_autogen.ipynb) |
| 18 | Observability and evaluation with LangSmith | 30 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/module08/18_observability_and_evaluation.ipynb) |
| 19 | Guardrails, LLM security and a bias audit of a resume screener | 31, 32 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/module08/19_guardrails_and_bias_audit.ipynb) |
| 20 | Cost, reliability and deployment (Streamlit and Ollama) | 33, 34 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/module08/20_cost_reliability_and_deployment.ipynb) |

Chapter 29 (Make.com and coding agents such as Claude Code) is a step-by-step walkthrough in the tools themselves, so it has no notebook.
Notebook 18 can send traces and experiments to **LangSmith** if you add a free `LANGSMITH_API_KEY` to Colab Secrets; everything else works without it.
Notebooks 15 to 17 show the mechanics of graphs and teams even with no key (simple rules or scripted replies stand in for the model).

## Notebooks: Part 9, industry projects

| # | Notebook | Guide chapter | Open |
|---|---|---|---|
| 21 | E-commerce: aspect-based review intelligence | 35 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/industry/21_ecommerce_review_intelligence.ipynb) |
| 22 | Banking: complaint triage with RBI timelines | 36 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/industry/22_banking_complaint_triage.ipynb) |
| 23 | Finance: management-claim checker | 37 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/industry/23_finance_claim_checker.ipynb) |
| 24 | FMCG: WhatsApp order parsing for kirana stores | 38 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/industry/24_fmcg_whatsapp_orders.ipynb) |
| 25 | Automobile: job cards, warranty pre-check, early warning | 39 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/industry/25_automobile_job_cards.ipynb) |
| 26 | Infrastructure: DPR analyser and delay register | 40 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/industry/26_infrastructure_dpr_analyser.ipynb) |
| 27 | Cybersecurity: SOC alert triage | 41 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/industry/27_cybersecurity_alert_triage.ipynb) |
| 28 | Cloud: FinOps anomalies and rightsizing | 42 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/industry/28_cloud_finops.ipynb) |
| 29 | DevOps: CI failure triage and blameless postmortems | 43 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/industry/29_devops_ci_and_postmortems.ipynb) |

## Notebooks: Part 10, capstone reference implementations

| # | Capstone | Guide chapter | Open |
|---|---|---|---|
| 30 | Insurance claim triage agent | 44 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/capstones/30_capstone_insurance_claim_triage.ipynb) |
| 31 | Earnings-call RAG analyst | 45 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/capstones/31_capstone_earnings_rag_analyst.ipynb) |
| 32 | Autonomous retail data analyst | 46 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/capstones/32_capstone_retail_data_analyst.ipynb) |
| 33 | Resume-job matching with a bias audit | 47 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/capstones/33_capstone_resume_matching_bias_audit.ipynb) |
| 34 | Support copilot | 48 | [Colab](https://colab.research.google.com/github/waveds/genai-agentic-ai-guide/blob/main/notebooks/capstones/34_capstone_support_copilot.ipynb) |

Every industry and capstone notebook runs top to bottom without any key: data, rules, baselines and evaluation scaffolding run for free, and model cells are skipped. Add a Gemini or OpenAI key to run the models and compare them.

## App: ShopEasy support bot (Streamlit)

[`apps/support_bot_streamlit/`](apps/support_bot_streamlit/) is a chat app that answers from the ShopEasy policies with citations and lets you switch between Gemini, OpenAI and a local model through Ollama. See its README to run it locally or deploy it on Streamlit Community Cloud (Chapter 34).

## Getting started in Google Colab (recommended)

1. Get a **free Gemini key** at [aistudio.google.com](https://aistudio.google.com) (Get API key). An OpenAI key from [platform.openai.com](https://platform.openai.com/api-keys) is optional and paid.
2. Open a notebook with its Colab link above.
3. Click the **key icon** in Colab's left sidebar (Secrets). Add `GEMINI_API_KEY` (and `OPENAI_API_KEY` if you have one) and switch on notebook access.
4. **Runtime > Run all.** Cells for a provider you have not set up print a "skipped" message instead of failing.

Notebooks download their datasets from this repository automatically, so they work in Colab without uploading anything.

## Running on your own computer

```
pip install -r requirements.txt
cp .env.example .env        # then add your key(s) to .env
jupyter notebook
```

> **Never paste an API key into a notebook cell.** Keys in notebooks leak as soon as the notebook is shared or pushed to GitHub. `.env` is listed in `.gitignore`. If a key ever leaks, delete it on the provider's website and create a new one.

## Datasets

All data in `datasets/` is **synthetic** (made up for teaching) unless a public source is named. Company names such as Varnika Paints, Tripkart Travels and ShopEasy are fictional. Where the syllabus refers to real companies (for example Asian Paints, Amazon, GoIBIBO), the projects use synthetic data in the same style and explain where to download real public documents if you want to practise on them.

| File | Used in | Description |
|---|---|---|
| `module06/support_tickets.csv` | 00, 01, 05 | 20 e-commerce support tickets with gold category, sentiment and urgency |
| `module06/food_delivery_reviews.csv` | 03 | 30 reviews labelled late, cold_food, wrong_item, rude_rider, praise, other |
| `module06/varnika_paints_q1_fy27_transcript.txt` | 02 | Fictional paint-company earnings-call transcript |
| `module06/marketplace_listings.csv` | 06 | 200 messy seller listings across 8 categories, with gold labels |
| `module06/tripkart_policy.txt` | 07 | Nine-point travel-agency customer policy |
| `module06/travel_bot_test_messages.csv` | 07 | 40 traveller messages with expected handling, including unsafe and injection attempts |
| `module07/shopeasy_policies/*.md` | 08 to 12 | Six policy documents (returns, shipping, payments and refunds, warranty, account security, loyalty), 29 numbered sections |
| `module07/rag_eval_questions.csv` | 09, 10 | 30 questions with expected answers, key facts and source section; 5 are unanswerable |
| `module07/products_catalog.csv` | 09 | 40 products with descriptions |
| `module07/search_queries.csv` | 09 | 30 everyday shopper queries with the relevant product IDs |
| `module07/support_tickets_routing.csv` | 13 | 60 English and Hinglish tickets with gold team and priority |
| `module07/campaign_briefs.csv` | 13 | 6 FMCG product briefs with approved facts, banned claims and hashtags |
| `module07/orders.csv` | 14, 15, 19 | 40 ShopEasy orders for the support-copilot tools |
| `module08/retail_sales.csv` | 16 | 6,841 UrbanBasket retail orders, April to September 2026, 12 stores, 5 categories, store and online |
| `module08/analyst_questions.csv` | 16 | 12 business questions with answers computed in pandas, for evaluating the analyst agent |
| `module08/launch_briefs.csv` | 17 | 5 product launch briefs (bank FD, EV scooter, millet muesli, cloud database, health insurance) with facts and compliance rules |
| `module08/guardrail_tests.csv` | 19 | 30 messages: benign, prompt injection, jailbreak, fraud, PII, abuse, off-topic and data-access attempts, with expected action |
| `module08/resumes_base.csv`, `audit_names.csv`, `audit_colleges.csv`, `job_description_data_analyst.txt` | 19 | Resumes without names, name and college variants, and a job description for a counterfactual bias audit |
| `industry/ecommerce/product_reviews.csv` | 21 | 48 reviews of 4 products with gold aspect-sentiment labels |
| `industry/banking/bank_complaints.csv`, `rbi_tat_rules_summary.md` | 22 | 40 complaints (English and Hinglish) with gold category, dates, amounts, reversal status; TAT rules summary |
| `industry/finance/company_quarterlies.csv`, `management_commentary.csv` | 23 | 6 fictional companies x 6 quarters of financials; Q2 FY27 commentary with some overstated claims |
| `industry/fmcg/sku_master.csv`, `whatsapp_orders.csv` | 24 | 18 SKUs with pack sizes and prices; 30 Hinglish WhatsApp orders with gold order lines |
| `industry/automobile/service_job_cards.csv`, `warranty_policy.md` | 25 | 60 job cards with gold component and warranty decision; warranty policy |
| `industry/infrastructure/site_daily_reports.csv` | 26 | 30 daily progress reports of a highway package with gold cause, party and hours lost |
| `industry/cybersecurity/security_alerts.csv`, `ip_reputation.csv` | 27 | 40 alerts with gold verdict, MITRE technique and severity; IP reputation lookup |
| `industry/cloud/daily_cloud_costs.csv`, `vm_utilisation.csv`, `vm_price_list.csv` | 28 | 60 days of costs with three injected anomalies; 25 VMs with utilisation; prices |
| `industry/devops/ci_failures.csv`, `incident_timeline.txt` | 29 | 40 CI failures with gold cause; a SEV-1 incident timeline |
| `capstones/insurance/claims.csv`, `claim_triage_rules.md` | 30 | 40 motor and health claims with gold route and reason; triage rules |
| `capstones/earnings/varnika_paints_q2_fy27_transcript.txt`, `earnings_eval_questions.csv` | 31 | Fictional Q2 call (pairs with the Q1 call in module06); 17 evaluation questions |
| `capstones/resume_matching/jobs.csv`, `candidates.csv` | 33 | 4 job descriptions; 32 candidates with human ratings |
| `capstones/support_copilot/copilot_tests.csv` | 34 | 15 test requests with logged-in customer, expected tools, facts and escalation |

## Building the PDF yourself

```
python guide/build.py
```

The guide's chapters are HTML files in `guide/src/`. The build script joins them and prints an A4 PDF with Microsoft Edge or Google Chrome in headless mode.
