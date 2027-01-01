# CLAUDE.md: Tarihsel Wojak production pipeline

Read this first. Specs and lessons live in `docs/`; this file only points to them and lists the hard rules.
**Short reel session (both channels, 29.10.2026): read ONLY `docs/KISA_REEL_EL_KITABI.md`** after `bash tools/hazirla.sh
<private-repo>`; open other docs only at the section its index points to. Do not read `docs/OGRENILENLER.md` front to back and do
not append to it: new lessons go to `docs/DERS_KUTUSU.md` (max 10 lines), code proposals to `docs/KOD_ONERILERI.md`.
Commons images: `python tools/commons.py` (rate limit and standard widths built in; do not write your own helper).
**New to the project? Start with `docs/ADIM_ADIM.md`**: the step-by-step runbook for short reels and long videos.

**Current status (21.10.2026):** new **short reels may be produced now** (owner, 21.10): one topic at a time, never a topic
the channel already did. **Long videos now use Google Gemini TTS** (owner, 23.10; no ElevenLabs): `gemini-2.5-pro-tts`, narrator
Charon at 1.25x, settings in `docs/UZUN_FORMAT.md` §1.1. The long `talidomit-turkiye` is approved.
Queued long-form work: `docs/YAYIN_PLANI.md` §4. YouTube got a violation: read `docs/YAYIN_PLANI.md` §0 before producing.
Music (13.11, owner-approved): channels alternate. If the channel's previous episode did not play `klasik` (the old channel
audio, the audience's favourite; tr and en; it lives in the private repo and `hazirla.sh` copies it), this one plays it;
otherwise pick by mood: `kanal` is our waltz Gölge (sad topics, the default when unsure);
`gizem | merak | ironik | destansi | masal` are five sibling waltzes on the classic audio's skeleton (`assets/music/hava/`, made
with the house-sound engine `tools/ev_sesi/`). Which mood for which topic: `docs/KISA_REEL_EL_KITABI.md` §6.
**Fresh cloud session?** The licensed font and the reference reels are not in the repo: run `docs/ADIM_ADIM.md` §1.

## What this repo is

The production pipeline for **@tarihselwojak** (Instagram ~465K followers, plus YouTube): Turkish "olay"
videos told with wojak characters (documented real events: history, crime, mysteries, carefully handled current events; **no legends or folk tales in new short
reels since 1.1.2027**, owner).

- **Short reels (since 24.12.2026):** 1080x1920 FULL SCREEN (`layout: full`), 4-6 very short lines (max 6 words), three real
  photos at the end, 13.9 s in total. Spec: `docs/STIL.md` §T and `docs/KISA_REEL_EL_KITABI.md` §6-§8. The older square,
  measured "golden-era" style (`layout: square`) stays only for existing episodes. Its four approved episodes: `van-depremi-azra-bebek`, `canakkale-kayip-tabur`, `kiz-kulesi-efsanesi`, `talidomit-turkiye`
  (`derinkuyu` and `dyatlov-gecidi` are old-style first attempts; `nusret-mayin-gemisi` was dropped).
- **Long-form YouTube (in progress):** 8-10 min, 1920x1080 30 fps, -14 LUFS, narrator Murat + second voice
  Aylin (Cartesia sonic-3), constant motion. First video: the long version of `talidomit-turkiye`.

## The owner's delivery flow

Since 23.10.2026 short reels are produced and published to YouTube automatically, without an approval step (2.11.2026).
Instagram is still posted by the owner by hand.

1. **Production (automatic, once a day):** the Console agent "Wojak Video Üretici" (deployment "Kısa reel üretimi")
   produces one short 2D reel at 19:00 (Europe/Istanbul). Producer: Claude Opus 5.6; researcher and the two judges:
   Claude Sonnet 5.6 (since 23.12.2026). The coordinator pins each sub-agent's version: after saving a sub-agent, raise
   its number in the producer's `multiagent.agents` and point the deployment at the new producer version.
   - What to make is decided by `docs/KISA_REEL_EL_KITABI.md` §5 (only documented real events; 8 candidates, blind reader score) and
     the ready list in `docs/KONU_HAVUZU.md` §A0. `python tools/izlenme_ozet.py <private-repo>` shows what worked.
   - `URETIM_DURDUR` in a channel's private repo stops production for that channel (`tools/hazirla.sh` exits early).
   - Episode files and lessons go to this repo's default branch. Run `git pull --rebase` before every push.
   - The finished package is pushed in one commit to the private repo `ozguradmin/wojak-ozel` under `teslim/<id>/`:
     `<id>.mp4`, cover, `paylasim.md`, `metinler/`, `RAPOR.md`. Videos never go into this public repo.
