import json,pytest
from sorting_visualizer import radix_sort,main

@pytest.mark.parametrize('reverse',[False,True])
def test_signed_radix_extremes_and_duplicates(reverse):
    data=[-(2**63),2**63-1,-1,0,1,-1,255,256]
    expected=sorted(data,reverse=reverse)
    assert radix_sort(data,visualize=False,reverse=reverse)==expected

def test_radix_cli_and_range_validation(capsys):
    assert main(['--algorithm','radix','--values','3,-1,2','--json'])==0
    assert json.loads(capsys.readouterr().out)['values']==[-1,2,3]
    with pytest.raises(ValueError):radix_sort([2**63],visualize=False)
