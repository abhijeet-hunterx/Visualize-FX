# QUALITY. Pick one mode, then press Run. Changes render settings only.
MODE="LAPTOP"        # "LAPTOP" = EEVEE, light    "PC_EEVEE" = EEVEE, best    "PC_CYCLES" = Cycles using your existing device settings
import bpy
S=bpy.context.scene; R=S.render; e=S.eevee; c=S.cycles
def put(o,**k):
    for n,v in k.items():
        if hasattr(o,n): setattr(o,n,v)
R.use_simplify=MODE=="LAPTOP"; R.simplify_subdivision=1; R.use_motion_blur=False; R.resolution_percentage=100
if MODE=="PC_CYCLES":
    R.engine="CYCLES"; put(c,samples=80,use_adaptive_sampling=True,adaptive_threshold=.04,preview_samples=48,use_preview_denoising=True,max_bounces=10,diffuse_bounces=4,glossy_bounces=6,transmission_bounces=10)
    # Configure your preferred Cycles device in Blender preferences.
else:
    R.engine="BLENDER_EEVEE"; pc=MODE=="PC_EEVEE"
    put(e,taa_render_samples=256 if pc else 64,taa_samples=32 if pc else 8,use_raytracing=pc,use_shadows=True,use_shadow_jitter_viewport=pc)
k=bpy.data.objects.get("CTRL_Room")
if k: k["eevee_lift"]=0.0 if MODE=="PC_CYCLES" else 1.0; k.update_tag()      # EEVEE bounces less light, so the room gets a little extra
print("@@@ quality",MODE,R.engine)
