# STUDY — tiny-checkers-01 v2 (4 Dec 2026)
Live (mf_api.py): quota day cap 1, left 1, can_submit true; close 8 Dec 11:00 WIB; pot $250.
Ours 01a23021: Elo 1067, W2/D18/L4, spare 660, rank ~#4863. v1 practice 1088.
Ladder: d6 1087, d8 1235, 32k 1285, 125k 1385, 32k+1man 1586, 125k+1man 1691.
Top 10 live Elo 1610-1640: 9/10 neural eval (NNUE/pair-net, SWAR/big-int),
3/10 exact EGTB 528x528, all PVS+TT+LMR. Gap to v1 ~545 Elo.
Sources withheld: clone https://make.fun/s/01a23937-e7ac-712a-ba84-44e6b0a1cbf8.git
-> sealed until 2026-12-08; all top-10 rows source_withheld. No direct duel vs top 3.
Candidates: A speed+eval (CHOSEN): packed-int moves, men mobility, tempo +6,
R-mirror fix (v1 bug: white PST used f not 7-f), king
centralisation x2 in endgame, budget 7000/4500 nodes. B trained NNUE (rejected:
needs self-play data + training, no slot today). C runtime EGTB (rejected:
startup/wall risk). D PVS+LMR (rejected: v1 measured 938/1008).
Ceiling: A likely ~1200-1400, still below 1610 top-10 band.
Duel + grade: see DUEL.md.

# STUDY — v3 (4 Dec 2026, malam; submit besok pagi, cap 1/hari sudah dipakai v2)
Live v2: rank #4.272/11.047 (cek 22:00 WIB 4 Des), practice Elo 1234.
Profiling v2 (cProfile, depth-8, 14.264 node): move-gen g() 34% waktu,
eval V() 14%, ordering o()+sort 17%, s() sendiri 15%, bit_length 10%.
Perubahan v3 (SEMUA ditulis tangan di sesi ini, main.py 4040 byte):
1. FUSED MOVE-GEN: g() dulu 2 loop bit atas semua bidak (loop capture j(),
   lalu loop quiet); v3 SATU loop — quiet move dikumpulkan sambil cek capture,
   dibuang bila ada capture. Hemat 1 iterasi bit per node + ~53 byte.
   Bench bersih (depth-8 fixed, TT dingin, 5 rep, interleaved):
   v2 median 0,72 dtk / v3a 0,60 dtk per search (~10.682 node) -> ~15% lebih cepat.
   Ekuivalensi diverifikasi: g()/V()/nilai search depth-4 SAMA PERSIS di 40 posisi
   acak (0 mismatch) — v3a murni v2 yang lebih cepat, bukan engine lain.
2. NODE BUDGET 7000/4500 -> 8000/5200 (+14%/+16%): dihitung netral-waktu pada
   speedup 15% (per-move ~sama dgn v2), margin jam trial tetap ~45 dtk.
   D=9500 DITOLAK: bench menunjukkan +36% node -> think ~370 dtk > jam 360 dtk,
   risiko kalah on-time di game akhir (1 game kalah on-time ~ -30..-50 Elo).
3. KING 300 (ganti 260) DIUJI, DITOLAK: duel fixed-depth-6 24 game vs v3a
   2W/19D/3L (skor 0,479, -14 Elo) — dalam noise (5 game decisif); tidak ada
   bukti untuk mengubah konstanta terverifikasi v2.
4. KING MOBILITY (raja hitung langkah kosong, +~22 byte) DIUJI di probe,
   TIDAK dipakai: tanpa sinyal duel yang jelas + memperlambat V() di tiap leaf.
   File probe /tmp/v3c_main.py.
5. PVS/LMR tetap ditolak (v1: 938/1008). NNUE/EGTB tetap ditolak (alasan v2).
Ceiling jujur: +14% node ~ +10-30 Elo (ladder: 32k node 1285 vs depth-8 1235),
v3 diperkirakan ~1240-1265 practice — TETAP ~350 Elo di bawah top-10 1610-1640.
Bukan top 10; ini perbaikan nyata yang terukur, bukan klaim kosong.
Duel + grade: see DUEL.md.
