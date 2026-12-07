#!/usr/bin/env python3
"""Bridge AI Milestone 3 evaluation, written in Python (standard library only).

The website's real algorithms are implemented in engine.js. This Python script
calls them through the minimal bridge_adapter.js using Node, then computes
ALL metrics and saves the CSV, JSON, and text evaluation evidence in Python.

From the repository root: python evaluation/evaluate.py
"""
from __future__ import annotations
import csv
import json
import math
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FIXTURES = ROOT / 'fixtures.json'

def percent(v: float) -> str:
    return f'{100*v:.1f}%'

def metric_counts(tp: int, fp: int, fn: int) -> dict:
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = (2 * precision * recall / (precision + recall)
          if precision + recall else 0.0)
    return {'tp': tp, 'fp': fp, 'fn': fn, 'precision': precision,
            'recall': recall, 'f1': f1}

def evaluate_skills(cases: list, predictions: dict, method: str) -> dict:
    tp = fp = fn = exact = 0
    examples = []
    for c in cases:
        gold, got = set(c['expected']), set(predictions[c['id']][method])
        tp += len(gold & got)
        fp += len(got - gold)
        fn += len(gold - got)
        correct = gold == got
        exact += correct
        examples.append({**c, 'predicted': predictions[c['id']][method],
                         'correct': correct})
    return {'count': len(cases), 'exact': exact,
            'exactAccuracy': exact/len(cases),
            **metric_counts(tp,fp,fn), 'examples': examples}

def evaluate_questions(cases: list, predictions: dict, method: str) -> dict:
    correct = in_correct = out_rejected = in_scope = out_scope = 0
    examples=[]
    for c in cases:
        got = predictions[c['id']][method]
        ok = got == c['expected']
        correct += ok
        if c['expected'] is None:
            out_scope += 1
            out_rejected += got is None
        else:
            in_scope += 1
            in_correct += ok
        examples.append({**c,'predicted':got,'correct':bool(ok)})
    return {'count':len(cases),'correct':correct,'accuracy':correct/len(cases),
            'inScope':in_scope,'inCorrect':in_correct,
            'inScopeAccuracy':in_correct/in_scope,
            'outScope':out_scope,'outRejected':out_rejected,
            'outScopeRejection':out_rejected/out_scope,'examples':examples}

def write_csv(path: Path, headers: list, rows: list):
    with path.open('w', encoding='utf-8',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)

