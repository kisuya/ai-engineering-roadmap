"""강사용 완료 예제. 실습 폴더의 복사본에서 document_qa.py로 사용한다."""


def select_context(question, documents, strategy):
    active = [doc for doc in documents if doc["active"]]
    if strategy == "first":
        return active[:1]

    terms = set(question.split())
    matches = []
    for doc in active:
        score = len(terms.intersection(doc["tags"]))
        if score:
            matches.append((score, doc))
    matches.sort(key=lambda match: (-match[0], match[1]["id"]))
    return [doc for _, doc in matches[:1]]


def answer(question, documents, model, strategy="ranked"):
    context = select_context(question, documents, strategy)
    if not context:
        return {"status": "no_evidence", "answer": "", "evidence_ids": []}

    invalid = {"status": "api_error", "answer": "", "evidence_ids": []}
    reply = model(question, context)
    if not isinstance(reply, dict):
        return invalid
    text = reply.get("answer")
    references = reply.get("evidence_ids")
    if not isinstance(text, str) or not text.strip():
        return invalid
    if not isinstance(references, list) or not references:
        return invalid
    sent = {doc["id"] for doc in context}
    if any(not isinstance(ref, str) or ref not in sent for ref in references):
        return invalid
    return {"status": "ok", "answer": text, "evidence_ids": references}
