"""Focused checks for grading contracts, run with python3 -B practice/check_bank.py."""
import json
from pathlib import Path
from grader import grade, matches
from catalog import titles

questions = json.loads(Path(__file__).with_name('bank.js').read_text().split(' = ',1)[1])
assert [q['id'] for q in questions] == list(titles)

def check(q, source):
    results = json.loads(grade(dict(q, source=source)))
    assert len(results)==8 and all(not detail for _,detail in results[3:])
    return sum(ok for ok,_ in results)

for question in questions:
    assert check(question,question['solution'])==8,question['title']
    assert check(question,question['starter'])<8,question['title']
    if question['id']==133:
        assert check(question,question['starter'].replace('pass','return node'))==1
assert matches(210,[3,[[2,1]]],[1,0,2],[0,1,2])
assert not matches(210,[3,[[2,1]]],[2,0,1],[0,1,2])
assert matches(15,[],[[1,-1,0]],[[-1,0,1]])
assert not matches(15,[],[[1,-1,0]]*2,[[-1,0,1]])
assert not matches(46,[],[[1,2],[1,2]],[[1,2],[2,1]])
print('65 matching IDs, 520 reference cases, 65 incomplete submissions and special validators passed')
