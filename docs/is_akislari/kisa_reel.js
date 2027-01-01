// KISA REEL İŞ AKIŞI ŞABLONU (14 sn, 1080x1920). Kullanım ve parametreler: docs/is_akislari/README.md
// Dört onaylı kısa (van-depremi, çanakkale, kız kulesi, talidomit) bu akışla 8/8'e çıktı. İstemler bilerek
// İngilizce: alt ajanlar İngilizce talimatı daha tutarlı uyguluyor; üretilen Türkçe metinler (replik, başlık,
// hikâye) Türkçe yazılır. Konuya özel her şey args.konu'dadır; burada konu bilgisi yok.
//
// args: {
//   id:     'bolum-id'                      (episodes/<id>, python -m wojak new <id> ile açılır)
//   konu:   'TOPIC: ...'                    (iddia, kişiler, yıl, yer, neden şimdi; viral kaynak varsa ekran görüntüsü yolu)
//   refs:   'C2kkZ8BsngB, C4V3eMFM6lF, ...' (referans/ içindeki en yakın orijinaller; 3-5 tane)
//   sp:     '<scratchpad>/uretim/<id>'      (araştırma, hakem çıktıları; repoya girmez)
//   max_tur: 2                              (hakem turu üst sınırı)
//   ozel:   ''                              (isteğe bağlı: sahibin bu bölüm için notları, tasarım önerisi)
// }

export const meta = {
  name: 'kisa-reel',
  description: 'Short reel: fact-check + asset hunt, produce, two-lens judging (visual + Turkish follower), fix until both >= 8',
  phases: [
    { title: 'Research', detail: 'fact-check the story; hunt evidence images, background and characters' },
    { title: 'Produce', detail: 'one producer builds the episode' },
    { title: 'Judge', detail: 'visual-fidelity judge + Turkish-follower/script/facts judge' },
    { title: 'Fix', detail: 'apply fixes, re-render, teslim' },
  ],
}

const A = args || {}
if (!A.id || !A.konu || !A.sp) throw new Error('args.id, args.konu ve args.sp gerekli (docs/is_akislari/README.md)')
const ID = A.id
const D = A.sp
const REFS = A.refs || 'C2kkZ8BsngB, C4V3eMFM6lF, C2FriLUM2DR, C12OZjesdVM, C3DeLN1sU7O'
const MAX = A.max_tur || 2   // 23.12: hakem puanı izlenmeyle ilişkisiz; en çok 2 tur

const CONTEXT = `Context: we produce 14 s reels for the Instagram account @tarihselwojak (~465K followers; YouTube Shorts copy).
FORMAT SINCE 24 DEC 2026: every new episode is FULL SCREEN with VERY SHORT LINES (layout: full). THE spec is docs/STIL.md §T plus
docs/KISA_REEL_EL_KITABI.md §6-§8; the older square-format measurements (STIL §0-§15) apply only where §T does not change them. Older
episodes in teslim/ show how faces, licences and sources are handled, but their layout, line length and timing are out of date.
Repo: /home/user/wojak. Read CLAUDE.md, docs/STIL.md §T, docs/KISA_REEL_EL_KITABI.md fully, docs/OGRENILENLER.md (owner table, §3
failure modes), docs/GUNDEM.md §5 and §7, docs/URETIM_REHBERI.md.
Originals (720x1280 mp4): /home/user/wojak/referans/<code>.mp4; topics in data/instagram_reels.csv.
Renderer facts (layout: full): it places head, text and evidence itself; the head top is always at y=750, the text sits right above it;
never write height, text_y or text_size. frames also writes serit_telefon.jpg, our frames under an approximate Shorts interface.
episode.yaml extra fields: cover_scene (1-based scene for kapak.jpg) + cover_at (0-1); telif_notu (owner-facing licence note for
img/telifli/ images); ek_maddeler (extra owner checklist lines); uzun_video (YouTube link of the long version, when it exists).
Copyrighted evidence (news agency/newspaper/TV/YouTube/artwork) goes in episodes/<id>/img/telifli/ (git-ignored; the owner decides the
licence); prefer free images when equally strong.
Owner's standing rules: ONLY DOCUMENTED REAL EVENTS (1 Jan 2027: known year and place, at least two independent sources say it happened;
no legends, folk tales or rumours as topics); no AI-generated images (real photos/documents or our own flat drawings; ready-made wojaks); ready-made clothed wojaks only (never paint clothes onto heads); clean face variants; Instagram caption has
no hashtags (pack.py handles it); titles must not read like AI slop (no hype adjectives, no emoji, no "ŞOK"; curiosity gap + one
concrete detail).
Privacy/network: never put any e-mail address or personal identifier in HTTP headers or requests (generic browser User-Agent);
never bypass the network proxy; Wikimedia/Commons rate-limits (HTTP 429): pace requests >= 10 s apart. Minors: never write a minor's
surname, parents' names, school or neighbourhood anywhere in the repo. Do not git commit/push.`

