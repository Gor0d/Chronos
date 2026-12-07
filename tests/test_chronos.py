import math
import pytest
from chronos import *

def test_gps():
    x=gps(); assert 45<x['gravity_us_day']<46; assert -8<x['velocity_us_day']<-7; assert 38<x['net_us_day']<39

def test_height():
    x=height_shift(.001); assert 1e-19<x['exact_fraction']<1.2e-19; assert math.isclose(x['exact_fraction'],x['weak_fraction'],rel_tol=1e-8)

def test_zero():
    assert energy(90,0)==0; assert height_shift(0)['exact_fraction']==0

def test_low_speed():
    assert math.isclose(energy(2,1e-10),C*C*1e-20,rel_tol=1e-12)

def test_gamma():
    assert math.isclose(gamma_minus_one(.99)+1,1/math.sqrt(1-.99**2))

@pytest.mark.parametrize('b',[-1,1,2,float('nan')])
def test_invalid(b):
    with pytest.raises(ValueError): energy(1,b)
