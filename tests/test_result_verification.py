import json
import pytest
import sorting_visualizer as m

def test_verify_composes_with_unique_and_descending(capsys):
    assert m.main(['--algorithm','comb','--values','2,1,2','--unique','--descending','--verify','--json'])==0
    assert json.loads(capsys.readouterr().out)=={'algorithm':'comb','values':[2,1],'input_count':3,'unique_count':2,'verified':True}

@pytest.mark.parametrize('bad',[[1,2],[2,1,1],[1,1,3]])
def test_bad_algorithm_cannot_replace_export(tmp_path,monkeypatch,bad):
    out=tmp_path/'sorted.json';out.write_text('old')
    monkeypatch.setattr(m,'bubble_sort',lambda *a,**kw:bad)
    with pytest.raises(SystemExit) as exc:m.main(['--algorithm','bubble','--values','1,1,2','--verify','--output',str(out)])
    assert exc.value.code==2 and out.read_text()=='old'
