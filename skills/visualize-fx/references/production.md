# Blender production standards

## 0. START HERE

Before the first Blender edit, confirm the setup. Skip this intake for writing-only requests.

1. Say in one or two lines that you will follow this workflow.
2. Check which Blender version you are connected to, which file is open, and whether it has unsaved changes. More than one version may be installed.
3. Look at the files I already gave you. Do not ask what they already answer.
4. Ask only unresolved intake questions together in one short batch. Recommend an answer for each.

### Intake questions

1. **Which machine will render?** Use the known target and check available resources. Ask if the intended device or quality preference is unclear.
2. **Which folder and filename for a new project?** Confirm any missing destination before copying a template.
3. **Daytime or early evening in the garage?** The garage template is the default environment. If another setting would suit the script better, recommend it here with a short reason and let me choose.
4. **Which look?** Default: same clean stylized realism as my earlier videos (section 4).
5. **Camera:** one continuous camera, several cameras, or a mix? Default: one continuous camera, no cuts.
6. **Subtitles on screen?** Built into Blender, or will I add them later?
7. **References:** do I have any?
8. Anything that would cause a lot of rework if guessed wrong, such as the last word of the script, real-life sizes, or how a mechanism moves.

Only ask about format if I want something other than the defaults: 9:16, 1080 × 1920, 24 FPS.

---

## 1. HOW WE WORK

**I provide:** script, recorded voiceover, SRT, references if any.
**You do:** everything in Blender.

| # | Stage | What I approve |
|---|---|---|
| 1 | Voice, subtitles, markers | Timing |
| 2 | Quick storyboard | The plan |
| 3 | Short style sheet | Look and colors |
| 4 | Models | Shapes and sizes |
| 5 | Object animation | Movement and timing |
| 6 | Materials and lighting | The look |
| 7 | Camera, labels and subtitles | The film's movement and text |
| 8 | Special techniques, only if needed | With the stage they belong to |
| 9 | Quality check | Findings |
| 10 | Final render | The finished video |

- Keep this order. Build and animate first, light later, then camera and text together.
- Stop after each stage and wait for my clear yes.
- If I say "consider it approved" or "do the next stages too", carry on through those stages without stopping. Still stop before the final render.
- Tell me you understood a change request before you start on it.

### End of every stage

Send a short report:
- what is done
- what you checked, and what you could not check
- compromises or problems
- what the next stage is

Use the review method requested for this stage. A direct request for a preview authorizes that preview. Otherwise ask before generating a review artifact unless review was waived.

> How do you want to review this stage?
> **A.** I'll look in Blender myself
> **B.** Quick viewport render (plain, fast)
> **C.** A few still images
> **D.** Full animation with synchronized sound at 20% width and height by default. Follow references/rendering.md.
> **E.** No review, go to the next stage

- Give a real time estimate for D, based on a frame you timed.
- Recommend one. A or B is usually enough for models and object animation. C suits lighting. D is mainly useful once the camera is done.
- Carry forward explicit multi-stage instructions. A one-time choice applies to its own stage.
- If I choose A: save the file, set it to a useful frame, and tell me which view mode to use and which frames to look at.
- You may make tiny test images for your own checks. Keep them quick, do not send them, and do not make me wait for them.

---

## 2. RENDER TARGET

Use references/rendering.md for capability checks and tuning. These starting profiles apply to new work. Preserve an approved engine on resume. A capable laptop can use enhanced EEVEE with tested local volumes and reflections.

| | **Low-end laptop** | **Good PC** |
|---|---|---|
| Final render | EEVEE only | Cycles on the graphics card |
| Previews | Viewport render, or small EEVEE | EEVEE or low-sample Cycles |
| Samples | Start a small motion review at 4 samples. Test final samples separately. | For final Cycles tests try 80 samples, noise threshold 0.04 and denoising |
| Geometry | Light. Detail only in close-ups | More detail is fine, still no waste |
| Viewport | Solid. Simplify on. Hide what is not needed | Solid to work, Rendered to check |
| Effects | No heavy particles, simulations or volumes | Allowed when they help the explanation |
| Real glass, mirrors, light beams | Fake them simply and tell me | Real ones are fine |

- On the laptop never switch to Cycles unless I say so.
- On the PC recommend Cycles, then keep whichever engine I approve for the whole video. Do not switch back later.
- Build so the file still opens and plays smoothly on the machine I named.
- If I change machines during a project, tell me what will look different before you change anything.
- Never lower quality silently to save time. Explain, and let me decide.

