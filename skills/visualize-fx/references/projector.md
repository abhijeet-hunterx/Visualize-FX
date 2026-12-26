# Film projector | From a drawing to a moving picture

Use these checks where they fit the project. Derive timings from the current take. The example assumes a vertical garage explainer.

## Plan the reveal

Start with a prediction the viewer can test. Draw twelve poses, wrap the strip inside a drum and show the gallop. Ask how to show a longer movie. Show continuous film blurring, intermittent feed holding one image, the remaining smear during advance, then the shutter removing it. Give each failure a readable beat before introducing the part that fixes it.

Build the visual board at the delivery aspect ratio. Include the halfway view of each major move, the working mechanism and the first and last images side by side. Mark which object carries attention, where each prop parks and which details need real geometry at the closest crop. Replace provisional durations with the recorded cues. Preserve locked words and any agreed silent tail.

## Stage a continuous workbench shot

- Reuse the same drawing, orientation and baseline across the paper, drum, film and screen. Center each pose horizontally within its own panel using visible bounds. Keep a shared ground line so the body can rise and fall. Reveal ink at final size with a stroke or opacity change. Test the fade in the intended renderer.
- Keep the bench and tool wall fixed. Ease the old device aside while the incoming base slides into view. Let both share the frame briefly. Check the midpoint for empty bench, collisions and parts entering without support.
- Plan the eye path, aim and focus together. Clear the drum rim before descending. Start the pullback early enough to establish the wide view before the next cue. Follow a physical connection into each close-up. Retract covers on supported paths and restore them for the working reveal.
- Check every camera join for a one-frame jump, a sudden turn, a speed change or a focus snap. Inspect the entire path when a viewer flags one cut. Smooth the camera independently of deliberate stepped motion in the mechanism.

## Keep the mechanism coherent

1. Identify the driver, follower, pivots and contact points. Derive related motion from one time or angle curve. For a four-slot Geneva movement, one engagement turns the follower 90 degrees. Hold it still while disengaged. A 16-tooth sprocket on that shaft advances four perforations per quarter turn. Confirm the film format before calling this one frame.
2. Trace the strip from the supply roll through guides, gate and intermittent sprocket to take-up. Keep both ends attached throughout assembly and movement. Use slack loops where continuous reel travel meets intermittent feed. Check tangency, wrap direction and clearance. Derive reel speed from film speed and wound radius. Account for radius changes if visible.
3. Phase the shutter so it covers the gate during film travel and uncovers it during the hold. At normal projection speed a camera can sample the same phase repeatedly. Slow the demonstration for clarity, then show the moving picture at playback speed.
4. Separate physical rotation from what the viewer perceives through a slit. Keep the drum turning. For a stylized close-up, sample successive drawings at their registered position using the actual strip. Label this as a visual approximation in project notes. Check the pose order against rotation direction.
5. Before the camera pulls back, ease the strip into the drum's motion. Match angular position and velocity. Once attached, keep the relative transform fixed. Track a rim mark and a paper seam across consecutive frames. Watch for apparent reversal, a stationary crown or a second horse left behind.

## Close the loop

Show the assembled machine switch on. Anchor the beam to the lens and screen and keep the gallop playing as the camera follows it. Let the projected image lead into the moving pencil. Fill the frame with the opening composition. Removing the closing line can still leave room for this visual payoff.

Check the entire approach and replay the join twice with audio when a preview is authorized. Compare pose, motion direction, speed, exposure, crop and focus. A matching still can hide a frozen approach. Refresh any packed opening imagery after changing the opening. Keep the voice track intact and extend the scene and audio export together for an approved silent tail.

## Check a revision

Start from the named saved file. For a suspected accidental edit compare affected curves, handles, interpolation, timing offsets and parent transforms with the known good version. Keep unrelated changes. Preserve a render hold until the user explicitly resumes it.

For two objects that should stay rigidly attached, run the optional checker on a saved copy. Substitute the real names and the exact interval after engagement.

    blender -b "project.blend" --disable-autoexec --python-exit-code 1 -P scripts/check_coupling.py -- "Drum" "Paper band" 261 311

The check compares evaluated transforms at each whole frame. It cannot establish that either part moves, that the initial alignment is correct or that the shot reads well. Check those separately. Exclude intentional slip, optical sampling and independent bearings. Record which frames were measured, which were viewed and any untested playback.
