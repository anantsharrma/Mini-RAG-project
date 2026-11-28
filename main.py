from app.ingestion.loaders import load_file

documents = load_file("data/raw/sample.docx")

print("Number of documents:", len(documents))

for index, document in enumerate(documents[:3]):
    print(f"\nDocument {index + 1}")
    print("Type:", type(document))
    print("Metadata:", document.metadata)
    print("Content preview:")
    print(document.page_content[:500])