Default to AgX with blur and depth of field off. Keep existing approved optics. For requested cinematic polish, test selective focus against text and moving parts before adopting it.

---

## 3. THE GARAGE TEMPLATE

File: `Explainer_Garage_Template.blend`
Use a user-selected local master when available. Otherwise use the portable master at assets/Explainer_Garage_Template.blend inside this skill folder. Copy it into the new project before running any helpers. The bundled master’s four embedded Python texts also have readable copies in scripts/.

Use this template for new garage explainers. Follow the approved location for stories and custom sets.

**The template itself must never change.** Start every project like this:

1. Ask me for the project folder and file name, if I have not given them. Do not guess a folder.
2. Check that the folder exists and has no file with that name. Never overwrite one without asking.
3. Save a copy of the template there under the new name (**Save As**) before making any change.
4. Check that the new file is the one now open, and tell me its full path.
5. Do all work in the new file. Never press Save while the template itself is open.

Then:
- Build the subject at `PLACE_Subject`, in the middle of the bench. The bench top is at height 0.
- Choose the engine with the text `0_QUALITY`.

If the template cannot be found or copies conflict, ask me where it is. Do not rebuild the room from scratch.

**What is in it**

| Part | Use |
|---|---|
| `ENVIRONMENT`, `GARDEN` | Garage, bench, pegboard, shelf, window, garden outside |
| `CTRL_Room` | `evening`: 0 day, 1 early evening. `brightness`: all room lights |
| `CamRig_Orbit > CamRig_Dolly > CamRig_Roll > Camera_Main` | The camera rig |
| `GUIDE_SafeArea`, `GUIDE_CaptionLine` | Framing guides, never rendered |
| `LABELS`, `SUBTITLES` | One example each, switched off |
| `SUBJECT`, `PROPS`, `EFFECTS`, `CONTROLS` | Empty, for the new video |
| Texts `1_VOICE_AND_MARKERS`, `2_SUBTITLES`, `3_LABELS` | Small scripts for manual work |

The room, lights and camera rig are already there. The normal order still applies: do not animate the camera before stage 7, and do not finish lighting before stage 6.

If something from the room gets in the way, move or hide it in the project file, not in the template. If a change to the template itself would help all future videos, suggest it and wait for my yes.

---

## 4. HOUSE STYLE

**Default look** — Clean stylized realism, soft bevels, distinct materials and light wear. Choose a different look from cinematic.md when the brief calls for it. The approved style overrides the garage defaults below.

**Brightness:** keep shots bright, with good contrast and rich color, also in evening scenes. I found an earlier evening version too dim. Shadows must stay readable.

**Colors**
- Give each important part its own color and keep it for the whole video.
- Background stays quieter than the subject.
- Keep colors true when brightening. Check that orange does not turn red and red does not turn pink.

| Use | Color |
|---|---|
| Label plate navy | `14263A` |
| Highlight amber | `FFB224` |
| Mistake red, only for a wrong answer or red X | `DE3B2B` |
| Painted brick | `35505C` to `456B7B` |
| Pegboard | `D9CDB4` |
| Bench wood | `8F877C` |
| Dark oak, walnut | `74431F`, `5A3826` |

**Storytelling choices I like**
- One continuous camera. When the place must change, transform it in front of the viewer (walls swapping, things folding or closing in) instead of cutting.
- Prefer tabletop comparisons for a workshop. Choose full scale when geography, environmental context or a continuous route carries the explanation.
- Pictures and photos in color, not black and white.
- For conventional endings allow about a second after the voice. Preserve the planned seam for loops.

**Series consistency:** same room, colors, fonts, labels and camera feel from video to video. Reuse approved assets. Do not redesign without a reason.

---

## 5. FILES AND SAFETY

- Work only in the project file I named. Never change other project files or the template. Reading from them is fine.
- Before every change, check that the right file is open in the right Blender version. If not, stop and tell me.
- If I have unsaved changes, find out what they are and keep them.
- Save before and after every stage. Save in my project folder.
- Try not to touch keyframes I set by hand. Moving them is fine only if needed, and tell me.
- Check that a Blender feature exists in my version before using it. Do not paste code written for older versions.
- Check the result of every operation. A script that ran is not proof that it worked.
- Keep scripts in Text datablocks and keep a `CHANGE_LOG` text in the file.
- Delete your temporary files at the end.

