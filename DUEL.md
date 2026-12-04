# DUEL — v2 vs v1 + ladder (4 Dec 2026)
Head-to-head depth 6, 12 games, both colours: v2 W6 D6 L0 vs v1.
Grade-local trial-0: v2 Elo 1234, W6/D11/L7,
spare 1869, think 315.0s, max move 0.99s, no timeouts. v1 practice 1088; live
1067. Delta +146 Elo. Top-10 band 1610-1640: v2 still ~380 short. No duel vs
top 1-3: sources sealed (STUDY.md).
Replay: standalone --replay matched byte-for-byte; first combined
run mismatched once (flake). Engine deterministic (59/59 x2).
Verdict: big gain, NOT top 10; coordinator decides the day-cap shot.

# DUEL — v3 vs v2 (4 Dec 2026 malam; harness lokal /tmp/tc_duel.py)
Harness: ballot ACF asli (gauntlet.json, pemetaan q=((n-1)>>2)*4+(3-((n-1)&3))),
tiap ballot 2x (warna bergantian), engine deterministik, tanpa jam.
Sanity v2-vs-v2 (4 game): 1W/2D/1L — harness punya asimetri TT-warmup,
jadi selisih kecil = noise, bukan sinyal.
- Regresi v3a (=v2 + fused move-gen, D sama) vs v2, fixed depth 6, 24 game:
  2W/18D/4L, skor 0,458, -29 Elo. BUKAN regresi: nilai search v3a IDENTIK dgn v2
  di 40 posisi acak (0 mismatch g()/V()/depth-4); selisih = TT-warmup + tie-break.
- King-300 (v3b) vs king-260 (v3a), fixed depth 6, 24 game:
  2W/19D/3L, skor 0,479, -14 Elo. Dalam noise (5 game decisif) -> king 260 DIPERTAHANKAN.
- Budget v3e (D 8000/5200) vs v2 (D 7000/4500), fresh TT tiap game, 12 game:
  4W/5D/3L, skor 0,542, +29 Elo. Arah sesuai (+14% node), tapi 7 game decisif
  -> CI lebar; ini bukti pendukung, bukan bukti kuat.
- Grade-local trial-0 v3: (diisi setelah run; v2 = 1234).
Verdict: v3 tidak regresi, gain kecil searah harapan; TETAP jauh dari top 10.
Submit besok pagi saat cap reset; koordinator verifikasi cap live dulu.
