# Reel Generation Skill Lite 3.5

Maintained by Ayush Maurya. This edition uses the bundled Python illustration
renderers. Blender, its vendor skills and texture library are excluded.

## Start

Install the skill folder in your Codex skills directory. Run commands from
the skill folder, keeping project files in a separate working directory.

    python3 scripts/reel.py doctor
    python3 scripts/reel.py lint work/reel.json
    python3 scripts/reel.py sheet work/reel.json
    python3 scripts/reel.py stills work/reel.json 0.5,4,8
    python3 scripts/reel.py render work/reel.json output/final.mp4
    python3 scripts/reel.py check work/reel.json output/final.mp4

Doctor reports dependencies. Follow its guidance to set up the environment.
Mythology and horror are the implemented visual worlds. Other genres can use
an appropriate style within those worlds. New plans require story notes and
an approved style lock. Use `--legacy` for older plans as described in SKILL.md.
Examples are schema references and should not be copied as stories.

## Review and archive

Inspect the preview and final video, including motion, captions and audio.
Rendering creates an art manifest beside the MP4. Build a fresh review packet

    python3 qa/fresh_qa_runner.py output/final.mp4 --spec work/reel.json --out qa/review

A separate reviewer completes the response template as
`qa/review/review-response.json`. Once the user accepts the video and the
review passes, archive it

    python3 scripts/reel.py archive work/reel.json --title "Reel title" --review-packet qa/review --review-response qa/review/review-response.json

Use `series init` for approved series and `history` to inspect prior reels.
Watermarks are opt-in through the plan's watermark field.

## Limits and rights

Caption alignment is estimated and needs review. External voice services
and independent reviewers need their own setup. No views are guaranteed.
Original credits and terms are in THIRD_PARTY_NOTICE.txt. Font terms are in
scripts/fonts/OFL.txt. The revision is credited to Ayush Maurya. Review the
original terms before publishing or redistributing the package on GitHub.