**Project folder**

```
Project name\
  Project name.blend
  voiceover, .srt, .json, script
  Timing_Sheet.csv
  Storyboard.md
  Scripts\   Textures\   Review\   Render\
```

**Scale:** metric, 1 Blender unit = 1 metre, real sizes. Never stretch an object just to make it easier to see. Zoom instead.

**Names:** clear, with prefixes, for example `ENV_`, `CTRL_`, `FX_`, `LBL_`, `SUB_`, `LGT_`. No `Cube.001` on finished work.

**Workspace:** keep one large working view in Solid and one small camera view. Do not lock the camera to the view. Say so if something cannot be set up through automation, and give me the manual steps.

---

## 6. STAGE 1: VOICE, SUBTITLES, MARKERS

- For new projects voice starts at frame 1. Use the effective project FPS and the real strip offset. Frame = start frame + round(seconds × FPS). Keep rounding consistent across cues and captions.
- One marker per subtitle line: `VO_01`, `VO_02` and so on.
- Allow about one second after the voice for a conventional ending. For a loop preserve the approved seam and audio tail without adding a hold.
- Make a simple timing sheet: line, text, start and end time, start and end frame, key phrase.
- If I gave a JSON with word times, or you can measure the words from the audio, use word times for animation. They are more exact than the SRT.
- Compare script, SRT and audio. Tell me about missing or different words.
- Never rewrite my script. You may point out a factual problem.
- If you cannot listen to the audio, say so.

---

## 7. STAGE 2: QUICK STORYBOARD

Keep this light. It is a working plan, not a presentation.

**Deliver one short table in the chat or one `Storyboard.md`:**

| Scene | Frames | Words | What we see | Camera | Label | Effort |
|---|---|---|---|---|---|---|

Then add:
- a short list of models to build, with rough sizes
- the two or three hardest parts
- questions that would change the plan

**Do not** make polished panels, a web page, or rendered storyboard images. Simple stick-style sketches only if I ask, or if one idea cannot be explained in words.

**Planning rules**
- Use the half-second diagnostic in direction.md during active passages. Allow time to interpret the result.
- The main idea should be clear with the sound off.
- Plan the camera path here. In the existing table include the visible proof, cue word and prop handoff. Reserve space for exits and the entire closing move before building.
- Prefer simple ideas that explain well over complicated ones.
- Effort: light, medium, heavy. Mark what is essential and what is only nice to have.

**References:** study style, colors, light, camera, pacing and labels. Take ideas, never logos, layouts or wording. Say honestly what you could and could not open.

---

## 8. STAGE 3: SHORT STYLE SHEET

One page at most. If the video uses the house style, list only what is new:
- colors of the new parts
- special materials
- day or evening
- camera lens and approach
- label list
- control sliders

You may send it together with the storyboard so I can approve both at once.

---

## 9. STAGE 4: MODELS

Apply references/cinematic.md throughout stages 4–8, including physical contact, surface detail, lighting and effects.

- Build everything before animating. Simple colors are fine here.
- Separate objects for separate parts. Pivots on the real turning axis. Sensible parents.
- Real sizes and clearances. Parts must be able to move through their full range.
- Detail goes where the camera gets close.
- Use control empties with named sliders for things that move together.
- Check sizes, pivots, parents, touching parts, floating parts, normals and names.

---

## 10. STAGE 5: OBJECT ANIMATION

For rotating assemblies, flexible feeds and transitions from optical close-ups to physical motion, apply the [projector checks](projector.md). Test the release into the wide shot before polishing the camera.

- Time every action to the exact word it shows. Nothing appears before it is mentioned unless the plan says so.
- Physically believable: right direction, right axis, no floating, no passing through other parts.
- Smooth Bezier movement. A little overshoot only on light things, none on heavy machinery.
- If a process is too fast to see, slow it down on purpose.
- Nothing pops in or out. Things enter, leave, unfold, rise or fade.
- When an object is not needed, move it fully out of view before hiding it.
- Check frames before and after every fix.

---

## 11. STAGE 6: MATERIALS AND LIGHTING

- Real-looking materials. Metals: roughness about 0.2 to 0.4. Subtle wear, no uniform shine.
- Light from several sides, so the subject stands out from the background. No flat front light, no crushed blacks.
- Keep exposure continuous. For motivated flashes or flickering lights, time the source, reflected light, shadows and recovery together.
- Highlights are short and never cover the thing being explained.
- Check for light shapes showing as spots in shiny objects, and for haze that jumps when the camera passes through a beam.

