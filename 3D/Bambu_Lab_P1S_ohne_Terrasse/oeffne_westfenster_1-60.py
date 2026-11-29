"""Öffnet im Dach 1:60 die beiden Fenster im Westgiebel.

Im Dach waren die Westfenster nur ein flacher Rahmen mit Fensterbank auf
geschlossener Wand; die Ostfenster sind offen, mit Laibung und innerem Rahmen.
Das Skript schneidet jedes Ostfenster samt Wand mit einem Kasten aus, dreht es
um 180° um die senkrechte Achse und setzt es an Stelle des Westfensters ein
(Lage aus haus.blend). Der Rahmen trägt den Sturz; die Öffnung braucht keine
Stützen.

Aufruf aus dem Hauptordner des Repos (überschreibt Blender-Datei und STL):

    blender -b 3D/Bambu_Lab_P1S_ohne_Terrasse/Haus_M1-60_Druckteile.blend \\
        --python 3D/Bambu_Lab_P1S_ohne_Terrasse/oeffne_westfenster_1-60.py
"""
from pathlib import Path

import bmesh
import bpy
from mathutils import Matrix

HIER = Path(__file__).resolve().parent
TEIL = "Haus_M1-60_3_Dach"
# Koordinaten des Teils (= STL, Unterseite auf der Druckplatte), mm
OST_Y = 8.33                       # Mitten der Ostfenster ±y (0,50 m neben der Firstlinie)
WEST_Y = 13.83                     # Mitten der Westfenster ±y (0,83 m neben der Firstlinie)
HALB_Y = 6.85                      # Fenster samt Rahmen ±6,59, etwas Rand
Z = (21.2, 38.0)                   # Fensterbank 21,5 bis Rahmen oben 37,67
X = (93.0, 101.0)                  # |x|: Dachraum vor der Wand (93,49) bis vor die Fensterbank (100,67)


def kasten(x0, x1, y0, y1, z0, z1):
    me = bpy.data.meshes.new("Kasten")
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.transform(bm, verts=bm.verts, matrix=Matrix.Translation(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))
                        @ Matrix.Diagonal(((x1 - x0), (y1 - y0), (z1 - z0), 1)))
    bm.to_mesh(me)
    ob = bpy.data.objects.new("Kasten", me)
    bpy.context.scene.collection.objects.link(ob)
    return ob


def boolean(ob, op, other):
    m = ob.modifiers.new("b", "BOOLEAN")
    m.operation, m.object, m.solver = op, other, "EXACT"
    m.use_self = True
    bpy.context.view_layer.objects.active = ob
    bpy.ops.object.modifier_apply(modifier="b")


teil = bpy.data.objects[TEIL]
welt = teil.matrix_world.copy()
teil.matrix_world = Matrix()           # im Koordinatensystem der STL arbeiten

stuecke = []
for sw in (1, -1):                     # Westfenster bei y = +13,83 und -13,83
    yo = -sw * OST_Y                   # passendes Ostfenster: nach der Drehung bei +sw * 8,33
    st = teil.copy(); st.data = teil.data.copy()
    bpy.context.scene.collection.objects.link(st)
    k = kasten(X[0], X[1], yo - HALB_Y, yo + HALB_Y, *Z)
    boolean(st, "INTERSECT", k)
    bpy.data.objects.remove(k)
    # 180° um z, dann in y auf die Westmitte schieben
    st.data.transform(Matrix.Translation((0, sw * (WEST_Y - OST_Y), 0)) @ Matrix.Rotation(3.141592653589793, 4, "Z"))
    stuecke.append(st)

for sw in (1, -1):
    k = kasten(-X[1], -X[0], sw * WEST_Y - HALB_Y, sw * WEST_Y + HALB_Y, *Z)
    boolean(teil, "DIFFERENCE", k)
    bpy.data.objects.remove(k)

for st in stuecke:
    boolean(teil, "UNION", st)
    bpy.data.objects.remove(st)

bm = bmesh.new(); bm.from_mesh(teil.data)
bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
bm.to_mesh(teil.data); bm.free()

for o in bpy.context.scene.objects:
    o.select_set(o == teil)
bpy.context.view_layer.objects.active = teil
bpy.ops.wm.stl_export(filepath=str(HIER / f"{TEIL}.stl"), export_selected_objects=True, apply_modifiers=True)
teil.matrix_world = welt
bpy.ops.wm.save_mainfile()
print("fertig", len(teil.data.polygons), "Flächen")
