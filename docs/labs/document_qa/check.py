"""제공된 사례의 기대값과 독립적으로 기록한 호출 문맥을 함께 대조한다."""
import argparse
import json
from pathlib import Path

from document_qa import answer


def run_case(respond, documents, case, strategy):
    calls = []

    def model(question, context):
        calls.append([doc["id"] for doc in context])
        first = context[0]
        if case.get("reply") == "bad_shape":
            return ["unexpected"]
        if case.get("reply") == "unread":
            return {"answer": first["text"], "evidence_ids": [case["unread_id"]]}
        return {"answer": first["text"], "evidence_ids": [first["id"]]}

    try:
        actual = respond(case["question"], documents, model, strategy)
    except Exception as exc:
        actual = {"error": type(exc).__name__, "detail": str(exc)}
    expected = case["expect"]
    matches = actual == {key: expected[key] for key in ("status", "answer", "evidence_ids")}
    return matches and calls == expected["calls"], calls, actual


def main():
    parser = argparse.ArgumentParser(description="문맥, 기대값과 실제 응답을 비교합니다.")
    parser.add_argument("set", choices=["practice", "independent", "transfer"])
    parser.add_argument("--case", help="한 사례만 실행")
    parser.add_argument("--compare", action="store_true", help="고정 문서와 검색 문서를 같은 질문으로 비교")
    args = parser.parse_args()
    bundle = json.loads(Path(__file__).with_name(args.set + ".json").read_text(encoding="utf-8"))
    cases = [case for case in bundle["cases"] if args.case is None or case["id"] == args.case]
    if not cases:
        parser.error("해당 ID의 사례가 없습니다.")
    passed = True
    active_ids = {doc["id"] for doc in bundle["documents"] if doc["active"]}
    for strategy in (["first", "ranked"] if args.compare else ["ranked"]):
        for case in cases:
            ok, calls, actual = run_case(answer, bundle["documents"], case, strategy)
            print(strategy, case["id"], "PASS" if ok else "FAIL",
                  json.dumps({"calls": calls, "result": actual}, ensure_ascii=False))
            if not ok:
                print("  expected", json.dumps(case["expect"], ensure_ascii=False))
            if strategy == "ranked" and not ok:
                passed = False
            if any(doc_id not in active_ids for call in calls for doc_id in call):
                print("  사용할 수 없는 문서를 모델에 전송했습니다.")
                passed = False
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