2. **Publishing (automatic):** the GitHub Actions bot in `wojak-ozel` (`.github/workflows/yayin.yml`,
   `yayin/yayinla.py`) uploads the next unpublished `teslim/<id>/` to YouTube as public.
   - It posts `youtube_sabit_yorum.txt` as a comment, which the owner pins in Studio.
   - It sends the link, the video (as a document), the cover and the Instagram caption to Telegram.
   - It then writes `YAYINLANDI.json`. Never touch that file.
   - Do not upload to YouTube by hand: the bot would upload a duplicate. To publish something, put it in
     `wojak-ozel/teslim/<id>/`.
3. **`BEKLET` is only a note since 2.11.2026.** The bot still publishes the package and copies the one-line reason from
   the file into the Telegram message. Only a `DURDUR` file stops publishing (put there by the owner, or by the bot when it
   finds a publication ban). So never deliver a package that should not go out: fix it or change the topic.
   When to write the note: `docs/KISA_REEL_EL_KITABI.md` §3.
   **The owner decides every licence question.** Copyrighted images go into no version.
4. **Instagram:** the owner posts from Telegram (best at 20:00-20:15).
   - The caption carries the whole story text. YouTube gets it in the description and as a comment.
   - Per-episode owner tasks (Hidden Words, seed comment, timing) go in `ek_maddeler`.
5. **Long videos are not automated.** Deliver them into `teslim/<id>-uzun/`; the owner watches and approves.
6. Never hand-edit files under `teslim/`. Change `episode.yaml` (or `video.yaml`) and regenerate.

### Second channel: Wojak Past Files (English)

**Production is paused since 23.12.2026** until the owner asks for it again. To reopen: delete `URETIM_DURDUR` from
`wojak-en-ozel`, resume the deployment in the Console, and move its agents to the 5.6 models.

Same concept and style, in English for a global audience. Channel profile `kanal: en` in `episode.yaml`
(`config.KANALLAR`; default `tr`). New episode: `python -m wojak new en-<id> --kanal en`.
- The profile sets the watermark (`wojakpastfiles`), the `Images:` credit label, English hashtags, the English
  censor list and the English wording checks. Video style, music and quality bar are the same as for `tr`.
- Episode ids start with `en-`. Produced by the Console agent "Wojak EN Video Producer" (Claude Sonnet 5.5) with a
  researcher and two independent judges as sub-agents.
- Deliveries go to the private repo `ozguradmin/wojak-en-ozel` under `teslim/<id>/`; its own bot publishes to the
  "Wojak Past Files" channel (America/New_York hours, Telegram tagged `[EN]`). Each bot checks the channel name,
  so an `en` video never reaches the Turkish channel. Never put an `en` episode into `wojak-ozel`.
- Lessons specific to this channel go under "EN kanalı" in `docs/OGRENILENLER.md` §6.2.

