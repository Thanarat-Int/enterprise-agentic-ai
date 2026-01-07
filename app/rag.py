import os

DOCS_DIR = "docs"

def search_kb(question: str):
    results = []
    for filename in os.listdir(DOCS_DIR):
        path = os.path.join(DOCS_DIR, filename)
        if not os.path.isfile(path):
            continue

        with open(path, "r", encoding="utf-8") as f:
            content = f.read()

        # very simple keyword match
        if any(word.lower() in content.lower() for word in question.split()):
            results.append({
                "source": filename,
                "content": content.strip()
            })

    return results
