from src.summarizer import summarize_proteins

def main():
    print("Running protein/pathway summarization using Llama 3...\n")

    proteins = ["SOD1", "CAT"]
    summary = summarize_proteins(proteins)

    print("========= GENERATED SUMMARY =========\n")
    print(summary)
    print("\n=====================================")

if __name__ == "__main__":
    main()