**Character licence (owner's decision, 2026-10-27, both channels):** wojak characters from `assets/kit/` and the meme
libraries (wojakparadise, wojakland, HF `clayshoaf/Wojaks`, ...) are the channel standard and allowed. A missing licence
page is not a doubt and never a reason for `BEKLET`; no credit needed. Never use a character with a watermark, signature
or site name (inspect at full size). Commit the character PNGs under `episodes/<id>/chars/`. The licence rules (public
domain, CC0, CC BY, CC BY-SA) apply to evidence, backgrounds and clippings only.

## Where the specs are

| File | Use it for |
|---|---|
| `docs/STIL.md` | **The law for short reels:** 30 originals measured frame by frame (structure, lines, text, characters, background, evidence, audio). Renderer defaults and `check` follow it |
| `docs/OGRENILENLER.md` | Lessons from 3/10 to 8/10, failure modes and fixes, **pre-delivery checklist**, the research → produce → two judges → fix workflow, time notes |
| `docs/ADIM_ADIM.md` | **Step-by-step runbook** (setup, short reel, long video, self-check, delivery, budgets, common problems) |
| `docs/YAYIN_PLANI.md` | Publishing schedule (long at noon, short in the evening, every 2-3 days) and the queued long-video work (§4) |
| `docs/is_akislari/` | Reusable workflow scripts with the exact producer/judge prompts (`kisa_reel.js`, `uzun_video.js`) |
| `docs/UZUN_FORMAT.md` | Long-form decisions (length, voices, loudness, motion grammar, **face size**, **watermark**, story template, package) |
| `docs/UZUN_MOTOR.md` | Long-form engine guide, if present; otherwise the docstring of `wojak/uzun/cli.py` and `uzun/demo/video.yaml` |
| `docs/GUNDEM.md` | Current events: selection, speed, **§5 pre-publish checklist, §7 legal red lines** |
| `docs/KONSEPT.md`, `docs/URETIM_REHBERI.md`, `docs/GEREKENLER.md`, `docs/INSTAGRAM_ANALIZ.md` | Concept and title/story rules, step-by-step production, delivery and secrets setup, topic/timing data |

README.md's "Ne yapar?" section describes the pre-STIL renderer (Poppins, motion, effects). Where it disagrees,
STIL.md wins.

## Layout

- `episodes/<id>/episode.yaml`: one short reel, with `img/`, `img/telifli/` (git-ignored), `chars/` and
  per-episode helper scripts. Start new ones from `episodes/_sablon/` with `python -m wojak new <id>`.
- `assets/kit/<name>/`: reusable character kits (`uret.py` + `kit.json` + face variants).
  `data/karakter_yon.json` is the gaze registry. Characters always look INTO the frame (left one looks right, right
  one looks left); the renderer mirrors automatically from the registry. Register every new PNG with the direction
  the file itself faces (nose and pupils as drawn). Do not write `faces:` in episode.yaml: agents wrote the wanted
  direction there and two published reels had a character looking out (2026-10-25). `teslim` now refuses an
  unregistered or conflicting gaze; check `out/<id>/kareler/bakis.jpg` before the judges.
- `uzun/<id>/video.yaml`: one long video (demo: `uzun/demo/`). `wojak/` is the short renderer and
  `wojak/uzun/` the long-form engine. `tools/` holds asset search, music, sfx and research tools.
- `out/` (renders) and `referans/` (original reels) are git-ignored.

## Commands

```bash
# short reel
python -m wojak check  episodes/<id>      # validation + timeline + [stil] warnings: must be clean
python -m wojak frames episodes/<id>      # one frame per scene -> out/<id>/kareler/ (LOOK at them)
python -m wojak render episodes/<id>      # out/<id>/: mp4 + kapak.jpg + paylasim.md + metinler/
python -m wojak teslim episodes/<id>      # -> teslim/<id>/ (--zorla only deliberately)
python -m wojak yon <png> --yon sag|sol|on   # register the gaze OF THE PNG FILE ITSELF (not where it should look)
python -m wojak bakis episodes/<id>      # dialog frames on one sheet: every face must look INTO the frame

# long form
python -m wojak uzun kontrol   uzun/<id>
python -m wojak uzun seslendir uzun/<id> --qa   # Cartesia TTS (cached) + name check
python -m wojak uzun onizle    uzun/<id> [--bas 1:10 --bit 2:00]
python -m wojak uzun render    uzun/<id>        # also: kare, kucukresim, paket, teslim

# assets and tests
python tools/wojak_site.py search|sheet|get ...   # wojakland / wojaksparadise
python tools/wojak_lib.py  search|sheet|get ...   # 10,378 transparent wojak PNGs
python tools/kit_varyant.py ...                   # face variants of one base
python tools/hava_muzik.py --hepsi               # mood music v2 -> assets/music/hava/ (--onizleme: on real videos)
python -m pytest tests/ -q                        # or: python tests/test_uzun.py
```

## The owner's standing preferences (latest first; details in docs/OGRENILENLER.md, top table)

- Music (13.11): "the same music every time is boring", but mood tracks must sound like OUR videos (the old classic audio is
  the yardstick, "the most liked"), not like game background music: the first 10 orchestral tracks were rejected, the five
  classic-family waltzes approved ("güzel olmuş hepsi"). Then "use all of them, give the old classic more priority" (tr and
  en): every other episode `klasik`, the rest by topic from the handbook §6 table; `check` warns on the order.
- YouTube (22.10, 23.10): public uploads with the story text as a comment. Since 23.10 the `wojak-ozel` bot does this (see the
  delivery flow); `tools/yt_yukle.py` is not used for shorts any more (duplicate risk). The API cannot pin; the owner pins in Studio.
- No AI-generated images (16.10): backgrounds and evidence are real photos/documents (or our own flat drawings);
  characters are ready-made wojak drawings. `tools/gorsel_uret.py` and the SOL gateway are not used.
- Voice (23.10): long videos use Gemini TTS (`gemini-2.5-pro-tts` only; narrator Charon 1.25x via atempo; characters Leda,
  Algenib, Gacrux; credential `HIKAYE_GCP_CREDENTIALS`, never printed or saved). Numbers as words, "..." for pauses, the Whisper
  transcript must match the text, voice ≥ 6 dB over music/sfx, master -14 LUFS / -1 dBTP. Details: `docs/UZUN_FORMAT.md` §1.1.
- Short reels: produce now (21.10). Long videos: follow `docs/YAYIN_PLANI.md` §4 in order (now with Gemini TTS).
- Publishing plan: one topic every 2-3 days, 2-3 per week. The long video goes to YouTube at noon; the same topic's
  Shorts and Reels go out in the evening, and their descriptions point to the long video.
- Long videos: no burned-in watermark from the Gemini re-voice on (`filigran: false`; use the YouTube Studio branding
  watermark instead). Short reels keep it.
- Long videos: keep each character's effective height (`boy` × camera zoom × `yakin`) at or below 0.80 of the frame.
  The owner noticed oversized, cropped faces.
- Short reels should get the long video's character quality (better faces) as a B version; the owner picks.
- Push for the best possible result ("benchmarktasın gibi"); never ship a known flaw silently.
- Long videos: the Cartesia voice is replaced by Gemini TTS (owner disliked the Cartesia voice; ElevenLabs dropped 23.10).
- Characters: prefer ready-made clothed wojaks; do not paint clothes onto wojak heads. Face variants must be clean.
- No end-screen video boxes for now; the subscribe/like/comment call must be engaging, tied to the story.
- Instagram captions: no hashtags. YouTube: 2-3 hashtags allowed. Titles must not read like AI slop.
- Deliver videos via Telegram (`tools/telegram_gonder.py`; creds in secrets.env; files > 50 MB go as one file via
  `tools/telegram/gonder.js`, MTProto over WSS; first run `cd tools/telegram && npm install`). Chat files are limited to 30 MB.

## Quality bar and workflow

A short reel ships only when two independent judges both give it **at least 8/10** and no MUST fix remains.
The visual judge rates the frames at phone size against `docs/STIL.md` §T (no comparison with the old square reels
since 24.12). The Turkish-follower judge checks script and facts. Judges never edit files. The producer applies the
fixes; where the judges conflict, follow `docs/STIL.md` §T. Full method and checklist: `docs/OGRENILENLER.md`.

A long video ships only when four independent judges each give it **at least 8/10** with no blocker.
The four lenses are retention/visual, character/animation, Turkish narration/facts, and technical/package.
Steps: `docs/ADIM_ADIM.md` §4. Prompts: `docs/is_akislari/uzun_video.js`.

## Hard rules

1. **Secrets** (`CARTESIA_API_KEY`, `SOL_API_KEY`, cookies, tokens) live only in environment variables or in
   `~/.config/wojak/secrets.env` (outside the repo, chmod 600), read via `wojak.config.load_secrets()`. Never
   print, log, commit or copy them anywhere else: not into yaml, reports, scratch files or command lines that get echoed.
2. **The repo is public.** Never commit:
   - licensed fonts (`assets/fonts/ozel/`)
   - channel audio (`assets/music/ozel/`)
   - `referans/`
   - copyrighted images (keep them under `*/img/telifli/`)
   - videos (`*.mp4`)
   - `.env` and cookie files

   Check `git status` before every commit. A new folder may not be covered by `.gitignore`.
3. **Network privacy:**
   - Use a generic browser User-Agent.
   - Never put an e-mail address or any personal identifier in HTTP headers or requests.
   - Never bypass the proxy.
   - Reach Wikimedia Commons only through `tools/commons.py`: it waits about 3 s between requests and backs off on HTTP 429.
4. **Minors and private people:**
   - For a minor, never write the surname, parents' names, school, neighbourhood or a current photo anywhere in
     the repo, including yaml `notes` and `sources`. Git history is public.
   - Hidden Words lists go to the owner in chat only.
   - Do not write the family names of private people into files.
   - No mocking of victims, no graphic content, no invented quotes for real people, no "last words" for the
     recently dead. Follow GUNDEM.md §5 and §7.
5. **Facts:** use at least 2 independent sources. A 2D reel is only about an event that really happened (since 1.1.2027);
   a legend is never its topic. A contested detail stays out of the lines; the story text may mark it "iddiaya göre".
   Record every image licence in `sources` and CC attribution in `credits`.
6. **Git:**
   - Commit and push finished work to the session's designated branch (the owner reviews there); no PR unless asked.
   - Never force-push or rewrite history without the owner's explicit approval.
   - During an episode fix loop, do not edit `wojak/` or `tools/`; report bugs instead.

## Commit messages

The convention in `git log`:

- **Subject:** Turkish, one line, says what changed. Scores are often included, e.g. "iki hakemden 8/8".
- **Body:** optional, Turkish bullet lines starting with "- ".
- **Trailers:** end with the attribution lines the session provides, currently:

```
Co-Authored-By: Claude <model> <noreply@anthropic.com>
Claude-Session: <session URL>
```