const TOPIC = A.konu + (A.ozel ? `\n\nOWNER NOTES FOR THIS EPISODE (they outrank the judges):\n${A.ozel}` : '')

const FACTS = `${CONTEXT}

${TOPIC}

You are a meticulous Turkish/English fact-checker. Work in ${D}/arastirma/olgular/. Do NOT edit project files.
FIRST decide whether the event really happened as told: year, place, and the exact moment and final twist of the story, each in at least
2 independent sources. If the core or the twist is a legend, a rumour or rests on one source, say so in the first line and stop.
Verify, with at least 2 independent sources per fact (prefer academic papers, books, official records, reputable Turkish and
international press; note which sources merely repeat the same original), and record exact URLs:
1. Every person: who (dates, title, institution), what exactly they did, when, where; any photo and its licence.
2. Every number, date and place the story will use (ranges where sources disagree).
3. The viral claim sentence by sentence (if the topic comes from a viral post): what is documented, what is exaggerated, what is
   unsupported. Search for debunks (teyit.org, doğrulukpayı, malumatfurus, academic critiques).
4. Safe phrasing for every contested point ("iddiaya göre", "kaynaklar ayrışıyor"); contested details stay out of the dialogue.
5. Dramatization limits: who may plausibly say what, in which setting and year, without inventing facts or putting invented quotes
   into real people's mouths; respect toward victims (no mockery, no gore, no identifying photos of private children).
Write ${D}/arastirma/olgular.md and return the same content: short verdict, fact table (fact, confidence, sources), source genealogy,
contested points + safe phrasing, dramatization limits, and a 150-250-word Turkish story-text draft following KONSEPT §5
(encyclopedic first sentence with year and place, chronological, second-to-last paragraph "Kaynak: ...; ...", ends with a question).`

const ASSETS = `${CONTEXT}

${TOPIC}

You are the asset hunter for this episode. Work in ${D}/arastirma/gorseller/ (downloads, contact sheets). Do NOT edit project files.
LOOK at every candidate image you consider (open it; build contact sheets).
Find and download candidates (record source page URL, author, licence for each):
A. EVIDENCE (3 images used at the very END, full screen): proof that this really happened. The strongest one comes FIRST: the event's own
   period photo, newspaper page or document if a free one exists and reads on a phone, otherwise a tight, close view of the object or
   place of the story as it is today; then the place; then another detail or angle. Short side >= 1000 px. Copyrighted is acceptable as the
   channel's practice (keep the source URL; it goes to img/telifli/ and the owner decides).
B. BACKGROUND: ONE real colour photo of the real place (or a close equivalent) for all dialogue scenes (CC/PD preferred, uncropped
   wide source, >= 1010 px high, natural colours; its recognisable part must survive a 9:16 crop and sit in the upper half). Give 3 ranked options (tools/bg_ara.py helps).
C. CHARACTERS (clean flat MS-Paint wojak family only, READY-MADE clothed drawings): python tools/wojak_site.py search/sheet/get and
   python tools/wojak_lib.py search/sheet/get (search by role + costume + era, never by nationality: "Turkey"-tagged library images are
   mostly political caricatures). Check assets/kit/* (klasik and others have face variants). For each of the two speakers propose a
   concrete asset id plus a face-variant route for the twist (existing kit variant or tools/kit_varyant.py; same line weight, clean
   eyes/mouth, readable at phone size). Download with --out-dir ${D}/arastirma/gorseller/ and build contact sheets.
Write ${D}/arastirma/gorseller.md with ranked candidates (path, source URL, author, licence, why), contact-sheet paths, and return it.`

