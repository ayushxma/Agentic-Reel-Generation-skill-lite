# Art quality workflow

Read the approved brief, style lock and scene timing. Use the built-in
illustration primitives in chitra.py, chhaya.py, drishya.py and parts.py.
Select a clear silhouette, foreground and background separation, a consistent
palette and readable lighting. Create scene-specific poses and props where
needed. Reserve space for captions and check the frame at phone size.

Run `reel.py sheet PLAN` and inspect the resulting contact sheet. Use
`reel.py stills PLAN 0.5,4,8` for key moments. Revise weak compositions,
flat lighting, repeated staging or unclear action before the full render.

After rendering, review the actual video and sampled frames using
`references/art-review-rubric.md`. Record timestamped evidence and return
weak shots for revision. The independent reviewer must have access to the
video to assess motion. Mark unavailable inspection as needing human review.

The renderer writes an art-manifest sidecar after successful video QA.
For additional material, declare source and license in the plan's
`art_assets` field or each scene's `art_assets` field. Confirm rights separately.
