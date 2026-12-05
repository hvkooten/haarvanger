import sys, numpy as np, trimesh
from manifold3d import Manifold, CrossSection
# ---- parameters (mm) ----
W      = 52.0   # breedte inzetstuk (goot 58 - U-rooster - speling)
H      = 14.0   # hoogte pinnen
RAIL_W, RAIL_H = 4.0, 3.0
BAR_W, BAR_Z0, BAR_Z1 = 4.0, 1.5, 3.5   # dwarsbalk, 1.5 mm vrij boven bodem voor water
PITCH  = 33.0   # afstand tussen pinrijen
PIN_SP = 9.0    # hart-op-hart pinnen
PIN_D0, PIN_D1 = 4.0, 2.8               # v2: dikkere, stevigere pinnen
STAGGER = True                          # pinnen om-en-om verspringen per rij
SEG    = 2.0  # 
def piece(L, handle=False):
    parts=[]
    for y in (0, W-RAIL_W):
        parts.append(Manifold.cube([L, RAIL_W, RAIL_H]).translate([0,y,0]))
    end = L - (12 if handle else 0)
    n = int((L-PITCH/2)//PITCH)+1
    xs = [PITCH/2 + i*PITCH for i in range(n) if PITCH/2+i*PITCH <= end-BAR_W]
    for k,x in enumerate(xs):
        parts.append(Manifold.cube([BAR_W, W, BAR_Z1-BAR_Z0]).translate([x-BAR_W/2,0,BAR_Z0]))
        npins = int((W-2*RAIL_W)//PIN_SP) + 1
        if STAGGER and k%2: npins -= 1
        y0 = (W-(npins-1)*PIN_SP)/2
        for j in range(npins):
            c = Manifold.cylinder(H, PIN_D0/2, PIN_D1/2, 24).translate([x, y0+j*PIN_SP, 0])
            parts.append(c)
    # end caps (short crossbars at ends, low) for stiffness
    for x in (0, L-BAR_W):
        parts.append(Manifold.cube([BAR_W, W, BAR_Z1-BAR_Z0]).translate([x,0,BAR_Z0]))
    if handle:
        # trekoog aan het eind: verticale ring in XZ-vlak
        ro, ri, t = 7.0, 4.0, 3.0
        ring = (Manifold.cylinder(t, ro, ro, 48) - Manifold.cylinder(t, ri, ri, 48))
        ring = ring.rotate([90,0,0]).translate([L-ro-1, W/2 + t/2, H-ro])
        post = Manifold.cube([2*ro-4, t, H-ro]).translate([L-2*ro+1, W/2-t/2, 0])
        parts += [ring, post]
    m = Manifold.compose(parts) if False else parts[0]
    for p in parts[1:]: m = m + p
    return m
def save(m, fn):
    me = m.to_mesh()
    tm = trimesh.Trimesh(me.vert_properties[:,:3], me.tri_verts)
    tm.export(fn); return tm
out = sys.argv[1]
t=save(piece(135, handle=False), f"{out}/haarvanger_deel_A_135mm.stl")
t2=save(piece(135, handle=True), f"{out}/haarvanger_deel_B_met_trekoog_135mm.stl")
t3=save(piece(42), f"{out}/proefstuk_42mm.stl")
for x in (t,t2,t3): print(x.bounds.tolist(), x.is_watertight)
