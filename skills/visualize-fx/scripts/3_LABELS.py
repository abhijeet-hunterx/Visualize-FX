# LABELS. Edit the list, then press Run. Each run rebuilds every label from the list (LBL_* objects only).
# The plate stays fixed to the camera. The amber line follows LBL_xx_Target: move that empty, or name an object for it to follow.
# id, text lines, plate centre in pixels (x, y from top left of 1080x1920), object to follow or None, point in the scene, frame to place it at, first frame, frame when gone
#   Use "title" instead of an object name for a plate with no line.
L=[
("01_Example",["Your label"],(640,330),None,(.05,0,.10),24,13,73),
]
import bpy, math, json, os
from mathutils import Vector
D=bpy.data; S=bpy.context.scene; CAM=D.objects["Camera_Main"]
PX=.03*36/CAM.data.lens/1920; DEP=.03     # one pixel of a 1080x1920 frame, in metres, 3 cm in front of the lens
for o in [o for o in D.objects if o.name.startswith("LBL_")]: D.objects.remove(o)
for s,p in((D.meshes,"LBL_"),(D.curves,"LBL_"),(D.node_groups,"GN_Leader"),(D.materials,"MAT_Label_"),(D.actions,"S8_")):
    for x in [x for x in s if x.name.startswith(p)]: s.remove(x)
C=D.collections.get("LABELS") or D.collections.new("LABELS")
if C.name not in S.collection.children: S.collection.children.link(C)
COL=globals().get("COL") or {"Navy":(.0211,.0360,.0700),"Amber":(1.40,.55,.004),"White":(4.376,4.376,4.376)}   
M={}
for n,c in COL.items():
    m=M[n]=D.materials.new("MAT_Label_"+n); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); e=t.nodes.new("ShaderNodeEmission"); q=max(max(c),1e-6); e.inputs[0].default_value=(*[x/q for x in c],1); e.inputs[1].default_value=q; o=t.nodes.new("ShaderNodeOutputMaterial"); t.links.new(e.outputs[0],o.inputs[0]); m.diffuse_color=(*[min(1,x) for x in c],1)
FONT=next((f for f in D.fonts if "BarlowCondensed-SemiBold" in f.filepath),None) or D.fonts.get("Bfont Regular")
# --- leader line: node group working in camera space
G=D.node_groups.new("GN_Leader","GeometryNodeTree"); G.is_modifier=True; I=G.interface
I.new_socket("Geometry",in_out="OUTPUT",socket_type="NodeSocketGeometry")
for n,k in(("Geometry","Geometry"),("Target","Object"),("Plate","Object"),("Grow","Float")): I.new_socket(n,in_out="INPUT",socket_type="NodeSocket"+k)
N=G.nodes; K=G.links.new
def nd(t,**k):
    x=N.new(t)
    for a,v in k.items(): setattr(x,a,v)
    return x
gi=nd("NodeGroupInput"); go=nd("NodeGroupOutput")
def mth(op,a,b=None,clamp=False):
    x=nd("ShaderNodeMath",operation=op,use_clamp=clamp)
    for i,v in enumerate((a,b)):
        if v is None: continue
        if isinstance(v,(int,float)): x.inputs[i].default_value=v
        else: K(v,x.inputs[i])
    return x.outputs[0]
