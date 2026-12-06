import json,random
import pytest
import sorting_visualizer as m

@pytest.mark.parametrize('reverse',[False,True])
def test_gnome_matches_reference_in_place(reverse):
    rng=random.Random(17)
    for size in [0,1,2,10,80]:
        values=[rng.randint(-10,10) for _ in range(size)];expected=sorted(values,reverse=reverse)
        assert m.gnome_sort(values,visualize=False,reverse=reverse) is values
        assert values==expected

def test_gnome_cli_and_comparison_are_verified(capsys):
    assert m.main(['--algorithm','gnome','--values','3,-1,3,0','--unique','--descending','--verify','--json'])==0
    assert json.loads(capsys.readouterr().out)['values']==[3,0,-1]
    assert m.main(['--compare','gnome,merge','--values','3,-1,3,0'])==0
    assert all(row['values']==[-1,0,3,3] for row in json.loads(capsys.readouterr().out)['comparison'])

def test_gnome_uses_shared_animation_budget(monkeypatch):
    calls=[];monkeypatch.setattr(m,'print_array',lambda *a,**kw:calls.append(a));monkeypatch.setattr(m.time,'sleep',lambda _:None)
    token=m.FRAME_BUDGET.set(1)
    try:assert m.gnome_sort([3,2,1])==[1,2,3]
    finally:m.FRAME_BUDGET.reset(token)
    assert len(calls)<=1