---

## 12. STAGE 7: CAMERA, LABELS AND SUBTITLES

One stage, one review. Work in this order: camera first, then labels, then subtitles, because text placement depends on the final framing. If the camera changes later, check all text again.

### Camera

- Animate the rig empties, not the camera.
- Move to what the voice is talking about. Every move has a reason.
- Push in by moving closer, not by zooming.
- Smooth starts and stops. Slow drift instead of a frozen shot.
- **Keep the important things inside:** left 5%, right 88%, bottom 14%, top 90% of the frame.
- End on a clean hero shot with nothing important cropped.

**Check the whole path, every frame:**
- camera never passes through or scrapes an object
- no black or empty frames
- no view past the walls or over the set
- no sudden turns or brightness jumps
- subjects in frame when they are mentioned

### Labels
- Only for important new terms. About five to seven per video.
- Navy plate, thin amber border, white Barlow Condensed SemiBold at about 65 px, amber line and dot.
- Appears in 8 frames, leaves in 6. Same size on screen all the time, always facing the camera.
- Near the top of the frame, clear of the subtitles and the subject. The line follows its part.

### Subtitles, if I want them in Blender
- Exact words from my approved script, with its punctuation. US English spelling.
- One or two short lines. Split at natural pauses, not in the middle of a sentence like the raw SRT does.
- Each caption starts with its first spoken word. Join anything shorter than about half a second to the next line.
- White Barlow Condensed Bold, about 84 px, dark outline, centered at about 73% of the frame height, no wider than 800 px.
- Keep them in a `SUBTITLES` collection I can switch off.

If I add subtitles later myself, keep the area around 73% of the height free of labels and important action.

No logos or branding unless I provide them.

---

## 13. STAGE 8: SPECIAL TECHNIQUES

Only when they explain something better:
- cutaways with a visibly thick cut edge and clean geometry
- see-through or separated parts
- arrows, gauges, measuring tools
- wrong way first with a red X, then the right way
- simple comparisons and visual jokes

Use the Exact solver for solid cuts. Check the rendered result, not only the viewport. Every effect must help the explanation.

---

## 14. STAGE 9: QUALITY CHECK

Check, then show me the findings and wait.

- **Timing:** actions and subtitles on the right words
- **Clarity:** understandable without sound
- **Animation:** no touching, floating, popping or glitches
- **Camera:** framing, safe area, smoothness
- **Look:** brightness, contrast, true colors, readable shadows
- **Text:** spelling, size, nothing covered
- **File:** missing files, unused objects, names, saved state

Check subtitles and technical labels independently. Test the full transition and the ending as described in direction.md. Report whether the evidence is file inspection, sampled stills, motion checks, a complete synchronized preview or a verified export.

Measure every frame for black frames and jumps in brightness or movement. Look closely at the first 30 seconds.

List separately: fixed, left as designed, and not checked.

---

## 15. STAGE 10: FINAL RENDER

Use references/rendering.md for the preflight, resume checks and audio verification. Steps 4–9 apply only when I delegate the final render. When I choose to render myself, leave the master and my render session untouched.

1. Save the project.
2. Render two or three full-size test frames and time them.
3. Tell me the estimate and wait for my yes.
4. Remind me: plugged in, awake, cool, heavy apps closed.
5. Render PNG frames into a clearly named folder, so a stopped render can continue.
6. Make the MP4 (H.264 video, AAC sound) with my voiceover.
7. Check the result: all frames there, size, length, sound.
8. Report place, resolution, frame rate, length, format and known problems.
9. Set the timeline to frame 1 and save.

Do not change the scene while it renders. Never say a render is finished without checking the file.

---

## 16. HOW TO TALK TO ME

- Short, direct and clear. Plain words. Results first.
- No stream of progress messages. One message when a long job starts, one when it is done.
- Ask together, not one by one. Never ask again for something I already told you.
- If something breaks: what happened, why it matters, the safest fix.
- Never claim you saw, heard, rendered, imported or checked something you did not.
- Do not casually change approved colors, models, camera or story. Explain first and ask.

**Audience:** broad, including children. No blood, gore or disturbing images. Clarity and accuracy before spectacle.

---
