import json
import pytest
import sorting_visualizer as m

def test_comparison_uses_identical_selected_population(tmp_path,capsys):
    out=tmp_path/'comparison.json'
    assert m.main(['--compare','merge,comb','--values','3,1,3,-2','--unique','--descending','--output',str(out)])==0
    data=json.loads(capsys.readouterr().out);assert data==json.loads(out.read_text())
    assert data['input_count']==4 and data['selected_count']==3 and data['verified'] is True
    assert [r['values'] for r in data['comparison']]==[[3,1,-2],[3,1,-2]]
    assert all(r['elapsed_seconds']>=0 for r in data['comparison'])

def test_failed_comparison_cannot_replace_export(tmp_path,monkeypatch):
    out=tmp_path/'comparison.json';out.write_text('old')
    monkeypatch.setattr(m,'comb_sort',lambda *a,**kw:[9])
    with pytest.raises(SystemExit):m.main(['--compare','merge,comb','--values','2,1','--output',str(out)])
    assert out.read_text()=='old'

@pytest.mark.parametrize('names',['merge','merge,merge','merge,unknown'])
def test_invalid_algorithm_sets_fail(names):
    with pytest.raises(SystemExit) as exc:m.main(['--compare',names])
    assert exc.value.code==2


def test_comparison_budget_rejects_before_algorithm_work(monkeypatch):
    monkeypatch.setattr(m,'merge_sort',lambda *a,**kw:pytest.fail('must reject before sorting'))
    with pytest.raises(SystemExit) as exc:m.main(['--compare','merge,comb','--values',','.join(map(str,range(2001)))])
    assert exc.value.code==2