def oi(sock): x=nd("GeometryNodeObjectInfo",transform_space="RELATIVE"); K(gi.outputs[sock],x.inputs["Object"]); return x.outputs["Location"]
sx=nd("ShaderNodeSeparateXYZ"); K(oi("Target"),sx.inputs[0]); f=mth("DIVIDE",-DEP,sx.outputs[2])
cx=nd("ShaderNodeCombineXYZ"); K(mth("MULTIPLY",sx.outputs[0],f),cx.inputs[0]); K(mth("MULTIPLY",sx.outputs[1],f),cx.inputs[1]); cx.inputs[2].default_value=-DEP; tip=cx.outputs[0]
g=gi.outputs["Grow"]; dot=mth("MULTIPLY",g,3.0,True); ln=mth("DIVIDE",mth("SUBTRACT",g,.2),.8,True)
mx=nd("ShaderNodeMix",data_type="VECTOR"); K(ln,mx.inputs[0]); v=[s for s in mx.inputs if s.type=="VECTOR" and s.name in("A","B")]; K(tip,v[0]); K(oi("Plate"),v[1]); end=[s for s in mx.outputs if s.type=="VECTOR"][0]
J=nd("GeometryNodeJoinGeometry"); K(J.outputs[0],go.inputs[0])
def off(vec,z): a=nd("ShaderNodeVectorMath",operation="ADD"); K(vec,a.inputs[0]); a.inputs[1].default_value=(0,0,z*PX); return a.outputs[0]
def piece(w,r,z,mat):   # flat ribbon + disc
    d=nd("ShaderNodeVectorMath",operation="SUBTRACT"); K(end,d.inputs[0]); K(tip,d.inputs[1]); le=nd("ShaderNodeVectorMath",operation="LENGTH"); K(d.outputs[0],le.inputs[0])
    mid=nd("ShaderNodeVectorMath",operation="ADD"); K(end,mid.inputs[0]); K(tip,mid.inputs[1]); h=nd("ShaderNodeVectorMath",operation="SCALE"); K(mid.outputs[0],h.inputs[0]); h.inputs["Scale"].default_value=.5
    sp=nd("ShaderNodeSeparateXYZ"); K(d.outputs[0],sp.inputs[0]); ro=nd("ShaderNodeCombineXYZ"); K(mth("ARCTAN2",sp.outputs[1],sp.outputs[0]),ro.inputs[2])
    gr=nd("GeometryNodeMeshGrid"); K(le.outputs["Value"],gr.inputs["Size X"]); gr.inputs["Size Y"].default_value=w*PX; gr.inputs["Vertices X"].default_value=2; gr.inputs["Vertices Y"].default_value=2
    ci=nd("GeometryNodeMeshCircle",fill_type="NGON"); ci.inputs["Vertices"].default_value=48; ci.inputs["Radius"].default_value=r*PX
    sc=nd("ShaderNodeCombineXYZ"); [K(dot,sc.inputs[i]) for i in range(3)]
    for src,pos,rot,scl,dz in((gr.outputs["Mesh"],h.outputs[0],ro.outputs[0],None,z),(ci.outputs["Mesh"],tip,None,sc.outputs[0],z+2)):
        tr=nd("GeometryNodeTransform"); K(src,tr.inputs["Geometry"]); K(off(pos,dz),tr.inputs["Translation"])
        if rot: K(rot,tr.inputs["Rotation"])
        if scl: K(scl,tr.inputs["Scale"])
        sm=nd("GeometryNodeSetMaterial"); K(tr.outputs[0],sm.inputs["Geometry"]); sm.inputs["Material"].default_value=mat; K(sm.outputs[0],J.inputs[0])
piece(13,20,-24,M["Navy"]); piece(6,14,-16,M["Amber"])
SK={i.name:i.identifier for i in I.items_tree if getattr(i,"in_out","")=="INPUT"}
def rrect(name,w,h,r,z,mat):
    pts=[]
    for cx_,cy_,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(9): a=math.radians(a0+i*11.25); pts.append((PX*(cx_+r*math.cos(a)),PX*(cy_+r*math.sin(a)),PX*z))
    me=D.meshes.new(name); me.from_pydata(pts,[],[list(range(len(pts)))]); me.materials.append(mat); return me
def cam_only(o): o.visible_shadow=o.visible_diffuse=o.visible_glossy=o.visible_transmission=o.visible_volume_scatter=False
def link(o,p=None,hide=False): C.objects.link(o); o.parent=p; o.hide_select=hide; return o
def key(o,path,idx,ks,inter="BEZIER"):
    ad=o.animation_data or o.animation_data_create(); ad.action=ad.action or D.actions.new("S8_"+o.name); fc=ad.action.fcurve_ensure_for_datablock(o,path,index=idx)
    for f_,v_ in ks:
        k=fc.keyframe_points.insert(f_,v_); k.interpolation=inter; k.handle_left_type=k.handle_right_type="AUTO_CLAMPED"
    fc.update()