const PRODUCE = `${CONTEXT}

${TOPIC}

EPISODE ID: ${ID}. Create it: python -m wojak new ${ID} (skip if it exists). You are the producer.
Read the research first: ${D}/arastirma/olgular.md (the story text and every on-screen claim must follow it; contested points keep
its safe phrasing) and ${D}/arastirma/gorseller.md (assets). Watch the originals (extract frames and LOOK): ${REFS}, and the approved
house examples in teslim/.
Design (decide yourself, justify in the report): the channel's hit pattern is dramatic irony + a "wait, what?!" twist with a face
variant; 17 of the 19 10M+ reels are Turkey-set. Victims are real people: no mockery, no gore; the twist must never ridicule
disability or grief. Roles may be dramatized; real people get no invented specific claims beyond the sources.
HARD RULES (docs/STIL.md §T; renderer defaults already match it, do not override them):
- layout: full. Total 13.9 s (12.9 for a short story), never a whole second; durations multiples of 0.1 s; line = words / 3.5 + 0.4 s
  (1.2-2.6, first line <= 2.4); optional single forward-time card ~1.2 s; 3 evidence photos at the very END (1.0-1.7 s each,
  3.3-4.2 s together, the strongest first and longest; viewers leave fastest during the photos); nothing after evidence.
- 4-6 lines, most 3-4 words, never more than 6, at most 22 words in total. Two ordinary people in the middle of the event: they shout,
  warn, beg, confess; they never explain. First line = a danger, a ban or something impossible. Keep the danger and the key of the
  story in the lines (who is in danger and why). Last line = same character, changed face, a new loss or turn, cut off at the moment
  of dread; it never describes the photo that follows. No trailing period; '...' and '!' are fine. No word that gets a censor star.
- A always left, B always right; one character per dialogue scene; present tense, first person, colloquial Turkish; no proper names.
- Clean flat MS-Paint wojak only, ready-made clothed; LOOK at every PNG and register the direction THE FILE ITSELF faces (nose
  and pupils as drawn; not where it should look, the renderer mirrors): python -m wojak yon <png> --yon sag|sol|on. Never write
  faces: in episode.yaml. After render run python -m wojak bakis episodes/${ID} and look at out/${ID}/kareler/bakis.jpg: the left
  character must look right, the right one left.
- One real colour background photo for the dialogue (max 2, second only after the card); no zoom/shake/flash/pop/sfx/label/banner;
  music per KISA_REEL_EL_KITABI §6: klasik if the channel's previous episode did not play it, else by the topic's mood (kanal | gizem | merak | ironik | destansi); check warns on the order; no sfx.
- Title per KONSEPT §4 (not AI slop; place, and the year if it fits in 60 characters); story text (pinned_comment) 150-250 words,
  <= ~1,950 characters, encyclopedic first sentence with year and place, chronological, second-to-last paragraph one line
  "Kaynak: <publication>; <second one>.", ends with a question; hashtags: 2-3 topic tags (YouTube only); sources: every fact URL + every image's
  source/licence; credits: CC BY/BY-SA attributions of images actually used; telif_notu for any img/telifli/ image; ek_maddeler (seed
  comment, Hidden Words reminder, related long video); cover_scene = the strongest frame.
- Do not edit code under wojak/ or tools/ (report bugs instead). Do not touch other episodes. Do not commit.
Work loop: python -m wojak check episodes/${ID} (no [stil] warnings) -> python -m wojak frames episodes/${ID} -> LOOK -> python -m wojak
render episodes/${ID} -> python -m wojak teslim episodes/${ID}. Then look honestly at out/${ID}/kareler/serit_telefon.jpg and at 1:1
crops of every face. Write your full report to
${D}/son_uretici_raporu.md and return it: scene list (time, background, character+face, line), title, story text, sources, image
licences, characters used (source ids), what you could not do.`

