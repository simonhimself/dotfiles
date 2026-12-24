---
name: me-video-sketch
description: Make a short video with a story, joke or twist (a comedy sketch, skit, ad, teaser, explainer with a payoff) with a coding agent, from idea to rendered MP4. Covers finding an idea that works when ugly, a beat sheet with tension and release, voice-first timing, building it in code (Remotion or similar), checking it with stills, sound, and saving versions. Use whenever the user wants a video, sketch, skit, short, ad, teaser or "something like the opencode videos", even if they don't say "sketch". Not for pure product animations or UI loops with no story (a looping hero, a feature demo); use it when there's a setup and a payoff.
---

# Video sketches with an agent

A good AI-made sketch is a good idea, timed by a person, built by an agent. The agent is fast at building and bad at two things: having the idea, and sensing time. This workflow puts the person in charge of those two and lets the agent do the rest.

Most of these videos are not text-to-video. They are scripted scenes rendered from code (fake apps, messages, logs, captions), voiced with synthetic speech, with the odd AI image, AI clip or 3D shot as an insert. Build the backbone in code; add generated media only where a beat needs it.

Work through the phases in order. Each ends with a gate: don't start the next until it passes. Skipping the early gates is how you end up polishing a video nobody can follow.

## Phase 1: The idea (gate: the ugly test)

An idea is not "a cool video about X". It is a premise with a built-in escalation, in one sentence:
- "An agent takes 'tear down the walls between teams' literally."
- "The founder dies and his automations keep running the company for months."
- "A bot-blocker logs the same bot 40,000 times and blocks nothing."

**The ugly test:** would it be funny or surprising as grey boxes, plain text and a robot voice? If not, no amount of polish will save it. Write the idea as 5 to 8 plain sentences with no visuals and read it cold. If it only works with the visuals, it isn't working yet.

How to get there:
- Brainstorm with the user. Generate lots of premises fast, then expect most to be nonsense. The job is to take a broken joke and turn it into a real one ("judo" it): find the true observation hiding inside, and push that further.
- Good premises come from something true about the product or the audience's life, taken literally or taken too far.
- The user picks. Offer 5 to 10 one-liners, not one polished pitch. Don't move on until the user is excited about one.

## Phase 2: The beat sheet (gate: the tension graph has a break)

Write the story as beats, each with a time, what's on screen, what's said, and what the viewer should feel. Use `assets/beat-sheet.md` as the template; keep timing as data, because it will change a lot.

