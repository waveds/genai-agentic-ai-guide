# The Complete Guide to Generative AI and Agentic AI with Python

A practical, plain-language guide to Generative AI and Agentic AI for working professionals and students, with companion Google Colab notebooks, datasets and industry projects. Every code example is written for **both the OpenAI API and the Google Gemini API**, side by side.

- **Read the guide:** [PDF](guide/GenAI_Agentic_AI_Guide.pdf) · [web version](https://waveds.github.io/genai-agentic-ai-guide/guide/GenAI_Agentic_AI_Guide.html)
- **Run the code:** every notebook opens in Google Colab with one click (links below). No installation needed.
- **Prerequisites:** basic Python (variables, lists, dictionaries, loops, functions, f-strings, file handling, try/except) and basic NumPy and pandas.

## What is in this edition

This guide is being released in four phases. Each phase adds chapters to the same PDF and new notebooks to this repository.

| Phase | Parts | Status |
|---|---|---|
| 1 | Part 1 Foundations · Part 2 LLM APIs · Part 3 Prompt engineering · Part 4 Hugging Face | **Available now** (15 chapters, 8 notebooks) |
| 2 | Part 5 Embeddings, vector databases and RAG · Part 6 LangChain and function calling | Next |
| 3 | Part 7 Agentic AI (LangGraph, AutoGen, Make.com, Claude Code) · Part 8 Production and responsible AI | Planned |
| 4 | Part 9 Industry playbooks (9 industries) · Part 10 Five capstone projects | Planned |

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

All data in `datasets/` is **synthetic** (made up for teaching) unless a public source is named. Company names such as Varnika Paints and Tripkart Travels are fictional. Where the syllabus refers to real companies (for example Asian Paints, Amazon, GoIBIBO), the projects use synthetic data in the same style and explain where to download real public documents if you want to practise on them.

| File | Used in | Description |
|---|---|---|
| `module06/support_tickets.csv` | 00, 01, 05 | 20 e-commerce support tickets with gold category, sentiment and urgency |
| `module06/food_delivery_reviews.csv` | 03 | 30 reviews labelled late, cold_food, wrong_item, rude_rider, praise, other |
| `module06/varnika_paints_q1_fy27_transcript.txt` | 02 | Fictional paint-company earnings-call transcript |
| `module06/marketplace_listings.csv` | 06 | 200 messy seller listings across 8 categories, with gold labels |
| `module06/tripkart_policy.txt` | 07 | Nine-point travel-agency customer policy |
| `module06/travel_bot_test_messages.csv` | 07 | 40 traveller messages with expected handling, including unsafe and injection attempts |

## Building the PDF yourself

```
python guide/build.py
```

The guide's chapters are HTML files in `guide/src/`. The build script joins them and prints an A4 PDF with Microsoft Edge or Google Chrome in headless mode.
