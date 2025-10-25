# Llama3 Protein Pathway Summarizer

This project demonstrates how to use **Meta’s Llama 3** model (via [Ollama](https://ollama.ai)) to generate structured scientific summaries of **proteins** and their associated **pathways**.
It takes protein names (e.g., `SOD1`, `CAT`) and produces concise, biologically meaningful summaries describing their **functions**, **pathway participation**, and **disease relevance**.

---

## Overview

The goal of this project is to showcase how large language models can assist in **biological knowledge synthesis** by integrating textual annotations and generating interpretable summaries for research and publication.

The summarizer:

* Uses **Llama 3** locally through Ollama
* Generates structured summaries for each protein
* Requires no external API keys or internet access
* Can be easily extended to other biological entities such as GO terms, pathways, or diseases

---

## Features

* Summarizes **protein functions**, **biological pathways**, and **associated diseases**
* Fully **local and offline** inference using Llama 3
* Modular, production-ready architecture (`src/` directory)
* Simple interface for adding or modifying protein lists
* Easily extensible for GO, KEGG, or Reactome-based datasets

---

## Example Output

```
Running protein/pathway summarization using Llama 3...

========= GENERATED SUMMARY =========

Here is a summary of the key functions, pathways, and biological relevance for SOD1 and CAT:

**SOD1 (Superoxide Dismutase 1)**

* **Key Function:** Converts superoxide radicals to oxygen and hydrogen peroxide, playing a crucial role in maintaining cellular redox balance.
* **Involved Pathways:**
        + Antioxidant defense pathway: SOD1 is part of the first line of defense against oxidative stress.
        + Cell signaling pathways: SOD1 modulates cell signaling pathways by regulating ROS levels and interacting with signaling molecules.
* **Biological Relevance:** Mutations in SOD1 have been linked to Amyotrophic Lateral Sclerosis (ALS), a neurodegenerative disease characterized by motor neuron degeneration.
* **Diseases:** ALS, Parkinson's disease, and other neurodegenerative disorders.

**CAT (Catalase)**

* **Key Function:** Converts hydrogen peroxide to water and oxygen, neutralizing oxidative stress-induced damage.
* **Involved Pathways:**
        + Antioxidant defense pathway: CAT is a key enzyme in the antioxidant defense system, protecting against oxidative damage.
        + Cell metabolism pathway: CAT regulates H2O2 levels, which affects cell metabolism and signaling pathways.
* **Biological Relevance:** CAT plays a crucial role in maintaining cellular redox balance, particularly in tissues exposed to high levels of oxygen, such as the lungs.
* **Diseases:** Deficiencies in CAT have been linked to various diseases, including:
        + Chronic obstructive pulmonary disease (COPD)
        + Pulmonary fibrosis
        + Neurodegenerative disorders (e.g., Parkinson's disease)

Note: While SOD1 and CAT are both antioxidant enzymes, their specific functions and biological relevance differ.
```

---

## Requirements

* **Python 3.9+**
* **Ollama** installed and configured
  → [Download Ollama](https://ollama.ai/download)

Make sure **Llama 3** is available locally:

```bash
ollama pull llama3:latest
```

---

## Run

```bash
python main.py
```

You can modify the `proteins` list inside `main.py` to summarize other proteins of interest.

---

## Project Structure

```
llama3-protein-pathway-summarizer/
├── src/
│   ├── __init__.py
│   ├── llama_runner.py
│   └── summarizer.py
├── main.py
├── requirements.txt
├── README.md
├── LICENSE
└── examples/
    └── example_output.txt
```

---

## Future Enhancements

* Integration with UniProt or Reactome APIs for automatic annotation retrieval
* Support for pathway-based summarization (GO terms, KEGG, etc.)
* JSON export for automated reporting pipelines
* Web-based interface for interactive exploration


