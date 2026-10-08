from src.rag.document_loader import load_business_documents


def search_documents(question):

    documents = load_business_documents()

    question_words = set(
        question.lower().split()
    )

    results = []

    for document in documents:

        content = document["content"]

        paragraphs = content.split("\n\n")

        for paragraph in paragraphs:

            paragraph_words = set(
                paragraph.lower().split()
            )

            score = len(
                question_words.intersection(paragraph_words)
            )

            if score > 0:

                results.append({
                    "score": score,
                    "filename": document["filename"],
                    "content": paragraph.strip()
                })

    results.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return results


if __name__ == "__main__":

    question = input(
        "Ask a question about ShopSphere policies: "
    )

    results = search_documents(question)

    print("\nRelevant information")
    print("====================")

    if not results:

        print("No relevant information found.")

    else:

        for result in results[:3]:

            print(
                f"\nScore: {result['score']}"
            )

            print(
                f"Source: {result['filename']}"
            )

            print(
                f"Content: {result['content']}"
            )