const JUDGE_VISUAL = `${CONTEXT}

You are an independent, harsh VISUAL judge for episode ${ID} (teslim/${ID}/${ID}.mp4, kapak.jpg). Do NOT edit any project
files; work only in ${D}/hakem/<ROUND>/gorsel/. Producer report: ${D}/son_uretici_raporu.md.
Do NOT compare with the old square reels: no black bars, large text, short lines, '...' and full-screen photos are the intended new form.
Method (mandatory): extract one frame per scene plus the very first frame; run python -m wojak check episodes/${ID}, python -m wojak
frames episodes/${ID} and python -m wojak bakis episodes/${ID}; open serit_telefon.jpg (our frames under an approximate Shorts
interface) and bakis.jpg, plus a crop of every character face, and LOOK at phone size (390 px wide). Measure what you claim.
Check: (1) FIRST FRAME: within half a second a stranger sees who speaks, reads the line and recognises the kind of place; the visible part
of the background is not dark or empty; the object or place of the story is visible there or named in the first two lines ("burada", "bu"
pointing at something that is neither shown nor named is a MUST). (2) Text and face are never under the Shorts buttons, title or outside the frame; at most two
balanced rows. (3) Faces: flat ready-made wojak family, costume fits era and role, same head size, gaze INTO the frame (left character
-> right, right character -> left; any face looking toward the frame edge is a MUST), and the last line's face visibly differs at phone
size. (4) Evidence: three different real photos (two are fine when no third one shows the story's place or object), the strongest first, the subject inside the crop and recognisable at 390 px, no modern
clutter that breaks the story. The FIRST one proves the event was real: its own period photo, newspaper or document, otherwise its place or
object today; a period photo being black-and-white, grainy or small is not a flaw. (5) Scenes static, hard cuts, no effect, no label, watermark on every frame, total not a whole second.
Score 1-10: 10 = stops the thumb at first sight and shows no flaw; 8 = a follower finds nothing odd at normal phone viewing; 6 =
understandable but dull or careless; 4 = something is unreadable or wrong. The overall is capped by the weakest visible element. Then
list concrete fixes ordered by impact, MUST or SHOULD, with exact values/assets/paths, achievable with the repo's tools (no code edits
under wojak/). Return overall, scores, fixes, blockers (empty if none).`

const JUDGE_FOLLOWER = `${CONTEXT}

${TOPIC}

You are an independent, harsh judge with a different lens: a long-time TURKISH follower of @tarihselwojak plus a fact-checker.
Episode ${ID}. Do NOT edit any project files; work only in ${D}/hakem/<ROUND>/takipci/. Producer report: ${D}/son_uretici_raporu.md;
research: ${D}/arastirma/olgular.md.
Method (mandatory): watch our reel as a sequence (a frame per scene at mid-scene, lines in order at real durations) and do the same
for the older hits listed in the handbook §7 (story construction only; their long lines are out of date). Judge in Turkish-native terms:
hook within 1 s; every line sounds like something a person would really shout, beg or whisper there (register, word order, no
translationese, no narration, no explaining); 4-6 lines of at most 6 words; tension rises in the middle lines; the last line brings a new
loss or turn with a changed face and does not describe the photo that follows; topic pull and comment bait (title <= 60 characters, not
AI slop; the closing question has two sides). NEVER ask for longer lines: if something is unclear, give an equally short replacement.
STORY CHECK (1 Jan 2027). Each miss is a MUST: (1) the topic is a documented real event: year and place known, two independent sources say
it happened, and the moment in the lines and the final twist are in the documented part (a legend, folk tale or rumour as topic is a
MUST even when it is labelled as one); (2) NO name of a person, dynasty, nation or institution in any dialogue line (a place everyone
knows may appear once); (3) the first evidence image is the event's own photo, newspaper or document, or today's real photo of its place
or object; (4) a viewer who has never heard of the event understands from the lines who is in danger and what happened. SHOULD: the FIRST
line alone stops the scroll (an ordinary person, a concrete danger, ban or impossibility); one visible object is set up early and
changes meaning at the end; an ordinary unnamed person's life or loved one is in danger, or the trace itself is eerie; an
irreversible mistake or injustice; a last line of regret or horror that works even when heard alone, not an information question.
Say plainly if the topic itself is weak: a well-made reel on a weak topic gets no views. FACTS: open the
URLs in 'sources' and verify at least 5 key facts used on screen, in the title and in the story text (names, years, positions,
numbers); flag contradictions between lines, evidence, title and story text; check that contested claims are phrased safely; respect
toward victims. Story text: 150-250 words, encyclopedic first sentence, chronological, ends with a question; Turkish spelling/grammar
(also teslim/${ID}/metinler/*.txt after censoring). Score 1-10 (10 = you would watch it twice and send it to a friend; 8 =
a follower would notice nothing off; 6 = clear but dull). List concrete fixes ordered by impact, MUST/SHOULD, with exact new Turkish
lines/titles/texts. Return overall, scores, fixes, blockers (empty if none).`

