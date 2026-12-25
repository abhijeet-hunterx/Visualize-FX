# SUBTITLES. Press Run: makes one caption per line of the .srt file next to this .blend. Safe to re-run (SUB_* objects only).
# Edit any caption in its own text settings; the outline follows. Hide the SUBTITLES collection (eye and camera icons) to switch all off.
# To write your own instead, fill SUBS and leave it non-empty: (first frame, frame when gone, "first line/second line")
SUBS=[]
SRT=""        # leave empty to find the .srt beside the .blend
import bpy
D=bpy.data; S=bpy.context.scene; CAM=D.objects["Camera_Main"]
CY=.73; SIZE=84; OUTL=9; DEP=.005; PX=DEP*36/CAM.data.lens/1920      # height in the frame, letter size and outline in pixels of a 1080x1920 frame
import re, glob, os
def wrap(t):
    w=t.split()
    if len(t)<=22 or len(w)<2: return t
    k=min(range(1,len(w)),key=lambda i:abs(len(" ".join(w[:i]))-len(" ".join(w[i:])))); return " ".join(w[:k])+"/"+" ".join(w[k:])
if not SUBS:
    here=bpy.path.abspath("//"); p=bpy.path.abspath(SRT) if SRT else next(iter(sorted(glob.glob(glob.escape(here)+"*.srt"))),None)
    if not p: raise RuntimeError("No .srt found beside the .blend. Save the .blend in your project folder first.")
    fr=lambda t:1+round(S.render.fps/S.render.fps_base*sum(float(x)*m for x,m in zip(t.replace(",",".").split(":"),(3600,60,1))))
    SUBS=[(fr(a),fr(b),wrap(" ".join(x.split()))) for a,b,x in re.findall(r"([\d:,.]+)\s*-->\s*([\d:,.]+)[^\n]*\n(.*?)(?=\n\s*\n|\Z)",open(p,encoding="utf-8-sig").read().replace("\r",""),re.S)]
for o in [o for o in D.objects if o.name.startswith("SUB_")]: D.objects.remove(o)
for s,p in((D.curves,"SUB_"),(D.node_groups,"GN_Subtitle"),(D.materials,"MAT_Sub_"),(D.actions,"S9_SUB_")):
    for x in [x for x in s if x.name.startswith(p)]: s.remove(x)
C=D.collections.get("SUBTITLES") or D.collections.new("SUBTITLES")
if C.name not in S.collection.children: S.collection.children.link(C)
def mat(n,c,q):
    m=D.materials.new(n); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); e=t.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value=(*c,1); e.inputs[1].default_value=q; o=t.nodes.new("ShaderNodeOutputMaterial"); t.links.new(e.outputs[0],o.inputs[0]); m.diffuse_color=(*[min(1,x*q) for x in c],1); return m
MW=mat("MAT_Sub_White",(1,1,1),4.4); MO=mat("MAT_Sub_Outline",(.35,.55,1),.011)
FONT=next((f for f in D.fonts if "BarlowCondensed-Bold." in f.filepath),None) or D.fonts.get("Bfont Regular")
# letters in front, a dark tube along every letter edge behind them
G=D.node_groups.new("GN_Subtitle","GeometryNodeTree"); G.is_modifier=True; I=G.interface; I.new_socket("Geometry",in_out="INPUT",socket_type="NodeSocketGeometry"); I.new_socket("Geometry",in_out="OUTPUT",socket_type="NodeSocketGeometry")
N=G.nodes; K=G.links.new; gi=N.new("NodeGroupInput"); go=N.new("NodeGroupOutput"); J=N.new("GeometryNodeJoinGeometry"); K(J.outputs[0],go.inputs[0])
a=N.new("GeometryNodeSetMaterial"); a.inputs["Material"].default_value=MW; K(gi.outputs[0],a.inputs["Geometry"]); tr=N.new("GeometryNodeTransform"); K(a.outputs[0],tr.inputs["Geometry"]); tr.inputs["Translation"].default_value=(0,0,(OUTL+4)*PX); K(tr.outputs[0],J.inputs[0])
ci=N.new("GeometryNodeCurvePrimitiveCircle"); ci.inputs["Resolution"].default_value=10; ci.inputs["Radius"].default_value=OUTL*PX; cm=N.new("GeometryNodeCurveToMesh"); mg=N.new("GeometryNodeMergeByDistance"); K(gi.outputs[0],mg.inputs["Geometry"]); mg.inputs["Distance"].default_value=.02*PX; en=N.new("GeometryNodeInputMeshEdgeNeighbors"); eq=N.new("FunctionNodeCompare"); eq.data_type="INT"; eq.operation="EQUAL"; K(en.outputs[0],[x for x in eq.inputs if x.type=="INT"][0]); [x for x in eq.inputs if x.type=="INT"][1].default_value=1
mc=N.new("GeometryNodeMeshToCurve"); K(mg.outputs[0],mc.inputs["Mesh"]); K(eq.outputs[0],mc.inputs["Selection"]); K(mc.outputs[0],cm.inputs["Curve"]); K(ci.outputs[0],cm.inputs["Profile Curve"]); b=N.new("GeometryNodeSetMaterial"); b.inputs["Material"].default_value=MO; K(cm.outputs[0],b.inputs["Geometry"]); K(b.outputs[0],J.inputs[0])
wide=[]
def key(o,path,idx,ks,inter):
    ad=o.animation_data or o.animation_data_create(); ad.action=ad.action or D.actions.new("S9_"+o.name); fc=ad.action.fcurve_ensure_for_datablock(o,path,index=idx)
    for f,v in ks: k=fc.keyframe_points.insert(f,v); k.interpolation=inter; k.handle_left_type=k.handle_right_type="AUTO_CLAMPED"
    fc.update()
objs=[]
for i,(a,b,t) in enumerate(SUBS,1):
    c=D.curves.new("SUB_%02d"%i,"FONT"); c.body=t.replace("/","\n"); c.font=FONT; c.size=SIZE*1.2*PX; c.align_x="CENTER"; c.align_y="CENTER"; c.space_line=.86; c.resolution_u=4; c.fill_mode="FRONT"
    c.materials.append(MW); c.materials.append(MO); o=D.objects.new(c.name,c); C.objects.link(o); o.parent=CAM; o.location=(0,(.5-CY)*1920*PX,-DEP); objs.append((o,a,b))
bpy.context.view_layer.update()
for o,a,b in objs:
    w=o.dimensions.x/PX
    if w>800: o.data.size*=800/w
    wide.append((round(min(w,800)),o.name)); m=o.modifiers.new("Subtitle","NODES"); m.node_group=G
    o.visible_shadow=o.visible_diffuse=o.visible_glossy=o.visible_transmission=o.visible_volume_scatter=False
    for p in("hide_render","hide_viewport"): key(o,p,0,([(1,1)] if a>1 else [])+[(a,0),(b,1)],"CONSTANT")
    for k in range(3): key(o,"scale",k,[(a,.90),(a+3,1.0)],"BEZIER")
S.frame_set(S.frame_current)
print("@@@ subtitles",len(objs),"widest px",sorted(wide,reverse=True)[:4])