home=S.frame_current
for id_,lines,(px,py),par,wp,tf,a,b in L:
    S.frame_set(tf); dg=bpy.context.evaluated_depsgraph_get()
    T=D.objects.new(f"LBL_{id_}_Target",None); T.empty_display_type="SPHERE"; T.empty_display_size=.004; C.objects.link(T)
    P=D.objects[par] if par and par!="title" else None
    if P:
        T.parent=P
        if wp is None:
            if par=="REC_Sheet": T.location=(0,0,0)
            else: bb=[Vector(c) for c in P.bound_box]; mw=P.evaluated_get(dg).matrix_world; w=[mw@c for c in bb]; zc=.35*max(x.z for x in w)+.65*min(x.z for x in w); T.location=mw.inverted()@Vector((sum(x.x for x in w)/8,sum(x.y for x in w)/8,zc))
        else: T.location=P.evaluated_get(dg).matrix_world.inverted()@Vector(wp)
    elif par!="title": T.location=wp
    R=link(D.objects.new(f"LBL_{id_}_Root",None),CAM); R.empty_display_type="PLAIN_AXES"; R.empty_display_size=.0015; R.location=((px-540)*PX,(960-py)*PX,-DEP); R["grow"]=0.0
    if par=="title": T.parent=R
    tc=D.curves.new(f"LBL_{id_}_Text","FONT"); tc.body="\n".join(lines); tc.font=FONT; tc.size=65*PX*1.2; tc.align_x="CENTER"; tc.align_y="CENTER"; tc.space_line=.92; tc.resolution_u=6; tc.materials.append(M["White"])
    X=link(D.objects.new(tc.name,tc),R); X.location.z=10*PX; cam_only(X); bpy.context.view_layer.update()
    bb=[Vector(c) for c in X.evaluated_get(bpy.context.evaluated_depsgraph_get()).bound_box]; x0,x1=min(c.x for c in bb),max(c.x for c in bb); y0,y1=min(c.y for c in bb),max(c.y for c in bb); X.location.x=-(x0+x1)/2; X.location.y=-(y0+y1)/2
    w=(x1-x0)/PX+64; h=(y1-y0)/PX+44
    B=link(D.objects.new(f"LBL_{id_}_Border",rrect(f"LBL_{id_}_Border",w+10,h+10,21,0,M["Amber"])),R); Q=link(D.objects.new(f"LBL_{id_}_Plate",rrect(f"LBL_{id_}_Plate",w,h,16,5,M["Navy"])),R)
    Z=link(D.objects.new(f"LBL_{id_}_Leader",D.meshes.new(f"LBL_{id_}_Leader")),CAM)
    md=Z.modifiers.new("GN_Leader","NODES"); md.node_group=G
    if hasattr(md,"properties") and hasattr(md.properties,"inputs"):
        inputs=md.properties.inputs
        getattr(inputs,SK["Target"]).value=T
        getattr(inputs,SK["Plate"]).value=R
        path=f'modifiers["GN_Leader"].properties.inputs.{SK["Grow"]}.value'
    else:
        md[SK["Target"]]=T
        md[SK["Plate"]]=R
        path=f'modifiers["GN_Leader"]["{SK["Grow"]}"]'
    dr=Z.driver_add(path).driver; dr.type="AVERAGE"; va=dr.variables.new(); va.name="g"; va.targets[0].id=R; va.targets[0].data_path='["grow"]' 
    for o in (B,Q,Z): cam_only(o)
    # in: dot, line, then plate pops with a small overshoot (8 frames). out: plate shrinks, line runs back into the dot (6 frames)
    key(R,'["grow"]',0,[(a,0.0),(a+5,1.0),(b-5,1.0),(b,0.0)])
    for i in range(3): key(R,"scale",i,[(a+2,.0001),(a+6,1.07),(a+8,1.0),(b-6,1.0),(b-2,.0001)])
    for o in (X,B,Q): [key(o,p,0,[(1,1),(a+2,0),(b-2,1)] if a+2>1 else [(a+2,0),(b-2,1)],"CONSTANT") for p in("hide_render","hide_viewport")]
    for p in("hide_render","hide_viewport"): key(Z,p,0,[(1,1),(a,0),(b,1)],"CONSTANT")
    print("@@@ label",id_,"plate px",round(w),round(h),"x",round((px-w/2)/1080,3),round((px+w/2)/1080,3),"y from top",round((py-h/2)/1920,3),round((py+h/2)/1920,3))
S.frame_set(home)
