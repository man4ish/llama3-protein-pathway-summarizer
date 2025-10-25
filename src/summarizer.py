from textwrap import dedent
from src.llama_runner import run_llama3

def build_prompt(protein_dict: dict) -> str:
    """Build a formatted prompt for Llama 3 summarization."""
    annotation_text = ""
    for prot, ann in protein_dict.items():
        go_bp = ", ".join(ann.get("GO_BP", []))
        go_mf = ", ".join(ann.get("GO_MF", []))
        react = ", ".join(ann.get("Reactome", []))
        annotation_text += (
            f"\n• {prot}\n"
            f"  - GO Biological Process: {go_bp}\n"
            f"  - GO Molecular Function: {go_mf}\n"
            f"  - Reactome Pathways: {react}\n"
        )

    prompt = dedent(f"""
    Summarize the functional roles and biological relevance of the following proteins
    based on their GO and Reactome annotations.

    Output format:
    1. Key Functions
    2. Pathways Involved
    3. Biological Relevance

    Input Annotations:
    {annotation_text}
    """)
    return prompt.strip()


def summarize_proteins(protein_list):
    prompt = "Summarize the key functions, pathways, and biological relevance for these proteins:\n"
    prompt += "\n".join(protein_list)
    prompt += (
        "\nProvide output in scientific format grouped by protein name. "
        "Include key functions, involved pathways, and diseases if relevant."
    )

    return run_llama3(prompt)
