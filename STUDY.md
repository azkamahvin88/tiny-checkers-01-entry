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