def main() -> None:
    with FIXTURES.open(encoding='utf-8') as f:
        cases=json.load(f)
    assert (len(cases['extraction_cases']), len(cases['question_cases']),
            len(cases['roadmap_cases'])) == (30, 26, 10)
    try:
        run=subprocess.run(['node', str(ROOT / 'bridge_adapter.js')],
            input=json.dumps(cases),text=True,capture_output=True,check=True)
    except FileNotFoundError as e:
        raise SystemExit('Node.js is required to run the real Bridge AI engine.') from e
    except subprocess.CalledProcessError as e:
        raise SystemExit('The real JavaScript engine failed: '+e.stderr) from e
    actual=json.loads(run.stdout)
    skills={x['id']:x for x in actual['skill']}
    questions={x['id']:x for x in actual['questions']}
    e_base=evaluate_skills(cases['extraction_cases'],skills,'baseline')
    e_ai=evaluate_skills(cases['extraction_cases'],skills,'ai')
    q_base=evaluate_questions(cases['question_cases'],questions,'baseline')
    q_ai=evaluate_questions(cases['question_cases'],questions,'ai')
    roadmap_cases=[]
    for x in actual['roadmaps']:
        roadmap_cases.append({**x, 'savedHours':x['baselineHours']-x['aiHours']})
    n=len(roadmap_cases)
    roadmaps={'count':n,
        'baselineMeanHours':sum(x['baselineHours'] for x in roadmap_cases)/n,
        'aiMeanHours':sum(x['aiHours'] for x in roadmap_cases)/n,
        'meanSavedHours':sum(x['savedHours'] for x in roadmap_cases)/n,
        'improved':sum(x['savedHours']>0 for x in roadmap_cases),
        'tied':sum(x['savedHours']==0 for x in roadmap_cases),
        'worse':sum(x['savedHours']<0 for x in roadmap_cases),
        'examples':roadmap_cases}
    results={'runDate':str(date.today()),'evaluationLanguage':'Python',
        'modelRuntime':'JavaScript (Node '+actual['nodeVersion']+')',
        'assumptions':'Synthetic, team-authored labels, 25 skills, 9 curated help topics, assumed learning hours; no human study.',
        'skillExtraction':{'baseline':e_base,'bridgeAI':e_ai},
        'knowledgeRetrieval':{'baseline':q_base,'bridgeAI':q_ai},
        'learningRoadmap':roadmaps}
    (ROOT/'results.json').write_text(json.dumps(results,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    rows=[]
    for x in e_ai['examples']:
        rows.append(['skill',x['id'],x['text'],';'.join(x['expected']),';'.join(x['predicted']),x['correct']])
    for x in q_ai['examples']:
        rows.append(['knowledge',x['id'],x['question'],x['expected'] or 'REJECT',x['predicted'] or 'REJECT',x['correct']])
    write_csv(ROOT/'case_results.csv', ['type','id','input','expected','predicted','correct'],rows)
    write_csv(ROOT/'roadmap_results.csv',
        ['scenario','role','owned_skills','missing_skills','baseline_hours','a_star_hours',
         'saved_hours','baseline_steps','a_star_steps'],
        [[x['label'],x['role'],';'.join(x['owned']),';'.join(x['missing']),
          x['baselineHours'],x['aiHours'],x['savedHours'],';'.join(x['baselineSteps']),
          ';'.join(x['aiSteps'])] for x in roadmap_cases])
    summary=f"""BRIDGE AI: MILESTONE 3 PYTHON EVALUATION
Run: {results['runDate']} | Python {sys.version.split()[0]} | Node {actual['nodeVersion']}

SKILL EXTRACTION ({e_ai['count']} synthetic examples)
Basic exact-label baseline: F1={percent(e_base['f1'])}, exact={e_base['exact']}/{e_base['count']}
Bridge AI matcher: Precision={percent(e_ai['precision'])}, Recall={percent(e_ai['recall'])}, F1={percent(e_ai['f1'])}, exact={e_ai['exact']}/{e_ai['count']}
TP={e_ai['tp']} FP={e_ai['fp']} FN={e_ai['fn']}

STUDENT QUESTION RETRIEVAL ({q_ai['count']} synthetic questions)
Baseline keyword count: {q_base['correct']}/{q_base['count']} correct; in scope {q_base['inCorrect']}/{q_base['inScope']}; out-of-scope rejected {q_base['outRejected']}/{q_base['outScope']}
Bridge AI TF-IDF: {q_ai['correct']}/{q_ai['count']} correct; in scope {q_ai['inCorrect']}/{q_ai['inScope']}; out-of-scope rejected {q_ai['outRejected']}/{q_ai['outScope']}

A* ROADMAP ({roadmaps['count']} role/profile scenarios)
Alphabetical baseline mean: {roadmaps['baselineMeanHours']:.1f} illustrative hours
A* mean: {roadmaps['aiMeanHours']:.1f} illustrative hours
Mean difference: {roadmaps['meanSavedHours']:.1f} illustrative hours
Better: {roadmaps['improved']}; tied: {roadmaps['tied']}; worse: {roadmaps['worse']}

Limitations: synthetic hand-labeled inputs and assumed hours. No user-testing or employment outcomes.
"""
    (ROOT/'results_summary.txt').write_text(summary,encoding='utf-8')
    print(summary)
    # Guard against inadvertent mismatch with the Milestone 3 report.
    assert math.isclose(e_ai['f1'],0.93525179856,abs_tol=0.00015), 'Skill metric changed; update report!'
    assert (q_ai['correct'],q_ai['count']) == (25,26), 'QA metric changed; update report!'
    assert (roadmaps['baselineMeanHours'],roadmaps['aiMeanHours']) == (50.6,37.6), 'Roadmap metrics changed; update report!'

if __name__ == '__main__':
    main()
