# Generated media: images, clips, voices, characters

Read this when a beat needs something code can't draw: a photoreal shot, a character, a voice, a 3D object.

## When to use it

Generated media are inserts on the code timeline, not the backbone. Good uses:
- A shot that sets the scene (a room, a city, a macro close-up).
- A "found" image inside a fake app: a photo in a post, a CCTV still, a product shot.
- A character or face that appears across several beats.
- A surreal moment code can't draw (a melt, a crowd, a raid).

Add grain, timestamps, frames and captions in code over the top. That makes stills look like footage and keeps the look consistent.

## Images (ElevenLabs flows, or any image tool)

- **Estimate first.** Generation tools usually have an estimate-only mode. Make one image at a time and say what it cost.
- **Model choice:** a model built to keep a character consistent (for example Google Nano Banana Pro, `gemini-3-pro-image` on ElevenLabs) for faces from photos; a text-strong model (GPT Image) for anything with words in it.
- **Placement goes in the prompt.** Say where the figure stands ("in the right third, empty space on the left for captions"), their pose ("arms extended, handing it over") and the aspect ratio. Without it you get a centred, front-facing figure.
- **One style reference keeps a series consistent.** Make the first image, then pass it as a second reference to every later one: "copy only its drawing style, not the face".
- **Brand colours:** give hex values in the prompt. Expect one-colour styles to recolour hair and skin.

## Characters from photos

- **Consent first.** Using a real person's face needs their OK. Say so before uploading, and keep the result private until they've agreed.
- **Remove anyone else** from the photo before uploading, especially children. Crop, or cover them with flat blocks and tell the model to ignore the blocks.
- **The best reference** is one sharp, front-facing, evenly lit photo. A blurry or low-angle photo gives a generic face. Two or three angles help more than one.
- Store the person's original photos outside the project; keep only the generated images and a README.

## Video clips

- Check which video models the account can run before planning around them. Many plans have none.
- Use clips for short surreal moments (2 to 5 s). Long AI clips drift and are expensive.
- Start or end a clip on a still you generated, so it matches the shots around it.

## Voices

- Pick an existing voice, design one from a description, or clone a real person's voice (only with their OK).
- Ask for word timestamps and time the picture to them (Phase 4 of SKILL.md). If the tool doesn't return them, transcribe the audio with Whisper.
- Generate one line per call so each can be re-timed or redone alone. Free plans cap generations per minute: work in batches, and never retry a failed call blindly (a retry can charge twice).
- Several characters: use a dialogue or multi-voice mode if available, so lines can overlap naturally.
- Spell acronyms and names phonetically in the spoken text.

## Sound effects and music

- AI sound effects carry a noise floor. Don't boost quiet ones; regenerate, or synthesise clean UI sounds in code.
- Music generation may need a paid plan. Check before planning around it.

## Bookkeeping

For every generated asset, note in the version README: the tool and model, the prompt, the references used, the cost, and whose likeness it uses.
