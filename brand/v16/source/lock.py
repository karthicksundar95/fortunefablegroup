"""THE LOCK. Two identical Fs, one turned half a circle, closing into one block. y down."""
from shapely.geometry import box
from shapely.ops import unary_union as U
from shapely import affinity as af
def lock(stem=50,arm=43,gap=9,W=250):
    H=4*arm+3*gap; a=U([box(0,0,stem,H),box(0,0,W-stem-gap,arm),box(0,2*(arm+gap),W-stem-gap,3*arm+2*gap)])
    b=af.rotate(a,180,origin=(W/2,H/2)); return a,b
BIG=dict(stem=50,arm=43,gap=9); SMALL=dict(stem=48,arm=38,gap=16)
