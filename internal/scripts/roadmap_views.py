"""Overview blocks and their scope descriptions, derived from canonical areas."""
from dataclasses import dataclass
from html import escape
from hashlib import sha256
from math import ceil
import unicodedata

from model import indexed, material_depth


def technology_anchor(tid):
    return tid.replace('.', '-').lower()


def overview_asset_path(data):
    """Change the image reference whenever the actual diagram content changes."""
    digest = sha256(overview_svg(data).encode('utf-8')).hexdigest()[:12]
    return f'docs/assets/learning-roadmap-{digest}.svg'


# Foundation display labels supplement the canonical English area names.
# Track names always use Area.name without a translated display label.
# Overview blocks describe scope; they never select technology prerequisites.
FOUNDATION_LABELS = {
    'F1': 'AI와 계산의 기반',
    'F2': '소프트웨어 엔지니어링',
}


FOUNDATION_PAGES = {'F0': 'F0-ai-problem-solving.md', 'F1': 'F1-ai-computational.md',
                    'F2': 'F2-software-engineering.md'}
LEGACY_QUALITY_PAGES = {
    'Q1': 'quality/Q1-evaluation-reliability.md', 'Q2': 'quality/Q2-security-identity.md',
    'Q3': 'quality/Q3-observability-operations.md', 'Q4': 'quality/Q4-data-governance.md',
    'Q5': 'quality/Q5-ai-economics.md', 'Q6': 'quality/Q6-human-ai-operations.md',
}
TRACK_DOCUMENTS = {
    'T1': 'tracks/T1-data-knowledge.md',
    'T2': 'tracks/T2-models-training.md',
    'T3': 'tracks/T3-systems-inference.md',
    'T4': 'tracks/T4-applications-agents.md',
    'T5': 'tracks/T5-evaluation-trust.md',
    'T6': 'tracks/T6-product-transformation.md',
}
LEGACY_Q_SECTION = 'q-공통-엔지니어링-요건'
REQUIREMENT_ROUTES = {
    'Q1': ('T5', 'quality-assurance'), 'Q2': ('T5', 'engineering-q2'),
    'Q3': ('T3', 'engineering-q3'), 'Q4': ('T1', 'engineering-q4'),
    'Q5': ('T3', 'engineering-q5'), 'Q6': ('T4', 'engineering-q6'),
}
ASSESSMENT_LABELS = {
    'Q1': '품질과 회귀 검사', 'Q2': '보안과 권한', 'Q3': '관측과 복구',
    'Q4': '데이터의 출처와 관리', 'Q5': '비용과 자원', 'Q6': '사람의 승인과 책임',
}


def area_document(aid):
    return 'foundations/' + FOUNDATION_PAGES[aid] if aid in FOUNDATION_PAGES else TRACK_DOCUMENTS[aid]


def requirement_document(qid):
    aid, anchor = REQUIREMENT_ROUTES[qid]
    return area_document(aid), anchor