const FIX = `${CONTEXT}

${TOPIC}

You are the producer of episode ${ID}, fix round <ROUND>. Read your previous report first: ${D}/son_uretici_raporu.md, and the
research: ${D}/arastirma/olgular.md. Two independent judges scored the current reel:
VISUAL judge <VS>/10. Scores:
<VSCORES>
Blockers: <VBLOCK>
Fixes:
<VFIX>

TURKISH-FOLLOWER/SCRIPT/FACTS judge <FS>/10. Scores:
<FSCORES>
Blockers: <FBLOCK>
Fixes:
<FFIX>

Apply every blocker and MUST fix, then the SHOULD fixes unless one breaks a HARD RULE or the facts (then explain). Where the judges
conflict, follow docs/STIL.md §T. Keep everything the judges praised; never undo an earlier round's fix.
HARD RULES: layout: full; total 13.9 (or 12.9) s, durations multiples of 0.1 s; 4-6 lines of at most 6 words, at most 22 words in total,
never lengthen a line to satisfy a judge; optional single forward-time card ~1.2 s; 3 evidence photos at the very END, the strongest
first; A always left, B always right, one character per dialogue scene, colloquial, no trailing period, no proper names; the last line
has a changed face; clean flat ready-made MS-Paint wojak only, gaze registered; one real
colour background (max 2); no zoom/shake/flash/pop/sfx/label/banner; music per the handbook §6 order (klasik every other episode, otherwise the topic's mood); facts never contradicted; story text 150-250 words
ending with a question; licences in sources/credits; copyrighted evidence in img/telifli/ with telif_notu. No code edits under
wojak/ or tools/; no other episodes; no commit.
Work loop: check (no [stil] warnings) -> frames -> LOOK -> render -> teslim and look at serit_telefon.jpg. Overwrite
${D}/son_uretici_raporu.md with your full report and return it.`

const SCORE = {
  type: 'object',
  properties: { overall: { type: 'number' }, scores: { type: 'string' }, fixes: { type: 'string' }, blockers: { type: 'string' } },
  required: ['overall', 'scores', 'fixes', 'blockers'],
}

phase('Research')
const [facts, assets] = await parallel([
  () => agent(FACTS, { label: 'olgular', phase: 'Research' }),
  () => agent(ASSETS, { label: 'gorseller', phase: 'Research' }),
])
if (!facts) log('fact-check agent failed; producer must verify facts itself')
if (!assets) log('asset agent failed; producer must hunt assets itself')

phase('Produce')
let report = await agent(PRODUCE, { label: `uret:${ID}`, phase: 'Produce' })

const judge = (round) => parallel([
  () => agent(JUDGE_VISUAL.replaceAll('<ROUND>', String(round)), { label: `gorsel${round}`, phase: 'Judge', schema: SCORE }),
  () => agent(JUDGE_FOLLOWER.replaceAll('<ROUND>', String(round)), { label: `takipci${round}`, phase: 'Judge', schema: SCORE }),
]).then(([v, f]) => ({ v, f }))

const noBlock = (b) => !b || !b.trim() || /^(yok|none|no\b|no blocker|-|—|engel yok)/i.test(b.trim())
const ok = (j) => j && j.v && j.f && j.v.overall >= 8 && j.f.overall >= 8 && noBlock(j.v.blockers) && noBlock(j.f.blockers)
const history = []
let cur = await judge(1)
history.push({ round: 1, visual: cur.v && cur.v.overall, follower: cur.f && cur.f.overall })
log(`round 1: visual ${cur.v && cur.v.overall}, follower ${cur.f && cur.f.overall}`)
for (let round = 2; round <= MAX && !ok(cur); round++) {
  if (!cur.v && !cur.f) { log('both judges failed; stopping'); break }
  const v = cur.v || { overall: '?', scores: '(judge failed)', fixes: '', blockers: '' }
  const f = cur.f || { overall: '?', scores: '(judge failed)', fixes: '', blockers: '' }
  const p = FIX.replaceAll('<ROUND>', String(round))
    .replace('<VS>', String(v.overall)).replace('<VSCORES>', v.scores).replace('<VBLOCK>', v.blockers || '-').replace('<VFIX>', v.fixes)
    .replace('<FS>', String(f.overall)).replace('<FSCORES>', f.scores).replace('<FBLOCK>', f.blockers || '-').replace('<FFIX>', f.fixes)
  report = await agent(p, { label: `duzelt${round}`, phase: 'Fix' })
  cur = await judge(round)
  history.push({ round, visual: cur.v && cur.v.overall, follower: cur.f && cur.f.overall })
  log(`round ${round}: visual ${cur.v && cur.v.overall}, follower ${cur.f && cur.f.overall}`)
}
if (!ok(cur)) log('did not reach 8/8 with no blockers; residual fixes returned')
return { id: ID, history, final: cur, report, facts, assets }
