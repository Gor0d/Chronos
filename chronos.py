"""CHRONOS baseline; SI units, idealized spherical Earth, circular orbit."""
import math, json
C=299792458.0
GM=3.986004418e14
R=6378137.0
DAY=86400.0

def gamma_minus_one(beta):
    if not math.isfinite(beta) or not 0<=beta<1: raise ValueError('Require 0 <= beta < 1')
    s=math.sqrt((1-beta)*(1+beta))
    return beta**2/(s*(1+s))

def energy(mass,beta):
    if not math.isfinite(mass) or mass<0: raise ValueError('Invalid mass')
    return mass*C*C*gamma_minus_one(beta)

def gps(r=26560000.0):
    if not math.isfinite(r) or r<=R: raise ValueError('Orbit must exceed Earth radius')
    v=math.sqrt(GM/r)
    gravity=GM*(1/R-1/r)/C**2*DAY*1e6
    velocity=-v*v/(2*C**2)*DAY*1e6
    return dict(orbital_speed_m_s=v, gravity_us_day=gravity, velocity_us_day=velocity, net_us_day=gravity+velocity)

def height_shift(h):
    if not math.isfinite(h) or h<0: raise ValueError('Invalid height')
    # Rationalized exact ratio of stationary Schwarzschild clock rates.
    a=2*GM/(R*C*C)
    delta=a*(h/(R+h))
    x=delta/(1-a)
    exact=x/(math.sqrt(1+x)+1)
    weak=GM/R**2*h/C**2
    return dict(height_m=h, weak_fraction=weak, exact_fraction=exact, seconds_per_day=exact*DAY)

if __name__=='__main__':
    print(json.dumps({'EXP-001':gps(),'EXP-002':height_shift(.001),'energy_90kg_099c_J':energy(90,.99)},indent=2))
