# Narrator voices (synthetic only)
- `narrator_slow_ref24k.wav` — 11 s reference read by **our own Kokoro narrator** (am_michael .5 / am_eric .3 / am_fenrir .2,
  SPD 0.78, make_vo PSOLA melody), text: "Have you ever wondered where the money really comes from? Most companies hide it in
  plain sight. And once you see it… you can't unsee it." No real person's voice is involved.
- `narrator_slow.cbcond.npz` — Chatterbox-Turbo speaker conditioning computed from that clip (so runs don't need the 1 GB speech encoder).
Rebuild: `python3 -c "import sys; sys.path.insert(0,'$STUDIO/lib'); import cb_turbo; cb_turbo.Turbo('narrator_slow_ref24k.wav')"` (needs speech_encoder.onnx).
- `narrator_flat_ref24k.wav` — 11 s of the same Kokoro narrator **without** PSOLA (SPD 0.88, Starbucks lines i1–i3), 24 kHz.
  As a Chatterbox reference it gives a calmer, flatter take that leaves room for a light PSOLA layer (hybrid test, 27 Oct, RND.md).
- `narrator_brisk_ref24k.wav` + `narrator_brisk.cbcond.npz` (6 Nov 2026; default until 10 Nov): the same Kokoro narrator read faster and with a wider melody (SPD 0.92, EXS 1.3, same three sentences). Gives Chatterbox ~175 wpm instead of ~150 and +2.4 st of range. Synthetic only.
- `narrator_hype_ref24k.wav` + `narrator_hype.cbcond.npz` (8 Nov 2026, owner: "improve voice"): the same Kokoro narrator read at SPD 0.98, EXS 1.6 on an excited
  3-line text ("Wait, you've never heard this story? Okay. This is wild!" …). A/B on 6 Michelin lines vs brisk: UTMOS 4.462 vs ~4.45,
  pitch range 20.2 vs 18.5 st, ~152–160 wpm. Full episode comped from 3 takes: 4.503 (min 4.39), 20.4 st. Synthetic only. **Template default since 10 Nov 2026** (R&D A/B vs brisk on 2 scripts, VOICE.md); CBV=narrator_brisk for the old one.
  (Built with speech_encoder.onnx from ResembleAI/chatterbox-turbo-ONNX, downloaded 8 Nov to $STUDIO/models/cbturbo.)
- `usa_narr`, `usa_young`, `usa_boss` (11 Nov 2026, owner: "give american accent so it catches USA people"): references read by our own Kokoro
  American voices (en-us) on an excited 3-line text, then Chatterbox conditioning. usa_narr = am_michael .6 + am_puck .4 (SPD .98, EXS 1.6),
  usa_young = am_puck (SPD 1.0, EXS 1.6), usa_boss = am_onyx .7 + am_michael .3 (SPD .92, EXS 1.25). Dialogue: `CBVOICES = {line_id: name}`
  in vo_lines.py (make_vo swaps the speaker conditioning on ONE model — three models got the run OOM-killed). usa_narr reads fast
  (~184 wpm): the pen episode was slowed 5.5% with atempo (align times scaled) to ~174 wpm, UTMOS unchanged (4.449).
- `usa_nellie` (bright young woman), `usa_liz` (softer woman), `verne` (warm older British man), `sailor` (rough man), 30 Dec 2026: Kokoro blends (af_heart+af_bella, af_sarah+af_aoede, bm_george+bm_fable, am_fenrir+am_echo) reading 3 lively lines, then Chatterbox conditioning. Synthetic only. Recipe: `make_voice_example.py`. The first female voices of the engine.
- `emperor` (grand older British man) and `editor` (dry American man), 30 Dec 2026: Kokoro blends bm_lewis .55 + bm_george .45 (speed .92) and am_eric .6 + am_liam .4, then Chatterbox conditioning. Synthetic only.
- `crouch` (dry country woman), `trapper` (loud woodsman), `farmer` (slow old man), 1 Jan 2027: Kokoro blends af_kore .6 + af_nova .4 (speed .94), am_santa .55 + am_fenrir .45 (.98), am_adam .6 + am_onyx .4 (.90), then Chatterbox conditioning. Synthetic only.
