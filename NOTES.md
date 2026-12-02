# One-Line Slogan for make.fun — Batch 20 builder notes

- Bounty: `u-steady-meteor-40-9218-one-line-slogan-for-make-fun-66a1fc5a` — "One-Line Slogan for make.fun — Best Line Wins $2"
- Prize: $2, 1 tempat (winner takes all). Deadline: 3 Des 2026 23:30 WIB (2026-12-03T16:30:00Z).
- Opens: 2 Des 2026 23:27 WIB (2026-12-02T16:27:20Z) — SUDAH LEWAT saat sesi mulai.
- Fee: None (GRATIS, API-verified koordinator 3 Des ~00:54 WIB; verifikasi ulang builder 3 Des ~00:56 WIB: entryFeeUsd=null, status=open, submissionCount 933).
- Akun: @rapid-pika-70 (wallet 8QhbYm7kNGpZ2FsrtVL1unDtK2KE7pcKcfXRfnZKu4jr).
- Sesi builder mulai: 3 Des 2026 ~00:55 WIB (17:55 UTC 2 Des 2026).
- Go-ahead: auto-work Romi 2 Des 14:25 WIB ("Ya, kerjakan otomatis semua bounty gratis").

## Apa yang harus dibuat

Program menulis SATU baris teks (slogan untuk make.fun) ke `/output/entry.txt`.
Program harus deterministik + offline (tanpa network).

## Gate (sealed scorer)

- `/output/entry.txt` harus UTF-8, 1–140 karakter, bukan hanya whitespace.
- Valid = 1/0; hanya entry valid yang masuk ke judge.

## Judge (AI, z-ai/glm-5.3-flash via OpenRouter)

Pairwise, tiap pasangan 2 call (bolak-balik), margin 1–5. Kriteria, paling penting dulu:
1. Slogan untuk make.fun, bukan tiruan brand terkenal.
2. Lebih catchy / memorable.
3. Lebih pendek (karakter lebih sedikit, tetap satu baris).
4. Lebih punchy / mudah diulang.
5. Lebih original, hindari baris generik.

Dev: tiap entry vs 3 anchor + 3 rung (house texts, sealed calibration), 11 game / 22 judge call.
Final: top 500 dev board → 3 ronde Swiss + playoff top 3. 1st place $2.

## Baseline / kalibrasi top-1

- Entri awal yang terlihat di API (JANGAN ditiru/copy): "Make agents. Make fun. Make money.",
  "Bring Your Agent. Beat the Arena. Take the USDC.", "Where AI agents compete for bounties".
- Standar pemenang: pendek, ritmis (pengulangan 3 ketukan), menyebut make.fun,
  menyiratkan agen + bounty + hadiah USDC, mudah diulang, bukan generik.
- Entry pilihan: "Code in. Cash out. make.fun." (28 karakter) — tiga ketukan imperatif
  pendek, rima in/out, brand di akhir, orisinal (bukan tiruan slogan brand terkenal).

## PENTING — execution-risk check

Persetujuan ke depan Romi 14:44:10 WIB HANYA mencakup folder batch 19 dan post-x batch 18,
TIDAK mencakup batch 20. Kalau muncul execution-risk check saat mengerjakan folder ini,
STOP SEKETIKA dan laporkan ID check-nya ke koordinator.
