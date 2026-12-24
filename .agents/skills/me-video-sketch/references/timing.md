# Timing and sound numbers

Starting points, not laws. The person watching has the final say; use these to catch the agent's usual mistake of rushing.

## Reading and holding

| What | Hold for at least |
|---|---|
| A caption or on-screen line of 6 to 9 words | 2.5 to 3.5 s |
| A longer line | about 0.35 s per word, plus 1 s |
| A new screen or scene, before anything happens | 1 to 1.5 s, so the eye can find its way |
| A beat whose meaning is visual (a switch, a reveal) | 2 s after it lands |
| The end of a segment, before a cut | 1.2 to 1.8 s |
| Silence before a punchline | 0.6 to 1.5 s |
| Silence after a punchline, before moving on | 1 to 2.6 s |

- Only one thing should demand reading at a time. Two captions at once means neither is read.
- A step-by-step story needs each step on screen for at least 4 to 5 seconds.
- Fast cuts read as energy only once the viewer knows the pattern.

## Motion

- Stagger entrances of a group about 120 ms apart.
- Land an impact (a stamp, a slam, a counter tick) on a spoken word, with a quiet sound.
- Ease in and out; spring for things that "arrive". Linear motion reads as mechanical, which is only right for machines.
- A slow push-in (2 to 5 % scale over a beat) adds life to an otherwise static screen.

## Length

- These sketches run 30 to 120 seconds. Under 60 is easier to share.
- Cut anything that doesn't set up or pay off the break.

## Sound levels

| Layer | Level |
|---|---|
| Voice | the reference; everything sits under it |
| UI sounds (clicks, ticks, pops) | -8 to -14 dB relative to the voice |
| Built-in effects (whoosh, impact) | -10 to -18 dB |
| Music under voice | -16 to -22 dB |
| Final master | about -16 LUFS integrated, true peak -1.5 dB |

One ffmpeg pass for the master: `loudnorm=I=-16:TP=-1.5:LRA=11`.

If one loud hit (an impact, a sting) already sits at the peak ceiling, loudnorm in linear mode can't raise the rest and stops short (around -20 LUFS). Put a limiter in front so the hit is tamed and the mix can come up: `alimiter=limit=0.8,loudnorm=I=-16:TP=-1.5:LRA=11`. Check the result with `ebur128=peak=true`.

## Sources

Distilled from the opencode / Anomaly videos (Kit Langton, Dec 2026), the `psychopomp` repo's STORY.md and motion skill, and the `fframes` audio reference.
