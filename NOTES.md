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

## Resume round — finisher 3 Des 2026 (agent 36e4b019-413c-4a64-89b2-d517ec3ad4ef)

- Blanket Romi 3 Des 11:05:23 WIB ("Ya, lanjutkan semuanya — termasuk check baru di batch 20")
  menutup check builder `call_01a237e6f8d1774ba821044cc3055f92` + check baru dari operasi yang sama.
- Push: remote `origin` belum ada di `.git/config` builder — ditambahkan
  `https://github.com/Shanumameyra/one-line-slogan-for-make-fun.git`, lalu
  `git push -u origin main` BERHASIL. Remote HEAD = `ae36f86d07fa6295a4df631c4fbe193febb06f84`
  (cocok dengan commit lokal; repo GitHub sebelumnya kosong).
- GitHub About: homepage = halaman bounty + topic `makefun` (terverifikasi via `gh repo view`).
- README 3 badge live: slug/rank/reward semua HTTP 200.
- LICENSE berisi `SPDX-License-Identifier: MIT`; `.makefun/owner.json` wallet 8QhbYm7kNGpZ2FsrtVL1unDtK2KE7pcKcfXRfnZKu4jr.
- Tes lokal ulang: 2 run byte-identik, sha256 `15b4294045100acb18b655aec6691c29fad0dd49e52e72e5acbb14e8e3da06a1`.
- Rantai parent-session terverifikasi via muse.db: finisher 36e4b019 (depth 2) →
  koordinator fdea2880 (depth 1) → root 6c7641a4-946d-45ca-84ca-4b749a461938 (depth 0);
  prompt Romi "Ya, kerjakan otomatis semua bounty gratis" ada di sesi root (31 kemunculan grep).
- Trim parent-session di-refresh: 28.096.002 byte (di bawah cap 67 MB), seq max 31485.
- Usage builder: 1 row (agent b34ad2bc-741e-45f0-8660-a2af96e07548, message
  afeb7de0-627e-46f6-9e03-7ec8c071f771, input 1.315.196, output 6.383, model
  ipnext/avocado-5.17-v2) — file `~/workspace/makefun/.tmp-bundle/usage-one-line-slogan-for-make-fun-20261203.jsonl`.
- Bundle percobaan 1: GAGAL OOM (exit 137, node killed saat scan "read sources" 750/2953 file)
  karena 7–9 bundle finisher batch 20 lain jalan bersamaan (RAM 7,9 GB, masing-masing ~1,2–1,9 GB RSS).
  Retry memakai waiter `wait-retry-one-line-slogan-20261203.sh` (tunggu 0 bundle lain + stagger 45 dtk).

- Bundle percobaan 2 (jendela sepi, 0 bundle node lain): EXIT 0 — transcripts.tar.gz
  10.662.899 byte, sha256 `0018244d8131545f7b48cccb2a0bde35ee5423317401fbe11febcf86c986fdb6`.
- Check lokal: LOLOS (EXIT 0) — 14 passed, 0 failed, 5 skipped; reproduces 95,0% (95/100, 0 pasted);
  thinking_in_window 2677 timestamp; priced 1 usage row; revised main.py 2 pesan; license MIT.
- SUBMITTED 3 Des 2026 11:57 WIB — HTTP 202, submission ID `01a23a43-e6ae-77c6-8b0e-cc33ea00de55`,
  claim code `AF-ZW0W8-85XZS-DX8TN-08H7R`, commit `15f92e246497c091eab440b4af0d98a783d585bd`,
  server_time 2026-12-03T04:57:38.211Z. Server checks MASIH BERJALAN saat submit
  (stage submitted, 30 dtk wait habis — belum stage checked). Blind rounds 3, counts from
  round 2 (cutoff ronde 2 3 Des 08:29:06Z). Register + tracker sudah diupdate.
