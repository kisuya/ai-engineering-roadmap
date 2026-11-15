"""Overview blocks and their scope descriptions, derived from canonical areas."""
from html import escape
from hashlib import sha256
from math import ceil
import unicodedata

from model import indexed


def technology_anchor(tid):
    return tid.replace('.', '-').lower()


def overview_asset_path(data):
    """Change the image reference whenever the actual diagram content changes."""
    digest = sha256(overview_svg(data).encode('utf-8')).hexdigest()[:12]
    return f'docs/assets/learning-roadmap-{digest}.svg'


# Korean display labels supplement the canonical English area names.
# Overview blocks describe scope; they never select technology prerequisites.
AREA_LABELS = {
    'F1': 'AI와 계산의 기반',
    'F2': '소프트웨어 엔지니어링',
    'T1': '데이터와 지식',
    'T2': '모델과 훈련',
    'T3': 'AI 시스템과 추론 실행',
    'T4': 'AI 애플리케이션과 에이전트',
    'T5': '평가와 신뢰',
    'T6': 'AI 제품과 업무 및 조직 전환',
}


TRACK_COLORS = {
    'T1': ('#e8f5f1', '#207366'), 'T2': ('#f0ecfa', '#7150a2'),
    'T3': ('#eaf2fc', '#3267a1'), 'T4': ('#fff1e2', '#a45e1d'),
    'T5': ('#fceef2', '#a34865'), 'T6': ('#eef2f5', '#53677a'),
}


def wrapped_text(value, width, size):
    """Wrap full labels without reducing type size or dropping technologies."""
    limit = width / (size * .56)
    lines, line, used = [], '', 0
    for word in value.split():
        units = sum(1.8 if unicodedata.east_asian_width(c) in 'WF' else 1 for c in word)
        if line and used + units + 1 > limit:
            lines.append(line)
            line, used = word, units
        else:
            used += units + (1 if line else 0)
            line += (' ' if line else '') + word
    return lines + ([line] if line else [])


class MapCanvas:
    def __init__(self, width, height, title, description, kind):
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc" data-map-kind="{kind}">',
            f'<title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>',
            '<style>text{font-family:-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Noto Sans KR",sans-serif;'
            'fill:#23323d}a:hover rect{stroke:#335d91;stroke-width:2}a:focus rect{stroke:#335d91;stroke-width:3}</style>',
            f'<rect width="{width}" height="{height}" fill="#fff"/>',
            '<defs><marker id="flow-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
            'markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#6c8191"/></marker></defs>',
        ]

    def text(self, x, y, value, size=22, weight=400, color='#23323d', anchor='start'):
        self.parts.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
                          f'style="fill:{color}" text-anchor="{anchor}">{escape(value)}</text>')

    def rect(self, x, y, width, height, fill='#fff', stroke='#d8e1e7', radius=16):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{radius}" '
                          f'fill="{fill}" stroke="{stroke}"/>')

    def lines(self, x, y, value, width, size=22, step=29, **kwargs):
        lines = wrapped_text(value, width, size)
        for i, line in enumerate(lines):
            self.text(x, y + i * step, line, size, **kwargs)
        return len(lines) * step

    def flow(self, path, label, x, y):
        self.parts.append(f'<path d="{path}" fill="none" stroke="#6c8191" stroke-width="2.5" '
                          'marker-end="url(#flow-arrow)" data-relation="functional-flow"/>')
        if label:
            width = len(label) * 19 + 20
            self.rect(x - width / 2, y - 22, width, 32, '#fff', 'none', 4)
            self.text(x, y, label, 19, color='#536978', anchor='middle')

    def finish(self):
        return '\n'.join(self.parts + ['</svg>']) + '\n'


