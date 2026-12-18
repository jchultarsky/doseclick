"""Preliminary static checks, not a qualification of printed PLA or reliability."""
from math import sin, cos, radians, tan, hypot
# Circular-arc approximation of the straight neck between root blends.
L=30.5
def bend(y,z,a):
    if not a or z<=-32.75:return y,z
    length=min(L,z+32.75)
    t=a*length/L
    dy,dz=y+16.5,z+32.75-length
    return (-16.5-L/a*(1-cos(t))+dy*cos(t)-dz*sin(t),
            -32.75+L/a*sin(t)+dy*sin(t)+dz*cos(t))
def stop_clearance(a):
    # Underside of the moving cap over the fixed pillar's front edge.
    y,z=bend(-40,-1,a)
    return z+(-40-y)*tan(a)+6
def first(f):
    return next(i/100000 for i in range(40000) if f(i/100000))
STOP=first(lambda a:stop_clearance(a)<=0)
TRIP=first(lambda a:bend(-10,-1,a)[0]<-12.05)
def test():
    assert TRIP<STOP
    assert -40<=bend(-40,-1,STOP)[0]+23*cos(STOP)
    for a in (TRIP,STOP):
        print('angle %.3f rad, key center drop %.2f mm, ideal moment load %.2f N, outer strain %.2f%%' %
          (a,8-bend(-30,8,a)[1],3000*(16*1.6**3/12)*a/L/13.5,100*.8*a/L))
    # Conservative rectangle inscribed in the rounded foot contact hull.
    # Even the outer edge of a key stays inside with a 10 degree oblique push.
    margins=[]
    for xkey in range(-69,70,23):
        for x in [xkey-8,xkey+8]:
            for y in (-40,-20):
                margins.append(min(101.5-abs(x),y+65,75-y)-92*tan(radians(10)))
    print('Press line minimum support margin, 10 degrees: %.2f mm'%min(margins))
    assert min(margins)>8
    # All fixed weights and all combinations of dummy loads are vertical forces
    # inside the hull. A weighted average remains inside, with or without tray.
    # An extracted tray is separately supported by hand.
if __name__=='__main__':test()
