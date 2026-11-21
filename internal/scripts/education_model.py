"""Validate instructional alignment without deriving attainment from course coverage."""
from collections import defaultdict
from datetime import date


def validate_education(data, by_kind):
    errors = []

    def ref(value, kind, owner):
        if value not in by_kind[kind]:
            errors.append(f'{owner}: missing {kind} reference {value}')
        elif kind == 'learner_profile' and by_kind[kind][value]['status'] == 'deprecated':
            errors.append(f'{owner}: retired learner profile is outside the current scope: {value}')

    def check_list(row, field, kind):
        for value in row[field]:
            ref(value, kind, row['id'])

    competencies = set(by_kind['competency']) | set(by_kind['universal_competency'])
    if set(by_kind['proficiency_level']) != {f'P{i}' for i in range(1, 6)}:
        errors.append('Learner proficiency must retain the separate P1-P5 set')
    universal_areas = {a['id'] for a in data['area'] if a['kind'] == 'universal_foundation'}
    if universal_areas != {'F0'}:
        errors.append('Universal foundation must be F0, separate from F1/F2')
    for row in data['universal_competency']:
        ref(row['area_id'], 'area', row['id'])
        area = by_kind['area'].get(row['area_id'])
        if area and area['parent_id'] != 'F0':
            errors.append(f"{row['id']}: universal competency must belong to F0")
        check_list(row, 'technical_competency_ids', 'competency')
        check_list(row, 'requirement_ids', 'requirement')
    for row in data['learner_profile']:
        check_list(row, 'example_proficiency_ids', 'proficiency_level')
        check_list(row, 'area_ids', 'area')
    for row in data['instructional_method']:
        check_list(row, 'reference_ids', 'education_reference')
    for row in data['education_reference']:
        for connection in row.get('design_connections', []):
            for aid in connection['area_ids']:
                ref(aid, 'area', row['id'])
    step_orders, topic_ids = defaultdict(list), set()
    for step in data.get('study_step', []):
        ref(step['area_id'], 'area', step['id'])
        area = by_kind['area'].get(step['area_id'])
        if area and area['kind'] not in {'foundation', 'track'}:
            errors.append(f"{step['id']}: study steps belong to a foundation or track")
        step_orders[step['area_id']].append(step['order'])
        check_list(step, 'content_unit_ids', 'content_unit')
        for topic in step['topics']:
            owner = topic['id']
            if owner in topic_ids:
                errors.append(f'{owner}: duplicate study topic ID')
            topic_ids.add(owner)
            check_list(topic, 'technology_ids', 'technology')
            if not any(by_kind['technology'].get(tid, {}).get('area_id', '').split('.')[0] == step['area_id']
                       for tid in topic['technology_ids']):
                errors.append(f'{owner}: study topic needs a technology owned by its field')
            for source in topic['source_refs']:
                ref(source['offering_id'], 'offering', owner)
                ref(source['evidence_id'], 'evidence', owner)
                evidence = by_kind['evidence'].get(source['evidence_id'])
                offering = by_kind['offering'].get(source['offering_id'])
                if evidence and (evidence['status'] != 'verified' or source['offering_id'] not in evidence['offering_ids']):
                    errors.append(f'{owner}: syllabus reference must match verified evidence and offering')
                if evidence and evidence['kind'] not in {'syllabus', 'lecture', 'assignment', 'project'}:
                    errors.append(f'{owner}: course identity or reading lists alone cannot supply study topic details')
                if offering and offering['materials_status'] != 'reviewed':
                    errors.append(f'{owner}: study topics cannot copy an unreviewed offering')
                scheduled_for = source['scheduled_for']
                if (scheduled_for and date.fromisoformat(scheduled_for) > date.fromisoformat(data['metadata']['as_of'])
                        and source['availability'] != 'scheduled'):
                    errors.append(f'{owner}: future syllabus topic must remain scheduled')
    for aid, orders in step_orders.items():
        if sorted(orders) != list(range(1, len(orders) + 1)):
            errors.append(f'{aid}: study step order must be unique and contiguous')
    for unit in data.get('content_unit', []):
        ref(unit['primary_area_id'], 'area', unit['id'])
        check_list(unit, 'technology_ids', 'technology')
        check_list(unit, 'prerequisite_technology_ids', 'technology')
        area = by_kind['area'].get(unit['primary_area_id'])
        if area and area['kind'] != 'subarea':
            errors.append(f"{unit['id']}: content placement needs a specific subarea")
        own_areas = {by_kind['technology'][tid]['area_id'] for tid in unit['technology_ids']
                     if tid in by_kind['technology']}
        if unit['primary_area_id'] not in own_areas:
            errors.append(f"{unit['id']}: primary content area must match at least one target technology")
        for field in ['coverage_ids', 'pending_coverage_ids']:
            for cid in unit[field]:
                ref(cid, 'coverage', unit['id'])
                coverage = by_kind['coverage'].get(cid)
                if not coverage:
                    continue
                if coverage['technology_id'] not in unit['technology_ids']:
                    errors.append(f"{unit['id']}: content coverage is outside its target technologies")
                supported = (coverage['verification_status'] == 'evidence_supported'
                             and coverage['temporal_status'] == 'published')
                if field == 'coverage_ids' and not supported:
                    errors.append(f"{unit['id']}: planned or unconfirmed coverage cannot become confirmed content material")
                if field == 'pending_coverage_ids' and supported:
                    errors.append(f"{unit['id']}: confirmed content material must not be relabeled pending")
        if set(unit['coverage_ids']) & set(unit['pending_coverage_ids']):
            errors.append(f"{unit['id']}: confirmed and pending content materials overlap")
        for placement in unit['placements']:
            ref(placement['pathway_id'], 'pathway', unit['id'])
            pathway = by_kind['pathway'].get(placement['pathway_id'])
            for mid in placement['module_ids']:
                ref(mid, 'module', unit['id'])
                if pathway and mid not in pathway['module_ids']:
                    errors.append(f"{unit['id']}: content module is outside the selected pathway")
        if unit['development_level'] == 'worked_example_draft' and not unit['worked_example']:
            errors.append(f"{unit['id']}: worked example draft needs a disclosed synthetic example")
    for pathway in data['pathway']:
        outline = pathway.get('curriculum_outline')
        if not outline:
            continue
        for field, kind in [('learner_profile_ids', 'learner_profile'),
                            ('foundation_area_ids', 'area'), ('primary_track_ids', 'area'),
                            ('connected_area_ids', 'area'), ('target_proficiency_ids', 'proficiency_level'),
                            ('universal_competency_ids', 'universal_competency')]:
            for value in outline[field]:
                ref(value, kind, pathway['id'])
        for aid in outline['primary_track_ids']:
            if aid in by_kind['area'] and by_kind['area'][aid]['kind'] != 'track':
                errors.append(f"{pathway['id']}: primary curriculum areas must be tracks")
        if outline['detail_status'] == 'module_guide_available' and not pathway['module_ids']:
            errors.append(f"{pathway['id']}: module guide availability needs concrete modules")
        if outline['detail_status'] != 'outline_only' or pathway.get('completion_by_level'):
            levels = [task['proficiency_id'] for task in pathway.get('completion_by_level', [])]
            if sorted(levels) != sorted(outline['target_proficiency_ids']):
                errors.append(f"{pathway['id']}: completion criteria must cover each target level once")

    designs = {}
    for module in data['module']:
        design = module.get('education_design')
        if not design:
            continue
        owner = module['id']
        designs[owner] = design
        for field, kind in [('target_learner_profile_ids', 'learner_profile'),
                            ('underlying_technology_ids', 'technology'),
                            ('reference_ids', 'education_reference'),
                            ('instructional_method_ids', 'instructional_method'),
                            ('recommended_next_area_ids', 'area'),
                            ('recommended_next_module_ids', 'module')]:
            for value in design[field]:
                ref(value, kind, owner)
        targets = {(t['competency_id'], t['proficiency_id']) for t in design['learner_targets']}
        for cid, pid in targets:
            if cid not in competencies:
                errors.append(f'{owner}: unknown learner target competency {cid}')
            ref(pid, 'proficiency_level', owner)
        local = {}
        for name in ['objectives', 'activities', 'assessments', 'rubric', 'lesson_variants']:
            rows = design[name]
            local[name] = {r['id']: r for r in rows}
            if len(local[name]) != len(rows):
                errors.append(f'{owner}: duplicate instructional {name} ID')
        used_activities, used_assessments, used_competencies = set(), set(), set()
        for objective in design['objectives']:
            for cid in objective['competency_ids']:
                if (cid, objective['proficiency_id']) not in targets:
                    errors.append(f'{owner}: objective is outside learner targets')
                used_competencies.add(cid)
            for aid in objective['activity_ids']:
                if aid not in local['activities']:
                    errors.append(f'{owner}: objective needs an existing activity')
                used_activities.add(aid)
            for aid in objective['assessment_ids']:
                if aid not in local['assessments']:
                    errors.append(f'{owner}: objective needs an existing assessment')
                used_assessments.add(aid)
        if used_competencies != {cid for cid, pid in targets}:
            errors.append(f'{owner}: each learner target needs an objective')
        if used_activities != set(local['activities']) or used_assessments != set(local['assessments']):
            errors.append(f'{owner}: instructional activities and assessments need objective alignment')
        rubric_competencies = set()
        for rubric in design['rubric']:
            for cid in rubric['competency_ids']:
                if cid not in {cid for cid, pid in targets}:
                    errors.append(f'{owner}: rubric is outside learner targets')
                rubric_competencies.add(cid)
        if rubric_competencies != used_competencies:
            errors.append(f'{owner}: each objective competency needs behavioral rubric criteria')
        for objective in design['objectives']:
            for aid in objective['assessment_ids']:
                assessment = local['assessments'].get(aid)
                if assessment:
                    assessed = {cid for rid in assessment['rubric_ids']
                                if rid in local['rubric'] for cid in local['rubric'][rid]['competency_ids']}
                    if not set(objective['competency_ids']).issubset(assessed):
                        errors.append(f'{owner}: assessment rubric does not cover its objective')
        for activity in design['activities']:
            for mid in activity['method_ids']:
                ref(mid, 'instructional_method', owner)
                if mid not in design['instructional_method_ids']:
                    errors.append(f'{owner}: activity method is outside the module selection')
        for assessment in design['assessments']:
            if any(rid not in local['rubric'] for rid in assessment['rubric_ids']):
                errors.append(f'{owner}: assessment refers to unknown rubric criteria')
        if not {'diagnostic', 'formative', 'performance', 'independent', 'retention_transfer'}.issubset(
                {a['kind'] for a in design['assessments']}):
            errors.append(f'{owner}: representative module needs diagnosis through transfer assessment')
        cases = {}
        for lesson in design['lesson_variants']:
            ref(lesson['learner_profile_id'], 'learner_profile', owner)
            if lesson['learner_profile_id'] not in design['target_learner_profile_ids']:
                errors.append(f'{owner}: lesson profile is outside module audience')
            if sum(step['minutes'] for step in lesson['steps']) != lesson['planned_minutes']:
                errors.append(f'{owner}: planned lesson minutes do not match its steps')
            for step in lesson['steps']:
                if step['activity_id'] not in local['activities']:
                    errors.append(f'{owner}: lesson step needs an existing activity')
            identifiers = [lesson[key]['id'] for key in ['practice_case', 'independent_case', 'transfer_case']]
            if len(set(identifiers)) != 3:
                errors.append(f'{owner}: independent and transfer cases must differ from practice')
            for key in ['practice_case', 'independent_case', 'transfer_case']:
                case = lesson[key]
                if case['id'] in cases and cases[case['id']] != case:
                    errors.append(f'{owner}: reused case ID has inconsistent source cards')
                cases[case['id']] = case
        if {k['case_id'] for k in design['instructor_answer_keys']} != set(cases):
            errors.append(f'{owner}: instructor keys must match all lesson cases')
        applications = [q['requirement_id'] for q in design['q_applications']]
        if len(applications) != 6 or set(applications) != set(by_kind['requirement']):
            errors.append(f'{owner}: contextual Q1-Q6 responsibilities are required')

    for result in data['learner_evidence']:
        owner = result['id']
        ref(result['module_id'], 'module', owner)
        ref(result['proficiency_id'], 'proficiency_level', owner)
        design = designs.get(result['module_id'])
        if not design:
            errors.append(f'{owner}: learner evidence requires an instructional module')
            continue
        targets = {(t['competency_id'], t['proficiency_id']) for t in design['learner_targets']}
        if (result['competency_id'], result['proficiency_id']) not in targets:
            errors.append(f'{owner}: evidence cannot infer a proficiency outside the assessed target')
        assessments = {a['id']: a for a in design['assessments']}
        assessment = assessments.get(result['assessment_id'])
        lessons = {l['id'] for l in design['lesson_variants']}
        if result['lesson_variant_id'] not in lessons or not assessment:
            errors.append(f'{owner}: evidence needs an existing lesson and assessment')
            continue
        if assessment['ai_policy'] == 'none' and result['ai_use']['mode'] == 'live_tool':
            errors.append(f'{owner}: AI use conflicts with the assessment policy')
        hashes = {a['sha256'] for a in result['artifacts']}
        rubric = {r['id']: r for r in design['rubric']}
        scores = {r['rubric_id']: r for r in result['rubric_scores']}
        needed = {rid for rid in assessment['rubric_ids'] if rid in rubric
                  and result['competency_id'] in rubric[rid]['competency_ids']}
        if len(scores) != len(result['rubric_scores']) or any(rid not in assessment['rubric_ids'] for rid in scores):
            errors.append(f'{owner}: invalid or duplicate rubric scores')
        if not needed or not needed.issubset(scores):
            errors.append(f'{owner}: competency evidence needs its own rubric observations')
        for score in result['rubric_scores']:
            if not set(score['artifact_sha256s']).issubset(hashes):
                errors.append(f'{owner}: rubric observation needs a supplied artifact hash')
        if result['decision'] == 'demonstrated':
            if assessment['kind'] not in {'independent', 'retention_transfer'}:
                errors.append(f'{owner}: assisted classwork cannot certify independent attainment')
            if (result['ai_use']['substantive_help'] or not result['ai_use']['independent_explanation']
                    or any(scores[rid]['score'] < 2 for rid in needed if rid in scores)):
                errors.append(f'{owner}: demonstrated attainment needs independent explanation and passing observations')
    return errors