def track_connections_svg(data, track_documents):
    """Functional exchanges between tracks, never a prerequisite graph."""
    areas = indexed(data, 'area')
    canvas = MapCanvas(1440, 810, '전문 트랙은 어떻게 연결되는가',
                       '여섯 트랙 사이의 자료와 기능 전달을 보여준다. 화살표는 수강 순서나 기술 선수관계가 아니다.',
                       'track-connections')
    canvas.text(48, 57, '전문 트랙은 어떻게 연결되는가', 34, 650)
    canvas.text(48, 94, '화살표는 자료와 기능이 전달되는 방향이다. 각 트랙은 별도로 공부할 수 있다.', 22, color='#61717d')
    positions = {'T1': (48, 226, 252, 224), 'T2': (412, 226, 252, 224),
                 'T3': (776, 226, 252, 224), 'T4': (1140, 226, 252, 224),
                 'T5': (48, 566, 634, 176), 'T6': (758, 566, 634, 176)}
    examples = {'T1': '훈련 데이터와 검색 가능한 지식', 'T2': '모델 구조, 훈련과 적응',
                'T3': '모델 실행, 서빙과 성능', 'T4': 'API, 검색과 도구를 사용하는 앱',
                'T5': '다른 트랙에서 사용할 평가 방법과 검증 도구',
                'T6': '사용자 문제, 제품 요구와 효과 판단'}
    # Every arrow is a functional interface, not a new canonical requires edge.
    canvas.flow('M 300 330 L 412 330', '훈련 데이터', 356, 315)
    canvas.flow('M 664 330 L 776 330', '모델', 720, 315)
    canvas.flow('M 1028 330 L 1140 330', '추론 API', 1084, 315)
    canvas.flow('M 190 226 L 190 160 L 1250 160 L 1250 226', '검색 자료와 지식', 720, 154)
    canvas.parts.append('<path d="M 365 566 V 514 M 174 514 H 1266" fill="none" stroke="#6c8191" stroke-width="2.5"/>')
    for x in [174, 538, 902]:
        canvas.flow(f'M {x} 514 V 450', '', x, 495)
    canvas.flow('M 1266 514 V 450', '평가 방법과 도구', 716, 507)
    canvas.flow('M 1362 566 V 450', '요구와 성공 기준', 1246, 550)
    for aid, (x, y, width, height) in positions.items():
        fill, accent = TRACK_COLORS[aid]
        canvas.parts.append(f'<a href="../{track_documents[aid]}" data-track-id="{aid}">')
        canvas.parts.append('<title>' + escape(areas[aid]['name']) + '</title>')
        canvas.rect(x, y, width, height, fill, 'none')
        canvas.text(x + 22, y + 35, aid, 20, 650, accent)
        canvas.lines(x + 22, y + 77, AREA_LABELS[aid], width - 44, 23, 29, weight=600)
        canvas.lines(x + 22, y + height - 45, examples[aid], width - 44, 20, 26, color='#52616d')
        canvas.parts.append('</a>')
    canvas.text(48, 784, '기술 구조의 요약이며 전체 연결을 열거한 것은 아니다. T5의 전문 평가 방법과 Q1의 공통 품질 의무는 구분한다.',
                19, color='#61717d')
    return canvas.finish()