FACET_PAGES = {
    'dom.software': 'domains/software-engineering.md',
    'dom.enterprise': 'domains/enterprise-ai.md',
    'dom.healthcare': 'domains/healthcare.md',
    'dom.science': 'domains/scientific-research.md',
    'dom.robotics': 'domains/robotics.md',
    'dom.education': 'domains/education.md',
    'dom.finance': 'domains/finance.md',
    'dom.legal': 'domains/legal.md',
    'dom.manufacturing': 'domains/manufacturing.md',
    'dom.other': 'domains/other-industries.md',
    'mod.language': 'modalities/language.md', 'mod.vision': 'modalities/vision.md',
    'mod.video': 'modalities/video.md', 'mod.audio': 'modalities/audio.md',
    'mod.multimodal': 'modalities/multimodal.md', 'mod.graph': 'modalities/graph.md',
    'mod.spatial': 'modalities/spatial.md',
}
FACET_SCOPES = {
    'dom.software': 'AI를 활용한 소프트웨어 개발과 Coding Agent',
    'dom.enterprise': '기업의 AI 도입과 업무 및 조직 전환',
    'dom.healthcare': '의료 적용의 임상 맥락과 제약조건',
    'dom.science': '과학 연구에서의 AI 활용',
    'dom.robotics': '물리 시스템의 동역학과 제어',
    'dom.education': '교육과 학습 지원에서의 AI 활용',
    'dom.finance': '금융 업무에서의 AI 활용',
    'dom.legal': '법률 업무에서의 AI 활용',
    'dom.manufacturing': '제조 현장에서의 AI 활용',
    'dom.other': '그 밖의 산업별 AI 적용',
    'mod.language': '텍스트와 언어의 표현 및 처리',
    'mod.vision': '이미지의 표현과 인식, 생성',
    'mod.video': '영상의 시간적 변화와 생성',
    'mod.audio': '음성과 오디오의 표현 및 처리',
    'mod.multimodal': '여러 데이터 유형의 결합과 정렬',
    'mod.graph': '개체와 관계, 그래프 기반 지식 표현',
    'mod.spatial': '공간과 물리 환경, 관측과 행동',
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
        canvas.parts.append('<title>' + escape(aid + ' ' + areas[aid]['name']) + '</title>')
        canvas.rect(x, y, width, height, fill, 'none')
        canvas.lines(x + 22, y + 47, aid + ' ' + areas[aid]['name'], width - 44, 23, 29, weight=600)
        canvas.lines(x + 22, y + height - 45, examples[aid], width - 44, 20, 26, color='#52616d')
        canvas.parts.append('</a>')
    canvas.text(48, 784, '기술 구조의 요약이며 전체 연결을 열거한 것은 아니다. T5의 평가와 품질보증은 각 트랙의 프로젝트 검증에 연결된다.',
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


@dataclass
class FacetMaterials:
    technologies: list
    prerequisites: list
    units: list
    courses: list
    originals: dict

    @property
    def label(self):
        labels = []
        if self.units:
            labels.append('설명과 실습')
        if self.courses or self.originals:
            labels.append('원문 자료')
        if labels:
            return ', '.join(labels)
        if self.technologies or self.prerequisites:
            return '기술 개요만 제공'
        return '학습 자료 미제공'


def facet_materials(data, facet):
    field = 'domain_ids' if facet['kind'] == 'domain' else 'modality_ids'
    technologies = [t for t in data['technology'] if facet['id'] in t[field]]
    prerequisites = facet['prerequisite_technology_ids']
    ids = {t['id'] for t in technologies}.union(prerequisites)
    units = [u for u in data['content_unit'] if ids.intersection(u['technology_ids'])]
    courses = [c for c in data['course'] if facet['id'] in c[field] and c['latest_reviewed_offering_id']]
    evidence, sources = indexed(data, 'evidence'), indexed(data, 'source')
    originals = {}
    # Pick one inspected teaching source per technology, within its reviewed offering.
    for row in data['coverage']:
        tid = row['technology_id']
        if tid not in ids or row['verification_status'] != 'evidence_supported' or row['temporal_status'] != 'published':
            continue
        for eid in row['evidence_ids']:
            ev = evidence[eid]
            if (ev['kind'] not in {'assignment', 'project', 'reading', 'lecture', 'syllabus'}
                    or ev['status'] != 'verified' or row['offering_id'] not in ev['offering_ids']
                    or sources[ev['source_id']]['status'] != 'retrieved'):
                continue
            level = material_depth(ev, row['depth'])
            if tid not in originals or level > originals[tid][0]:
                originals[tid] = (level, row, ev)
    return FacetMaterials(technologies, prerequisites, units, courses, originals)


def roadmap_readme(data, table):
    """A compact atlas entrance; lesson content belongs to field pages."""
    areas = indexed(data, 'area')
    text = '# AI Education Roadmap\n\n'
    text += 'AI의 기초부터 모델과 시스템 개발, 실제 업무 적용까지 필요한 기술을 한눈에 보고 공부할 수 있는 로드맵입니다.\n\n'
    text += '<a id="learning-materials"></a>\n\n<a id="pathways"></a>\n\n'
    text += '- [역할별 과정](docs/pathways/README.md): 여러 트랙을 조합한 학습 흐름과 프로젝트\n'
    text += '- [주제별 설명과 실습](docs/topics/README.md): 개념과 예제, 실습과 확인 기준\n'
    text += '- [기술별 참고](docs/topics/TECHNOLOGY_CATALOG.md): 기술의 정의와 분류, 구현 선수지식과 참고 강의\n\n'
    text += '<a id="fields"></a>\n\n## 전체 지도\n\n'
    asset_path = overview_asset_path(data)
    text += f'![AI 교육의 전체 구조: 두 기반, 여섯 전문 분야와 두 적용 축]({asset_path})\n\n'
    text += '<a id="connections"></a>\n\n## 트랙 사이의 연결\n\n'
    text += '![전문 트랙 사이의 자료와 기능 전달](docs/assets/track-connections.svg)\n\n'
    text += '화살표는 자료와 기능이 전달되는 방향입니다. 수강 순서나 필수 선수관계를 뜻하지 않습니다. 모델 API와 검색 자료를 쓰는 앱은 사전훈련 구현 없이도 만들 수 있습니다.\n\n'
    text += '<a id="parts"></a>\n\n## 분야별 학습\n\n'
    text += '<a id="foundations"></a>\n\n### F 공통 역량과 기반\n\n'
    text += 'F0는 전반에 쓰이는 공통 역량이며, F1과 F2는 동등한 두 기반입니다.\n\n'
    text += '- [F0 AI 문제 해결과 판단](docs/foundations/F0-ai-problem-solving.md): 문제 정의, 근거 확인과 결과 검증\n'
    text += '- [F1 AI와 계산의 기반](docs/foundations/F1-ai-computational.md): 수학과 통계, 알고리즘과 모델 원리\n'
    text += '- [F2 소프트웨어 엔지니어링](docs/foundations/F2-software-engineering.md): 설계와 명세, AI 도구를 활용한 개발과 검증\n\n'
    text += '<a id="tracks"></a>\n\n### T 전문 트랙\n\n'
    entries = [
        ('T1', '데이터 준비, 저장과 검색'),
        ('T2', '모델 구조, 사전훈련과 미세조정'),
        ('T3', '훈련 시스템, 추론 서빙과 성능 최적화'),
        ('T4', '모델 API, RAG, 도구와 에이전트'),
        ('T5', '평가 설계, 테스트와 품질보증, 안전성과 보안 검증'),
        ('T6', '사용자 문제, 제품 개발과 업무 전환'),
    ]
    for aid, scope in entries:
        text += f'- [{aid} {areas[aid]["name"]}](docs/{TRACK_DOCUMENTS[aid]}): {scope}\n'
    for kind, folder, title, description in [
        ('domain', 'domains', '도메인', 'AI를 적용하는 업무와 산업, 연구 환경입니다.'),
        ('modality', 'modalities', '모달리티', 'AI가 다루는 데이터의 유형과 표현 방식입니다.'),
    ]:
        text += f'\n<a id="{folder}"></a>\n\n### {title}\n\n{description}\n\n'
        for facet in [f for f in data['facet'] if f['kind'] == kind]:
            fid = facet['id']
            scope = FACET_SCOPES[fid]
            scope += f' ({facet_materials(data, facet).label})'
            text += f'- [{facet["name"]}](docs/{FACET_PAGES[fid]}): {scope}\n'
    return text.rstrip() + '\n'


def overview_svg(data):
    import unicodedata
    areas = indexed(data, 'area')
    pieces = [
        '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1600" height="1188" viewBox="0 0 1600 1188" role="img" aria-labelledby="title desc">',
        '<title id="title">AI Education Roadmap: 전체 구조</title>',
        '<desc id="desc">F1과 F2의 동등한 기반, T1부터 T6까지 나란한 여섯 전문 트랙, 도메인과 모달리티의 두 독립 적용 축을 순서대로 배치한다. T5는 평가와 품질보증을 다룬다. 트랙 블록은 분야의 범위를 설명하며 세부 기술의 선수관계나 트랙 간 수강 순서를 표시하지 않는다.</desc>',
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
    text(1544, 50, '기반 → 전문 트랙 → 도메인과 모달리티', 24, 'muted', 'end')
    link('../foundations/' + FOUNDATION_PAGES['F0'])
    rect(56, 76, 1488, 56, '#edf3f5')
    text(78, 112, 'F0 공통 역량', 24, 'heading')
    text(300, 112, 'AI 이해 / 문제 정의 / 협업 / 검증과 판단 / 시스템 사고 / 책임', 24)
    end_link(56, 76, 1488, 56, areas['F0']['name'])

    pieces.append('<g id="layer-foundations">')
    for x, aid in [(56, 'F1'), (812, 'F2')]:
        area = areas[aid]
        link('../foundations/' + FOUNDATION_PAGES[aid])
        rect(x, 152, 732, 128)
        text(x+22, 188, FOUNDATION_LABELS[aid], 28, 'heading')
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
    for i, aid in enumerate(a['id'] for a in data['area'] if a['kind'] == 'track'):
        x, y, area = 64+(i % 2)*748, 414+(i // 2)*186, areas[aid]
        pieces.append(f'<g id="field-{aid.lower()}">')
        link('../' + TRACK_DOCUMENTS[aid])
        rect(x, y, 724, 166, '#edf2f8')
        text(x+22, y+42, aid + ' ' + area['name'], 28, 'heading')
        paragraph(x+22, y+88, area['definition'], 680, 24)
        if aid == 'T5':
            text(x+22, y+148, '평가 설계 / 테스트와 회귀 검증 / 품질보증', 19, 'muted')
        end_link(x, y, 724, 166, aid + ' ' + area['name'])
        pieces.append('</g>')
    pieces.append('</g>')
    arrow('M800 994 V1010 H422 V1036', 422, 1036)
    arrow('M800 1010 H1178 V1036', 1178, 1036)
    pieces.append('<g id="layer-application-axes">')
    for x, title, rows in [
        (56, '도메인: 적용하는 업무와 산업', ['Enterprise / Software / Healthcare / Science / Robotics', '도메인별 추가 기반과 제약조건']),
        (812, '모달리티: 데이터의 유형과 표현', ['Language / Vision / Video / Audio', 'Multimodal / Graph / Spatial']),
    ]:
        link('../../README.md#domains' if x == 56 else '../../README.md#modalities')
        rect(x, 1042, 732, 122, '#f5f7f8')
        text(x+22, 1078, title, 26, 'heading')
        for i, value in enumerate(rows):
            text(x+22, 1114+i*28, value, 22)
        end_link(x, 1042, 732, 122, title)
    pieces.append('</g>')
    pieces.append('</svg>')
    return '\n'.join(pieces)+'\n'