The shape that works (all of Kit Langton's opencode videos follow it):
1. **Mundane opening.** Something ordinary and believable: a meeting, a desktop, a product page. Establish the normal.
2. **The premise lands.** One literal-minded instruction or event.
3. **Escalation in steps.** A pattern: each step a bit bigger than the last, at a steady rhythm. This is the "vector through time".
4. **The break.** A sharp discontinuity that the pattern set up but the viewer didn't predict. Dark, absurd or tender.
5. **Hard stop.** End card. Optionally a short tag scene after it.

Tension needs calm first. A surprise only lands against something steady and consistent, so resist making every beat loud. Sketch the tension as a line: long flat or rising stretches, then a sharp jump. If the graph is a smooth ramp with no break, the video has no punchline. See `references/story.md` for more.

Write the punchline beat first, then build backwards to set it up.

## Phase 3: The animatic (gate: a person follows it)

Build the ugliest playable version first: placeholder boxes, plain text, a temp voice (or captions), real timings. Then have the user watch it at speed.

This is the cheapest point to find out the idea doesn't read. If they can't say what happened, fix the story, not the visuals.

## Phase 4: Voice first

If the video has narration or dialogue, generate it before animating, and time the picture to the words, not the other way round.
- Get word timestamps and attach each visual beat to a spoken word, not a guessed second. The ElevenLabs API returns them (the `with-timestamps` endpoints); its MCP speech tool doesn't, so transcribe the generated audio with Whisper (`word_timestamps=True`) instead.
- Then re-voicing a line re-times the film automatically.
- Spell acronyms and odd names phonetically in the spoken text.
- Strip AI writing tells from the script: no "delve", no rule-of-three lists, no "it's not X, it's Y".

## Phase 5: Build in code

- **Renderer:** Remotion is the default (fake interfaces are just HTML and CSS). Load the `remotion` skill or docs if they're available. fframes or psychopomp are alternatives.
- **Determinism:** every frame is a pure function of the frame number. Seeded randomness, no `Math.random`, no timers.
- **Timing as data:** one typed table of beat start times and durations at the top of the scene, so a person can re-time it without reading the animation code.
- **On-screen text carries the jokes.** Messages, log lines and notifications are writing; give them the same care as the script.
- **Polish comes from the camera, not more stuff.** Push-ins, depth (blur behind, foreground parallax), light and density. A locked-off flat screen reads as a wireframe.
- **Use the user's brand** if there is one. Its tokens give a finished look faster than any generic dark theme.
- **Generated inserts** (AI image, AI clip, 3D) only where a beat needs something code can't draw. See `references/generated-media.md`.

## Phase 6: Check it without eyes (gate: the 3-second test)

The agent can't watch video, so check through stills:
1. Render a still at every beat, plus a contact sheet of all of them.
2. **The 3-second test:** for each beat, write one sentence of what a stranger would conclude from that frame alone. Compare it with what the beat sheet says they should feel. Wrong or vague means the design is wrong, not the viewer.
3. **The timing audit:** check every line and caption against the reading-time rules in `references/timing.md`. AI's sense of time is broken: it rushes reveals and drags setups. Flag every beat shorter than the rules allow.
4. For a loop, compare frame 0 with the last frame.
5. **Check the sound by measuring it.** The agent can't hear, but it can measure:
   - Transcribe the final mix back (Whisper) and compare it with the script: every line present, nothing garbled, nothing left over from earlier takes.
   - Run `silencedetect` (about -60 dB) on the gaps that should be silent, and render a spectrogram (`showspectrumpic`). A continuous band across the whole film is hiss.
   - Measure loudness and true peak (`ebur128=peak=true`) against the targets in `references/timing.md`.

Subtle ideas (something *not* happening, a switch of who's in control) need a visible label or narration. If a beat's meaning lives in a small detail, assume nobody sees it.

## Phase 7: The person watches (gate: they laugh or lean in)

Motion, pacing, comic timing and sound can only be judged by a person watching at full speed. Hand it over with:
- The MP4 or a live preview link.
- What you checked (stills, 3-second test) and what you could not (motion feel, sound).
- Specific questions: "Does the pause before the reveal feel long enough?"

Then take their notes as timing changes: "longer here", "cut that", "hold on the face". Lengthen and shorten beats in the timing table. Expect many passes. Each pass fixes what the last one exposed.

## Phase 8: Sound

- **Voice** on top. **Effects** on actions, landing on the frame of impact; whooshes start about 150 ms before the movement peaks.
- **Silence is a tool.** Leave 0.6 to 2.6 seconds of near-silence around punchlines.
- **Music** under voice, well below it.
- Master the final mix to about -16 LUFS. Levels are in `references/timing.md`.
- AI sound effects have a noise floor; boosting quiet ones adds hiss. For clean UI sounds, synthesise them in code. Avoid bells and chimes for anything meant to sound techy: they read as a casino.

## Phase 9: Save it as a version

When the user signs a cut off, freeze it: a git tag on the code, and a folder with the MP4, 2 to 4 stills and a README (what it is, date, tag, how to re-render, the feedback it got). Never overwrite an earlier version; a change is a new version. If the project has its own versioning rules (often in `AGENTS.md`), follow those instead.

## Rules that always apply

- **Real people.** Using someone's face, voice or name needs their OK, before anything leaves the user's machine. Mention this when it comes up.
- **Made-up facts.** Fake customers, numbers and quotes are marked as samples. Use fictional sites (`*.example`) and fictional people.
- **Spending.** Image, video, voice and music generation cost credits. Estimate first, make one at a time, and say what each cost.
- **Publishing.** Nothing gets posted, uploaded or shared without the user saying so.
- **Report honestly.** Say what you verified (stills, lint, render) and what only a person can judge (motion, timing, sound).
