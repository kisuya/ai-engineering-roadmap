"""문서 도우미 시작 코드. 학습자는 이 파일에서 검색과 응답 검사를 수정한다."""


def select_context(question, documents, strategy):
    """first는 첫 문서 한 건, ranked는 질문과 태그가 가장 많이 겹치는 문서 한 건."""
    if strategy == "first":
        return documents[:1]
    # 연습할 부분: 현재 ranked도 늘 첫 문서만 반환한다.
    return documents[:1]


def answer(question, documents, model, strategy="ranked"):
    """선택한 문서로 모의 API를 호출해 status, answer, evidence_ids를 반환한다."""
    context = select_context(question, documents, strategy)
    if not context:
        return {"status": "no_evidence", "answer": "", "evidence_ids": []}

    reply = model(question, context)
    if not isinstance(reply, dict):
        # 연습할 부분: 예상하지 못한 응답을 어떻게 처리하는지 검사한다.
        return {"status": "ok", "answer": str(reply), "evidence_ids": []}
    return {"status": "ok", "answer": reply["answer"], "evidence_ids": reply["evidence_ids"]}
