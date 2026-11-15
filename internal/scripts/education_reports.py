"""Reusable learner handouts and instructor plans from the education design data."""
from model import indexed


def anchor(value):
    return value.replace('.', '-').lower()


def education_outputs(data, table):
    abilities = indexed(data, 'universal_competency')
    profiles = indexed(data, 'learner_profile')
    active_profiles = [p for p in data['learner_profile'] if p['status'] != 'deprecated']
    methods = indexed(data, 'instructional_method')
    references = indexed(data, 'education_reference')
    competencies = indexed(data, 'competency')
    technologies = indexed(data, 'technology')
    areas = indexed(data, 'area')
    module = next(m for m in data['module'] if m['id'] == 'module.f0-framing-verification')
    design = module['education_design']
    activities = {a['id']: a for a in design['activities']}
    assessments = {a['id']: a for a in design['assessments']}
    keys = {k['case_id']: k for k in design['instructor_answer_keys']}
    kinds = {'diagnostic': '진입 진단', 'formative': '형성평가', 'performance': '수행 평가',
             'independent': '독립 수행', 'retention_transfer': '유지와 전이'}
    policies = {'none': 'AI 없이 수행', 'allowed': 'AI 허용, 도움 공개',
                'mixed': '직접 수행, AI 활용과 AI 없는 설명을 단계별로 구분'}

    def uc_link(cid, prefix=''):
        return f'[{abilities[cid]["name"]}]({prefix}#{anchor(cid)})'

    def reference_links(ids):
        return ', '.join(f'[{references[rid]["title"]}]({references[rid]["url"]})' for rid in ids)

    def cards(case):
        text = f'#### {case["title"]}\n\n{case["brief"]}\n\n'
        for card in case['source_cards']:
            text += f'**{card["id"].rsplit(".", 1)[-1]}: {card["title"]}**\n\n'
            if card['title'] == '대안별 제공 정보':
                text += '\n'.join('- ' + part for part in card['text'].split(' / ')) + '\n\n'
            else:
                text += card['text'].rstrip() + '\n\n'
        return text

    learner = '# F0: AI와 함께 문제를 정의하고 검증하기\n\n'
    learner += ('AI를 사용할지 결정하고 문제를 설명하며, 제안을 근거와 대조해 수정하는 연습을 한다. '
                '코딩 경험은 필요하지 않다. 종이 자료와 계산기로도 진행할 수 있다.\n\n')
    learner += '[F 공통 역량과 기반](../foundations/README.md) / [전체 학습 과정](../CURRICULUM.md) / [전체 지도](../../README.md)\n\n'
    learner += '## F0에서 기르는 역량\n\n'
    learner += ('진단에서 이미 할 수 있는 행동은 기존 결과물로 확인하고 필요한 부분만 연습한다. '
                '이 역량은 이후 F1/F2와 전문 트랙의 프로젝트에서도 계속 사용한다.\n\n')
    for i in range(1, 7):
        aid = f'F0.{i}'
        learner += f'<a id="area-f0-{i}"></a>\n\n### {aid} {areas[aid]["name"]}\n\n{areas[aid]["definition"]}\n\n'
        for row in data['universal_competency']:
            if row['area_id'] != aid:
                continue
            learner += f'<a id="{anchor(row["id"])}"></a>\n\n**{row["name"]}**: {row["observable_outcome"]}\n\n'
            learner += f'남길 결과물: {row["assessment_artifact"]}.\n\n'
            linked = [competencies[cid]['technology_id'] for cid in row['technical_competency_ids']]
            learner += '전문 기술로 이어가기: ' + ', '.join(
                f'[{technologies[tid]["name"]}](../TECHNOLOGY_CATALOG.md#{anchor(tid)})'
                for tid in linked) + '\n\n'
    learner += '## 성취 수준과 학습자별 경로\n\n'
    learner += ('여기서 사용하는 P1~P5는 과업별 학습 목표를 나타낸다. 연령이나 학력에 따른 등급이 아니다. '
                '같은 사람도 과업마다 수준이 다를 수 있다. 스스로 설명하고 수행할 수 있는지를 기준으로 확인한다.\n\n')
    learner += table(['성취 수준', '수행', '확인할 증거'], [
        [p['id'] + ' ' + p['name'], p['definition'], p['expected_evidence']] for p in data['proficiency_level']])
    learner += '\n아래는 학습 맥락에 맞춘 예시다. 출발 수준과 목표는 진단 후 바꿀 수 있다.\n\n'
    learner += table(['학습 맥락', '목표', '경로 조합 예시', '결과물 예시'], [
        [p['name'], p['goal'], ', '.join(p['area_ids']), p['artifact_example']] for p in active_profiles])
    learner += '\n## 문제 정의와 AI 결과 검증 실습\n\n'
    learner += ('주어진 자료에서 조건과 누락 정보를 찾고 AI 제안을 계산과 근거로 검사한다. '
                '선택하거나 보류한 이유를 직접 설명하는 것이 목표다. 이 모듈은 특정 과업의 P2 행동을 연습한다.\n\n')
    learner += '**준비**\n\n' + '\n'.join('- ' + s for s in design['entry_requirements']) + '\n\n'
    learner += '**학습 목표**\n\n' + '\n'.join('- ' + o['statement'] for o in design['objectives']) + '\n\n'
    learner += ('### 실습지\n\n각 항목에 내용을 채운다. 출처는 아래 사례의 S1, S2와 세부 항목으로 표시한다. '
                'S3는 검토 대상인 합성 AI 응답이며 사실을 입증하는 근거로 사용하지 않는다.\n\n')
    learner += '\n'.join(f'{i}. {s}' for i, s in enumerate(design['learner_materials'], 1)) + '\n\n'
    learner += '**문제와 조건을 정리하는 양식**\n\n'
    learner += table(['항목', '내가 작성할 내용'], [
        ['문제와 사용자', ''], ['성공 기준', ''], ['반드시 지킬 조건', ''],
        ['추가로 확인할 정보', ''], ['AI에 맡길 일과 직접 할 검사', ''],
    ]) + '\n'
    learner += '**주장을 검사하는 양식**\n\n'
    learner += table(['주장', '사실/계산/추론/제안', '근거의 위치와 직접 계산', '확인/오류/미확인', '수정할 내용'], [['', '', '', '', ''] for _ in range(3)]) + '\n'
    learner += ('협업 지시문에는 목표, 사용할 자료와 제약, 원하는 출력, AI가 추정하지 말고 질문해야 할 부분을 적는다. '
                '예를 들어 “S1의 조건을 S2의 대안과 대조하고 계산식과 미확인 항목을 표로 보여줘. '
                '최종 선택은 내가 검증한 뒤 결정할게.”처럼 역할을 정할 수 있다.\n\n')
    learner += '### 수업에서 하는 일\n\n'
    learner += table(['활동', '할 일', '남길 결과물'], [
        [a['name'], a['learner_action'], a['artifact']] for a in design['activities']])
    for variant in design['lesson_variants']:
        learner += f'\n<a id="{anchor(variant["id"])}"></a>\n\n### {variant["title"]}\n\n'
        learner += variant['delivery'] + '\n\n'
        learner += '**안내 실습**\n\n' + cards(variant['practice_case'])
        learner += ('**개인 과제**\n\n처음 10분은 AI 없이 문제와 조건을 정리하고 계산한다. '
                    '다음 10분은 허용된 AI 도구 또는 제공된 S3를 비교하며 수정한다. '
                    '마지막 5분은 AI 없이 해결 흐름과 조건 변화에 대한 판단을 설명한다. '
                    '합성 응답 카드로 연습했다면 실제 도구 사용과 구분해 기록한다.\n\n')
        learner += cards(variant['independent_case'])
        learner += '**피드백에서 생각할 질문**\n\n' + '\n'.join('- ' + q for q in variant['coaching_questions']) + '\n'
    learner += '\n### 7~14일 뒤 다시 해볼 문제\n\n'
    learner += cards(design['lesson_variants'][0]['transfer_case'])
    learner += ('실습지의 검사 방법을 다시 사용하고 이전 문제와 같은 원리, 달라진 조건을 적는다. '
                '앞선 문제의 답을 보지 않고 새로운 조건에서도 같은 방법을 적용해 본다.\n\n')
    learner += '## 평가와 보충\n\n'
    learner += table(['평가', '수행', 'AI 사용'], [
        [kinds[a['kind']], a['task'], policies[a['ai_policy']]] for a in design['assessments']])
    learner += '\n각 항목에서 확인할 기본 행동은 다음과 같다.\n\n'
    learner += table(['항목', '스스로 수행할 기본 기준'], [[r['name'], r['descriptors']['2']] for r in design['rubric']])
    learner += '\n' + '\n'.join('- ' + s for s in design['completion_criteria']) + '\n\n'
    learner += '**보충 방법**\n\n' + '\n'.join('- ' + s for s in design['feedback_and_remediation'][:4]) + '\n\n'
    learner += '## 다음에 공부할 것\n\n'
    learner += ('직접 제작하고 싶다면 F2의 명세와 테스트를, 데이터와 근거를 다루고 싶다면 T1을 선택한다. '
                '평가 방법은 T5, 제품과 업무의 변화는 T6로 이어진다. 모델 원리를 더 깊게 공부하려면 F1을 보충한다.\n\n')
    learner += design['next_module_condition'] + '\n\n'
    learner += '[Agent Engineer 진입 진단](AGENT_ENGINEER.md#module-agent-entry) | [분야별 기술](../TECHNOLOGY_CATALOG.md)\n'

    instructor = '# F0 Studio: 수업과 평가를 진행하는 방법\n\n'
    instructor += ('성인의 문제 정의와 AI 결과 검증을 다루는 보충 모듈이다. '
                   '계산과 자료의 일관성, 목표와 활동 및 평가의 연결을 검토한 설계안이며 실제 수업은 아직 시행하지 않았다. '
                   '수업 효과와 적정 시간, 평가자 일치도는 파일럿에서 확인해야 한다.\n\n')
    instructor += '[학습자용 실습지와 사례 카드](../docs/learning/F0_PROBLEM_SOLVING.md) | [전체 지도](../README.md)\n\n'
    instructor += '## 공통 모듈 설계\n\n'
    instructor += ('기술이나 범용 역량의 목표를 정하고, 이를 입증할 평가와 결과물을 먼저 설계한다. '
                   '그 수행을 연습하는 활동과 피드백을 배치한다. 연결은 **역량 → 학습 목표 → 활동 → 평가 → 수행 증거**로 확인한다.\n\n')
    template = [
        ['정체성과 대상', '안정 Module ID, 이름, 대상 프로필과 학습 맥락'],
        ['진입과 목표', '선수 진단, 역량별 P 목표와 관찰 가능한 학습 목표. 기술 자료의 깊이 L은 별도 관리'],
        ['기술과 자료', '기저 기술, 참고 강의, 연구와 공식 지침, 실제 읽은 범위와 한계'],
        ['수업과 실습', '교수법 선택 이유, 수업 순서와 시간 배분, 안내 실습과 개방형 과제'],
        ['강사와 학습자 자료', '사전 준비, 진행과 코칭 질문, 실습지와 사례 자료, 강사용 예시 답안'],
        ['평가와 보충', '진단, 형성, 수행, 독립 및 지연 평가, AI 사용 조건, 행동 루브릭과 재평가'],
        ['수료와 연결', '항목별 완료 조건, 후속 모듈의 진입 조건, 도메인 및 모달리티의 추가 준비'],
        ['성취 증거', '개인 산출물, 과정과 도움 기록, 관찰과 판정, 미충족 행동 및 다음 학습'],
    ]
    instructor += table(['표준 모듈의 구성', '반드시 정할 내용'], template)
    instructor += '\n### 새 모듈에 재사용할 작성 양식\n\n'
    instructor += table(['항목', '작성할 내용'], [
        [name, ''] for name in ['모듈 ID와 이름', '목표 역량', '대상 학습 맥락', '선수 진단과 보충',
                               '역량별 P 목표', '관찰 가능한 학습 목표', '기저 기술', '참고 강의와 연구 및 읽은 범위',
                               '교수법과 선택 이유', '수업 순서와 운영 시간', '안내 실습', '새 문제 또는 프로젝트',
                               '강사 준비와 진행, 코칭 질문', '학습자 자료와 실습지', '평가와 AI 사용 조건',
                               '행동 루브릭과 필요한 산출물', '피드백과 보충, 재평가', '완료 조건',
                               '후속 모듈과 진입 조건', '실제 수행 증거와 검토 한계']])
    instructor += ('\n기존 Agent Engineer 모듈은 기술 목표와 강의 자료를 재사용한다. '
                   '이번 대표 모듈은 교수안과 평가 연결을 구체화한 예시다. 다른 여섯 모듈의 수업안과 효과까지 검증한 것으로 확대하지 않는다.\n\n')
    instructor += '<a id="content-template"></a>\n\n### 교육 콘텐츠를 확장하는 작성 틀\n\n'
    instructor += ('[교육 콘텐츠](../docs/learning/CONTENTS.md)는 여러 과정에서 필요한 부분을 선택해 쓰는 주제별 본문이다. '
                   '기준 데이터는 [교육 단위](data/education/content_units.json)에 모은다. '
                   '과정이나 강의마다 같은 설명을 복사하지 않고 교육 단위의 배치와 선택 범위를 연결한다.\n\n')
    instructor += table(['항목', '작성할 내용'], [
        ['주제와 범위', '다룰 질문, 포함할 기술과 제외할 범위, 소속 세부 영역'],
        ['학습 목표', '학습자가 설명하거나 구현하고 검증할 수 있어야 하는 행동'],
        ['선수지식', '직접 구현에 필요한 기술 참조와 교육에서 선택할 깊이. API 활용과 모델 내부 구현을 구분'],
        ['핵심 설명', '동작 원리와 가정, 비교할 대안, 적용 조건과 실패 양상'],
        ['사례', '입력과 조건, 단계별 처리, 확인할 결과. 합성 사례와 실제 실행 결과를 구분'],
        ['실습', '수행 과제와 환경, 사용할 데이터와 도구, 정상 및 실패 조건'],
        ['평가', '제출 산출물, 확인 기준과 이해 질문. 실제 수업 전에는 통과점과 시간의 적정성을 미확정으로 표시'],
        ['강의 자료', '검토한 학기, 정확한 원문 위치, 교육 깊이와 필수 및 선택. 예정 주제는 별도 연결'],
        ['교육 배치', '사용할 경로와 블록, 핵심 및 보충과 선택 심화, 부분 선택 범위와 기존 모듈'],
        ['보완과 상태', '추가할 자료와 구현, 실행 및 전문가 검토와 수업 검증의 남은 작업'],
    ])
    instructor += ('\n현재 39개 단위는 작성 초안이며 RAG, Harness, 메모리와 Judge 평가에는 합성 사례를 담았다. '
                   '강의 원문의 요구, 우리가 작성한 해설과 실습 제안, 실제로 관측한 수행 결과를 각각 관리한다. '
                   '새 실습을 제안해도 참고 강의의 교육 깊이나 필수 여부를 바꾸지 않는다. '
                   '구현 코드와 실행 환경, 강사의 오류 대응과 루브릭 사례는 실습 실행 및 수업 준비 단계에서 보완한다.\n\n')
    instructor += '<a id="content-review"></a>\n\n### 주제별 제작 상태와 보완 목록\n\n'
    instructor += ('학습자 본문에는 배울 내용과 실습을 먼저 제공한다. 작성 단계와 조사 및 제작의 남은 작업은 이곳에서 관리한다. '
                   '강의의 실제 확인 범위와 판정 이유는 판정 장부와 강의별 검토 기록을 함께 확인한다.\n\n')
    states = {'structured_draft': '구성 초안', 'worked_example_draft': '합성 사례 포함 초안', 'source_outline': '소개 자료 연결'}
    instructor += table(['교육 단위', '작성 상태', '보완할 작업'], [
        [f'[{u["name"]}](../docs/learning/CONTENTS.md#{anchor(u["id"])})', states[u['development_level']],
         '<br>'.join(u['remaining_work'])] for u in data.get('content_unit', [])]) + '\n'
    mapped = {tid for u in data.get('content_unit', []) for tid in u['technology_ids']}
    instructor += '**추가 자료와 본문이 필요한 기술**\n\n'
    instructor += ', '.join(f'[{t["name"]}](../docs/TECHNOLOGY_CATALOG.md#{anchor(t["id"])})'
                             for t in data['technology'] if t['id'] not in mapped) + '\n\n'
    instructor += '## 학습자에 따른 조정\n\n'
    instructor += '모든 맥락에서 기존 지식과 실제 수행, 독립 설명과 필요한 도움을 먼저 확인한다.\n\n'
    instructor += table(['맥락', '수업 조정'], [[p['name'], p['adaptation']] for p in active_profiles])
    instructor += ('\n사용할 도구와 자료는 교육기관의 환경에 맞춰 준비한다. '
                   '도구를 사용할 수 없으면 합성 응답 카드로 진행하고, 실제 도구 사용과 구분해 기록한다.\n\n')
    instructor += '## 교수학습 방법의 선택과 근거\n\n'
    instructor += ('아래 적용안은 자체 설계다. 개념을 설명하는 지침, 연구 종합과 경험적 연구의 근거 범위를 구분한다. '
                   '대표 모듈에서는 선택한 방법을 활동에 연결하며, 모든 방법을 하나의 수업에 넣지 않는다.\n\n')
    for method in data['instructional_method']:
        selected = method['id'] in design['instructional_method_ids']
        instructor += f'<a id="{anchor(method["id"])}"></a>\n\n### {method["name"]}\n\n'
        instructor += ('대표 모듈에 적용한다. ' if selected else '다른 모듈에서 선택할 후보이며 대표 수업에는 별도 활동으로 적용하지 않았다. ')
        instructor += method['suitable_competencies'] + '에 사용을 검토한다. ' + method['learner_adaptation'] + '\n\n'
        instructor += f'수업 구성: {method["lesson_structure"]} 피드백: {method["feedback"]} 평가: {method["assessment"]}\n\n'
        instructor += f'근거 범위: {method["evidence_scope"]}. {reference_links(method["reference_ids"])}\n\n'
    instructor += '## 대표 모듈의 목표와 평가 연결\n\n'
    instructor += table(['목표', '관찰할 역량', '연습 활동', '평가'], [
        [o['statement'], ', '.join(abilities[cid]['name'] for cid in o['competency_ids']),
         ', '.join(activities[aid]['name'] for aid in o['activity_ids']),
         ', '.join(kinds[assessments[aid]['kind']] for aid in o['assessment_ids'])] for o in design['objectives']])
    instructor += '\n## 성인 대상 수업안\n\n'
    instructor += ('팀 학습 행사 비교로 연습하고 지역 모임 제공품 비교를 개인 과제로 수행한다. '
                   '이 모듈은 공통 역량을 보충하는 수업 예시이며, F2나 T4의 완성된 전문 과정 또는 타 강사 이전 검증을 대신하지 않는다.\n\n')
    for variant in design['lesson_variants']:
        instructor += f'\n<a id="{anchor(variant["id"])}"></a>\n\n### {variant["title"]}\n\n{variant["delivery"]}\n\n'
        instructor += '**수업 전 준비**\n\n' + '\n'.join('- ' + s for s in variant['preparation']) + '\n\n'
        instructor += table(['활동과 시간', '강사 진행', '학습자 수행', '관찰과 피드백'], [
            [activities[s['activity_id']]['name'] + f' ({s["minutes"]}분)', s['instructor'], s['learner'], s['feedback']]
            for s in variant['steps']])
        instructor += '\n**코칭 질문**\n\n' + '\n'.join('- ' + q for q in variant['coaching_questions']) + '\n\n'
        instructor += '**강사용 계산과 답안 예시**\n\n'
        for key in ['practice_case', 'independent_case']:
            case = variant[key]
            answer = keys[case['id']]
            instructor += f'**{case["title"]}**\n\n' + '\n'.join('- ' + c for c in answer['expected_calculations']) + '\n\n'
            instructor += answer['decision'] + '\n\n검사할 오류: ' + ', '.join(answer['critical_errors']) + '.\n\n'
            instructor += '강사 작성 예시: ' + answer['worked_example'] + '\n\n'
    answer = keys['case.shared.transfer']
    instructor += '### 지연 평가의 답안과 판정\n\n' + '\n'.join('- ' + c for c in answer['expected_calculations']) + '\n\n'
    instructor += answer['decision'] + '\n\n' + answer['worked_example'] + '\n\n'
    instructor += ('예산을 130,000원으로 바꿨을 때와 비교해, B를 선택했던 기억을 반복하는지 새 조건을 검사하는지 본다. '
                   '위 예시는 가상 답안이며 실제 학습자나 모델의 수행 기록이 아니다.\n\n')
    instructor += '## 평가와 루브릭\n\n'
    instructor += table(['평가', 'AI 조건', '필요한 산출물', '판정의 범위'], [
        [kinds[a['kind']], policies[a['ai_policy']], ', '.join(a['required_artifacts']), a['decision_rule']]
        for a in design['assessments']])
    instructor += '\n' + table(['항목', '0: 미수행', '1: 도움 필요', '2: 기본 수행', '3: 조건 변화에 대응'], [
        [r['name']] + [r['descriptors'][str(i)] for i in range(4)] for r in design['rubric']])
    instructor += ('\n점수는 이 과업의 행동 관찰을 정리하는 도구다. 표준화된 척도나 전반적 지능 점수가 아니다. '
                   '한 번의 P2 과업 수행을 다른 역량의 P2나 P3~P5로 확대하지 않는다.\n\n')
    instructor += '**완료 조건**\n\n' + '\n'.join('- ' + s for s in design['completion_criteria']) + '\n\n'
    instructor += '**보충과 재평가**\n\n' + '\n'.join('- ' + s for s in design['feedback_and_remediation']) + '\n\n'
    instructor += '## 과업에 맞춘 공통 품질 책임\n\n'
    instructor += table(['요구', '이 모듈의 행동'], [[q['requirement_id'], q['action']] for q in design['q_applications']])
    instructor += ('\nQ1~Q6는 목표 과업에서 책임질 수준까지 적용한다. F0의 검증과 책임 수행, '
                   'F2의 소프트웨어 검증, 전문 트랙의 운영 검증은 각각 과업과 깊이를 정한다.\n\n')
    instructor += '## 개인의 성취 증거를 남기는 방법\n\n'
    instructor += ('학습자별 기록에는 가명 ID, 모듈과 수업안, 평가와 역량, 해당 P 목표, 평가 시점과 평가자, '
                   '산출물의 위치와 해시, 루브릭별 관찰, AI 및 사람의 도움, 판정 이유와 다음 행동을 남긴다. '
                   '미제출이나 미관찰은 실패 점수로 채우지 않는다. 현재 실제 학습자 기록은 등록하지 않았다.\n\n')
    instructor += ('독립 평가의 산출물과 설명이 연결돼야 해당 과업의 성취를 판정한다. '
                   '형성평가와 도움을 받은 실습은 피드백 근거로 남긴다. 지연 평가는 유지와 전이에 대한 별도 관찰이다. '
                   '평가에서 드러난 미충족 행동을 진단과 후속 모듈 선택에 되돌리고, 반복되는 오류는 실습 자료의 개선에 반영한다.\n\n')
    instructor += '## 검토한 자료와 적용 범위\n\n'
    instructor += ('공식 프레임워크의 분류와 자체 F0/P 모델을 구분한다. '
                   'UNESCO와 OECD의 학교 교육 자료를 성인의 효과 검증으로 사용하지 않는다. '
                   'Stanford 강의는 기존 전문 기술 자료로 연결하며, F0 수업의 공식 근거로 추가하지 않았다.\n\n')
    instructor += '아래 연결은 이 교육 설계의 분석이며 공식 동등성이나 인증을 뜻하지 않는다.\n\n'
    instructor += table(['참고 체계', '원문의 구성 개념', '연결 분야', '자체 적용안'], [
        [f'[{r["title"]}]({r["url"]})', c['source_construct'], ', '.join(c['area_ids']), c['application']]
        for r in data['education_reference'] for c in r.get('design_connections', [])]) + '\n'
    for reference in data['education_reference']:
        instructor += f'<a id="{anchor(reference["id"])}"></a>\n\n**[{reference["title"]}]({reference["url"]})**\n\n'
        year = reference['publication_year'] or '발행연도 미기재'
        instructor += f'{reference["author"]}, {year}. 확인 범위: {reference["review_scope"]}; {reference["locator"]}.\n\n'
        instructor += '출처 확인: ' + reference['authority_basis'] + '\n\n'
        instructor += reference['finding'] + '\n\n적용 한계: ' + reference['limitation'] + '\n\n'
    instructor += '## 수업 검토와 남은 확인\n\n'
    instructor += '\n'.join('- ' + s for s in design['validation_limits']) + '\n\n'
    instructor += ('첫 시행에서는 활동별 실제 시간, 요청한 도움, 독립 과제의 오류와 지연 수행을 수집한다. '
                   '강사 두 명이 같은 익명 산출물을 독립 채점해 기준의 차이를 검토하고 수정한다. '
                   '단순 전후 변화와 수업의 인과 효과는 구분한다.\n')
    return {'docs/learning/F0_PROBLEM_SOLVING.md': learner,
            'internal/INSTRUCTOR_GUIDE.md': instructor}
