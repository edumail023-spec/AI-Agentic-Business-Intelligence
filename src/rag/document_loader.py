from pathlib import Path


def load_business_documents():

    documents_path = Path("data/documents")

    documents = []

    for file_path in documents_path.glob("*.txt"):

        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()

        documents.append({
            "filename": file_path.name,
            "content": content
        })

    return documents


if __name__ == "__main__":

    documents = load_business_documents()

    print("Business documents loaded successfully!")

    for document in documents:

        print("\nDocument:")
        print(document["filename"])

        print("\nContent:")
        print(document["content"][:500])