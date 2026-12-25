# VOICE AND MARKERS. Save the .blend in your project folder beside the voiceover and the .srt, then press Run.
# Puts the voice at frame 1, one marker per subtitle line (VO_01, VO_02 ...), and sets the film length to the voice plus one second.
# Safe to re-run: replaces only the VOICEOVER strip and the VO_* markers.
import bpy, glob, os, re
AUDIO=""; SRT=""        # leave empty to find them beside the .blend
S=bpy.context.scene; here=bpy.path.abspath("//")
if not bpy.data.filepath: raise RuntimeError("Save the .blend in your project folder first.")
def find(given,*ext):
    if given: return bpy.path.abspath(given)
    return next((p for e in ext for p in sorted(glob.glob(glob.escape(here)+"*."+e))),None)
a=find(AUDIO,"wav","mp3","m4a","flac"); s=find(SRT,"srt")
if not a: raise RuntimeError("No voiceover found beside the .blend.")
fps=S.render.fps/S.render.fps_base; E=S.sequence_editor or S.sequence_editor_create()
for x in [x for x in E.strips_all if x.name=="VOICEOVER"]: E.strips.remove(x)
st=E.strips.new_sound("VOICEOVER",a,1,1); st.sound.filepath=bpy.path.relpath(a); S.frame_start=1; S.frame_end=round(st.frame_final_end)-1+round(fps); S.sync_mode="AUDIO_SYNC"
for m in [m for m in S.timeline_markers if m.name.startswith("VO_")]: S.timeline_markers.remove(m)
n=0
if s:
    for h,mi,q in re.findall(r"(\d+):(\d+):([\d,.]+)\s*-->",open(s,encoding="utf-8-sig").read()): n+=1; S.timeline_markers.new("VO_%02d"%n,frame=1+round(fps*(int(h)*3600+int(mi)*60+float(q.replace(",",".")))))
S.frame_set(1); print("@@@ voice",os.path.basename(a),"markers",n,"film ends",S.frame_end)