def track_technology_svg(data, aid):
    """All technologies in their owning subareas, with no prerequisite arrows."""
    areas = indexed(data, 'area')
    children = [a for a in data['area'] if a['parent_id'] == aid]
    groups = []
    panel_width, gap, padding, chip_gap = 658, 28, 24, 16
    chip_width = (panel_width - padding * 2 - chip_gap) / 2
    for child in children:
        technologies = [t for t in data['technology'] if t['area_id'] == child['id']]
        max_lines = max((len(wrapped_text(t['name'], chip_width - 28, 21)) for t in technologies), default=1)
        chip_height = max(68, max_lines * 27 + 25)
        title_height = len(wrapped_text(child['name'], panel_width - 48, 25)) * 31
        header_height = 58 + title_height
        height = header_height + ceil(len(technologies) / 2) * (chip_height + chip_gap) + 12
        groups.append((child, technologies, chip_height, header_height, height))
    row_heights = [max(g[4] for g in groups[i:i + 2]) for i in range(0, len(groups), 2)]
    height = 174 + sum(row_heights) + gap * max(0, len(row_heights) - 1) + 90
    canvas = MapCanvas(1440, height, f'{aid} {areas[aid]["name"]} 기술 지도',
                       '큰 상자는 세부 영역이고 작은 상자는 그 영역에 속한 기술이다. 상자의 위치는 학습 순서나 필수 선수관계가 아니다.',
                       'technology-classification')
    fill, accent = TRACK_COLORS[aid]
    canvas.text(48, 56, aid + ' ' + areas[aid]['name'], 34, 650)
    canvas.text(48, 94, '세부 영역 안에서 기술의 위치와 갈래를 살펴본다.', 23, color='#61717d')
    canvas.text(48, 131, '큰 상자 = 세부 영역     작은 상자 = 소속 기술     선수지식은 별도의 표에서 확인한다.', 21, color=accent)
    y = 174
    for row in range(0, len(groups), 2):
        for column, (child, technologies, chip_height, header_height, _) in enumerate(groups[row:row + 2]):
            x = 48 + column * (panel_width + gap)
            canvas.parts.append(f'<g data-area-id="{child["id"]}">')
            canvas.rect(x, y, panel_width, row_heights[row // 2], fill, 'none')
            canvas.parts.append(f'<a href="../TECHNOLOGY_CATALOG.md#area-{child["id"].replace(".", "-").lower()}">')
            canvas.text(x + padding, y + 32, child['id'], 19, 650, accent)
            canvas.lines(x + padding, y + 66, child['name'], panel_width - 48, 25, 31, weight=650)
            canvas.parts.append('</a>')
            for i, technology in enumerate(technologies):
                nx = x + padding + (i % 2) * (chip_width + chip_gap)
                ny = y + header_height + (i // 2) * (chip_height + chip_gap)
                canvas.parts.append(f'<a href="../TECHNOLOGY_CATALOG.md#{technology_anchor(technology["id"])}" '
                                    f'data-technology-id="{technology["id"]}">')
                canvas.parts.append('<title>' + escape(technology['definition']) + '</title>')
                canvas.rect(nx, ny, chip_width, chip_height, '#fff', '#d6dee4', 10)
                canvas.lines(nx + 14, ny + 28, technology['name'], chip_width - 28, 21, 27)
                canvas.parts.append('</a>')
            canvas.parts.append('</g>')
        y += row_heights[row // 2] + gap
    canvas.text(48, height - 43, '기술 이름은 정의와 선수지식, 참고 자료로 이어진다. 다른 트랙의 기술은 각 트랙의 지도에서 살펴본다.',
                20, color='#61717d')
    return canvas.finish()


def track_prerequisites(data, aid):
    targets = {t['id'] for t in data['technology'] if t['area_id'].split('.')[0] == aid}
    return [d for d in data['dependency'] if d['relation'] == 'requires'
            and d['status'] != 'deprecated' and d['source_id'] in targets]


def roadmap_readme(data, table):
    areas = indexed(data, 'area')

    def area(aid):
        pages = {'F0': 'foundations/ai-problem-solving.md', 'F1': 'foundations/ai-computational.md',
                 'F2': 'foundations/software-engineering.md', 'T1': 'tracks/data-knowledge.md',
                 'T2': 'tracks/models-training.md', 'T3': 'tracks/systems-inference.md',
                 'T4': 'tracks/applications-agents.md', 'T5': 'tracks/evaluation-trust.md',
                 'T6': 'tracks/product-transformation.md'}
        label = AREA_LABELS.get(aid, 'AI 문제 해결과 판단')
        return f'[{label} ({aid})](docs/{pages[aid]})'

    def description(record):
        return record['definition'].replace('한다.', '합니다.').replace('다룬다.', '다룹니다.')

    text = '# AI Education Roadmap\n\n'
    text += ('AI의 원리를 이해하는 기초부터 모델과 시스템 개발, 실제 업무 적용까지 필요한 '
             '기술과 학습 자료를 정리한 로드맵입니다. 전체 지도는 분야의 위치와 연결을, '
             '상세 페이지는 세부 기술과 학습 자료를 보여줍니다.\n\n')
    text += table(['학습 자료', '내용'], [
        ['[역할별 과정](docs/pathways/README.md)',
         'Agent Engineer, Model Engineer, AI Platform Engineer, Applied AI / AX의 학습 흐름과 프로젝트.'],
        ['[공통 학습 본문](docs/topics/README.md)',
         '모델 API, RAG, 모델 훈련, 평가 등 주제별 개념과 예제, 실습 및 참고 자료.'],
    ]) + '\n'

    text += '<a id="fields"></a>\n\n## 전체 지도\n\n'
    text += ('AI의 원리와 소프트웨어 개발을 바탕으로 여섯 전문 분야가 펼쳐집니다. 각 분야에서 구현한 '
             '모델과 시스템에는 공통 품질 요건을 적용하고, 업무와 데이터 유형에 맞춰 적용 범위를 넓힙니다.\n\n')
    asset_path = overview_asset_path(data)
    text += f'![AI 교육의 전체 구조: 두 기반, 여섯 전문 분야, 공통 품질 요건과 두 적용 축]({asset_path})\n\n'
    text += f'[전체 지도 크게 보기]({asset_path})\n\n'
    text += ('지도에서 **F는 공통 역량과 기반**, **T는 전문 분야**, **Q는 구현과 운영의 공통 품질 요건**을 '
             '나타냅니다. 아래 분야 이름은 각각의 상세 페이지로 연결됩니다.\n\n')

    text += '## AI를 이해하고 구현하는 두 기반\n\n'
    text += ('AI의 수학과 모델 원리를 이해하는 지식과, 요구를 소프트웨어로 구현하고 검증하는 개발 역량을 '
             '함께 다룹니다. 두 기반은 각 전문 분야의 학습과 구현을 함께 뒷받침합니다.\n\n')
    text += table(['분야 상세', '배우는 내용'], [
        [area(aid), description(areas[aid])] for aid in ['F1', 'F2']])
    text += ('\n' + area('F0') + '에서는 AI의 한계를 이해하고 문제를 정의하며, 결과의 근거를 '
             '검증하고 판단하는 역량을 기릅니다. 이 역량은 전문 분야의 실습에서도 함께 사용합니다.\n\n')
    text += '[공통 역량과 기반의 상세 구성](docs/foundations/README.md)\n\n'

    text += '<a id="pathways"></a>\n\n<a id="tracks"></a>\n\n## 여섯 전문 분야\n\n'
    text += ('데이터를 준비하고 모델을 훈련하는 일, 모델을 실행하는 시스템과 이를 활용하는 앱을 만드는 일은 '
             '서로 연결됩니다. 평가 방법을 설계하고 제품과 업무에 적용하는 일까지 여섯 분야로 나누어 다룹니다.\n\n')
    text += table(['분야 상세', '배우는 내용'], [
        [area(aid), description(areas[aid])] for aid in AREA_LABELS if aid.startswith('T')])
    text += '\n[여섯 분야의 세부 영역과 기술 지도](docs/tracks/README.md)\n\n'

    text += '<a id="connections"></a>\n\n### 분야 사이의 연결\n\n'
    text += ('데이터와 지식(T1)은 모델 훈련(T2)에 쓰이고, 검색 자료로서 앱(T4)에 직접 연결되기도 합니다. '
             '훈련한 모델은 실행 시스템(T3)에서 서빙되며, 앱과 에이전트(T4)는 그 기능을 API로 활용합니다.\n\n')
    text += ('평가와 신뢰(T5)는 각 분야의 성능과 안전성을 검증하는 방법을 제공합니다. '
             '제품과 업무 전환(T6)에서 정한 사용자 문제와 성공 기준은 데이터 수집, 모델 선택과 시스템 설계에 반영됩니다.\n\n')
    text += ('예를 들어 문서를 검색해 답하는 앱은 검색과 모델 API, 응답 구성과 평가를 함께 사용합니다. '
             '이런 앱은 모델을 직접 훈련하지 않고도 구현할 수 있습니다. 소프트웨어 엔지니어링(F2)에서는 '
             'AI 도구를 활용한 개발을, 애플리케이션과 에이전트(T4)에서는 AI 기능을 가진 앱 자체의 구현을 배웁니다.\n\n')
    text += ('이 연결은 시스템 안에서 오가는 데이터와 기능을 설명합니다. 각 기술을 직접 구현하는 데 필요한 '
             '선수지식과 수준은 기술별 상세에 따로 표시합니다. '
             '주요 연결은 [분야 사이의 연결도](docs/CURRICULUM.md#framework)에서도 볼 수 있습니다.\n\n')

    text += '## 구현과 운영에 필요한 공통 품질 요건\n\n'
    text += ('모델과 앱을 구현할 때에는 결과의 정확성과 함께 접근 권한, 장애 복구와 운영 비용도 확인해야 합니다. '
             '모든 분야에서 함께 적용할 기준을 Q1~Q6으로 구분합니다.\n\n')
    quality_labels = {'Q1': '평가와 신뢰성', 'Q2': '보안과 신원', 'Q3': '관측과 운영',
                      'Q4': '데이터 거버넌스', 'Q5': '경제성', 'Q6': '사람과 AI의 운영'}
    text += table(['요건 상세', '확인할 내용'], [
        [f'[{quality_labels[r["id"]]} ({r["id"]})](docs/REQUIREMENT_PROFILES.md#requirement-{r["id"].lower()})',
         description(r)] for r in data['requirement']])
    text += ('\n평가와 신뢰(T5)에서는 평가 방법 자체를 설계하고 검증하는 기술을 배웁니다. '
             '공통 요건인 Q1은 각 분야에서 평가를 적용해 품질을 확인하는 기준입니다. '
             '[분야별 품질 요건](docs/quality/README.md)에서 책임 범위에 따른 학습 수준과 확인할 결과물을 볼 수 있습니다.\n\n')

    text += '## 적용 분야와 데이터 유형\n\n'
    text += ('같은 기술도 어느 업무에 쓰는지, 어떤 데이터를 다루는지에 따라 필요한 지식과 제약이 달라집니다. '
             '적용 환경인 도메인과 데이터의 유형인 모달리티를 별도로 살펴봅니다.\n\n')
    text += table(['상세 보기', '다루는 범위'], [
        ['[도메인](docs/domains/README.md)',
         'AI를 적용하는 업무와 산업, 연구 환경. 기업 업무, 소프트웨어 개발, 의료, 과학, 로보틱스 등.'],
        ['[모달리티](docs/modalities/README.md)',
         '모델이 다루는 데이터의 유형과 표현 방식. Language, Vision, Video, Audio, Multimodal, Graph, Spatial.'],
    ])
    text += ('\n의료 AI가 영상과 언어를 함께 다룰 수 있고, 같은 영상 모델을 제조업에 적용할 수도 있습니다. '
             '로보틱스의 제어와 동역학, 의료의 임상 맥락처럼 추가로 필요한 선수지식은 도메인 상세에 표시합니다. '
             '아직 학습 자료가 없는 항목도 해당 위치에서 확인할 수 있습니다.\n\n')

    text += '<a id="learning-materials"></a>\n\n## 상세 내용과 학습 자료\n\n'
    text += ('기반과 전문 분야의 상세에는 세부 영역과 학습 흐름이 있습니다. 기술 이름은 '
             '정의와 구현 선수지식, 연결된 학습 본문과 원문 자료로 이어집니다.\n\n')
    text += table(['자료', '볼 수 있는 내용'], [
        ['[기술별 설명과 참고 자료](docs/topics/TECHNOLOGY_CATALOG.md)',
         '기술의 정의와 소속 분야, 구현 선수지식, 참고 강의와 읽을 부분.'],
        ['[공통 학습 본문](docs/topics/README.md)',
         '주제별 설명과 사례, 실습 및 확인 기준. 여러 분야와 역할별 과정에서 같은 본문을 함께 읽습니다.'],
        ['[역할별 과정](docs/pathways/README.md)',
         '여러 분야를 연결한 역할별 학습 흐름과 프로젝트. Agent Engineer는 여섯 모듈의 상세 실습과 평가를 안내합니다.'],
        ['[강의별 참고 자료](docs/topics/README.md#stanford-placement)',
         '현재 정리된 참고 강의별 학습 주제와 원문 자료. 원 강의의 학기와 다루는 수준, 읽을 부분은 각 주제에서 확인합니다.'],
    ])
    text += ('\nAgent Engineer 외 세 역할의 과정은 학습 주제와 프로젝트 개요를 제공합니다. '
             '연결된 주제의 설명과 실습은 공통 학습 본문에서 이어집니다.\n')
    return text


def overview_svg(data):
    import unicodedata
    areas = indexed(data, 'area')
    pieces = [
        '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1600" height="1392" viewBox="0 0 1600 1392" role="img" aria-labelledby="title desc">',
        '<title id="title">AI Education Roadmap: 전체 구조</title>',
        '<desc id="desc">F1과 F2의 동등한 기반, T1부터 T6까지 나란한 여섯 전문 트랙, Q1부터 Q6까지 공통 품질 요건, 도메인과 모달리티의 두 독립 적용 축을 순서대로 배치한다. 트랙 블록은 분야의 범위를 설명하며 세부 기술의 선수관계나 트랙 간 수강 순서를 표시하지 않는다.</desc>',
        '<rect width="1600" height="1392" fill="#ffffff"/>',
        '<style>text{font-family:-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Noto Sans KR",sans-serif;fill:#202a34}.muted{fill:#596777}.heading{font-weight:650}.structure{fill:none;stroke:#263f56;stroke-width:3.5}a:hover rect{fill:#4d6f94;fill-opacity:.08}</style>',
    ]
    targets = []

    def text(x, y, value, size=24, cls='', anchor='start'):
        pieces.append(f'<text x="{x}" y="{y}" font-size="{size}" class="{cls}" text-anchor="{anchor}">{escape(value)}</text>')

    def wrap(value, width, size):
        def measure(part):
            return sum(size * (1 if unicodedata.east_asian_width(char) in 'WF' else 0.56)
                       for char in part)
        lines, line = [], ''
        for word in value.split():
            candidate = (line + ' ' + word).lstrip()
            if line and measure(candidate) > width:
                lines.append(line)
                line = word
            else:
                line = candidate
        if line:
            lines.append(line)
        return lines

    def paragraph(x, y, value, width, size=24, line_height=33):
        for i, line in enumerate(wrap(value, width, size)):
            text(x, y + i*line_height, line, size)

    def rect(x, y, w, h, fill='#f2f5f8', stroke='none', radius=12):
        pieces.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{stroke}"/>')

    def link(href):
        targets.append(href)
        pieces.append('<g>')

    def end_link(x, y, w, h, label):
        # Visible siblings remain readable in static renderers; the hit area links
        # the whole block when the SVG is opened directly in a browser.
        pieces.append('</g>')
        target = escape(targets.pop(), quote=True)
        pieces.append(f'<a href="{target}" xlink:href="{target}" aria-label="{escape(label, quote=True)}">'
                      f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#ffffff" fill-opacity="0" pointer-events="all"/></a>')

    def arrow(path, x, y):
        pieces.append(f'<path d="{path}" class="structure"/>')
        pieces.append(f'<polygon fill="#263f56" points="{x},{y} {x-6},{y-11} {x+6},{y-11}"/>')

    text(56, 50, 'AI Education Roadmap', 38, 'heading')
    text(1544, 50, '기반 → 전문 트랙 → 품질 요건 → 적용 확장', 24, 'muted', 'end')
    link('../foundations/ai-problem-solving.md')
    rect(56, 76, 1488, 56, '#edf3f5')
    text(78, 112, 'F0 공통 역량', 24, 'heading')
    text(300, 112, 'AI 이해 / 문제 정의 / 협업 / 검증과 판단 / 시스템 사고 / 책임', 24)
    end_link(56, 76, 1488, 56, areas['F0']['name'])

    pieces.append('<g id="layer-foundations">')
    for x, aid in [(56, 'F1'), (812, 'F2')]:
        area = areas[aid]
        link('../foundations/' + {'F1': 'ai-computational.md', 'F2': 'software-engineering.md'}[aid])
        rect(x, 152, 732, 128)
        text(x+22, 188, AREA_LABELS[aid], 28, 'heading')
        text(x+710, 188, aid, 22, 'muted', 'end')
        text(x+22, 218, area['name'], 23, 'muted')
        paragraph(x+22, 250, area['definition'], 688, 22, 26)
        end_link(x, 152, 732, 128, area['name'])
    pieces.append('</g>')
    pieces.append('<path d="M422 280 V302 H1178 V280" class="structure"/>')
    arrow('M800 302 V338', 800, 338)

    pieces.append('<g id="layer-tracks">')
    rect(40, 344, 1520, 650, '#ffffff', '#d8e1eb')
    text(64, 385, 'T1~T6 전문 트랙', 28, 'heading')
    text(1540, 385, '두 기반 위에서 서로 연결되는 여섯 전문 분야', 24, 'muted', 'end')
    for i, aid in enumerate(a for a in AREA_LABELS if a.startswith('T')):
        x, y, area = 64+(i % 2)*748, 414+(i // 2)*186, areas[aid]
        pieces.append(f'<g id="field-{aid.lower()}">')
        link('../tracks/' + {'T1': 'data-knowledge.md', 'T2': 'models-training.md', 'T3': 'systems-inference.md', 'T4': 'applications-agents.md', 'T5': 'evaluation-trust.md', 'T6': 'product-transformation.md'}[aid])
        rect(x, y, 724, 166, '#edf2f8')
        text(x+22, y+36, AREA_LABELS[aid], 28, 'heading')
        text(x+702, y+36, aid, 22, 'muted', 'end')
        text(x+22, y+68, area['name'], 23, 'muted')
        paragraph(x+22, y+108, area['definition'], 680, 24)
        end_link(x, y, 724, 166, area['name'])
        pieces.append('</g>')
    pieces.append('</g>')
    arrow('M800 994 V1036', 800, 1036)

    pieces.append('<g id="layer-quality">')
    rect(56, 1042, 1488, 142, '#f8f7f2')
    text(78, 1080, 'Q1~Q6 공통 품질 요건', 28, 'heading')
    text(1522, 1080, '각 트랙의 구현과 운영에 결합', 24, 'muted', 'end')
    labels = ['평가와 신뢰성', '보안과 신원', '관측과 운영', '데이터 거버넌스', '경제성', '사람과 AI의 운영']
    for i, requirement in enumerate(data['requirement']):
        x, y = 78+(i % 3)*492, 1123+(i // 3)*36
        link('../quality/requirements.md#requirement-'+requirement['id'].lower())
        text(x, y, requirement['id']+' '+labels[i], 24)
        end_link(x-4, y-26, 476, 34, requirement['name'])
    pieces.append('</g>')
    arrow('M800 1184 V1210 H422 V1240', 422, 1240)
    arrow('M800 1210 H1178 V1240', 1178, 1240)
    pieces.append('<g id="layer-application-axes">')
    for x, title, rows in [
        (56, '도메인: 적용하는 업무와 산업', ['Enterprise / Software / Healthcare / Science / Robotics', '도메인별 추가 기반과 제약조건']),
        (812, '모달리티: 데이터의 유형과 표현', ['Language / Vision / Video / Audio', 'Multimodal / Graph / Spatial']),
    ]:
        link('../domains/README.md' if x == 56 else '../modalities/README.md')
        rect(x, 1246, 732, 122, '#f5f7f8')
        text(x+22, 1282, title, 26, 'heading')
        for i, value in enumerate(rows):
            text(x+22, 1318+i*28, value, 22)
        end_link(x, 1246, 732, 122, title)
    pieces.append('</g>')
    pieces.append('</svg>')
    return '\n'.join(pieces)+'\n'
