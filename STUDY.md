# STUDY — tiny-checkers-01 v2+v3 (4 Des 2026)
Live v2: Elo 1234 (W6/D11/L7, spare 1869, think 315s), rank #4272/11047.
v1: 1088/1067. Tutup 8 Des 11:00 WIB, pot $250, cap 1/hari.
Ladder: d6 1087, d8 1235, 32k 1285, 125k 1385, 32k+1 1586, 125k+1 1691.
Top 10: 1610-1640, 9/10 NNUE, 3/10 EGTB, semua PVS+TT+LMR; sealed.
v2: packed-int, mobilitas men, tempo +6, R-mirror fix (f->7-f),
king-centr x2, 7000/4500. Tolak: NNUE (data+latih), EGTB
(wall), PVS+LMR (938/1008). Plafon ~1200-1400.
v3: profil v2: g() 34%, V() 14%, o()+sort 17%. Fused move-gen (1 loop
bit; quiet move dikumpul sambil cek capture) + 8000/5200. Bench bersih
(depth-8, TT dingin, 5 rep): v2 0,72 dtk, v3 0,60 dtk (~15% lbh cepat).
Ekuivalen: g()/V()/search depth-4 SAMA di 40 posisi acak (0 mismatch).
Tolak v3: king 300 (duel -14, noise), king mobility (tanpa sinyal + lambatkan
V), D=9500 (think ~370 dtk > jam 360). Plafon v3 ~1240-1265, tetap ~350 di
bawah top 10. Perbaikan kecil terukur. Duel: DUEL.md.
