import os
from langchain_community.document_loaders import WebBaseLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter

def extract_iso_summary(url, output_dir="data/iso_standards", output_file="iso_summary.txt"):
    # Load and split the webpage content
    loader = WebBaseLoader(url)
    docs = loader.load()
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    chunks = splitter.split_documents(docs)

    # Extract relevant ISO lines
    summary = []
    for chunk in chunks:
        text = chunk.page_content
        if "ISO" in text and ("Cleanroom" in text or "Biorisk" in text or "Biocontamination" in text):
            lines = text.split("\n")
            for line in lines:
                if "ISO" in line and ":" not in line:
                    summary.append(f". {line.strip()}")

    # Ensure output directory exists
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, output_file)

    # Write summary to file
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(summary))

    #print(f"ISO summary saved to {output_path}")
    return "\n".join(summary)