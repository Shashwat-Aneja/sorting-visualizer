import json
import random
import pytest
import sorting_visualizer as m

@pytest.mark.parametrize('reverse',[False,True])
def test_comb_sort_matches_reference_for_duplicates_negatives_and_empty(reverse):
    rng=random.Random(42)
    for size in [0,1,2,10,100]:
        values=[rng.randint(-20,20) for _ in range(size)]
        assert m.comb_sort(values.copy(),visualize=False,reverse=reverse)==sorted(values,reverse=reverse)

def test_cli_comb_composes_with_unique_descending_and_json(capsys):
    assert m.main(['--algorithm','comb','--values','3,-1,3,0','--unique','--descending','--json'])==0
    assert json.loads(capsys.readouterr().out)['values']==[3,0,-1]

def test_comb_frames_use_shared_budget(monkeypatch):
    calls=[];monkeypatch.setattr(m,'print_array',lambda *args,**kwargs:calls.append(args));monkeypatch.setattr(m.time,'sleep',lambda _:None)
    token=m.FRAME_BUDGET.set(1)
    try:assert m.comb_sort([4,3,2,1])==[1,2,3,4]
    finally:m.FRAME_BUDGET.reset(token)
    assert len(calls)<=1
