# Smallest Sweetheart, Under 16 KB

[![make.fun](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![rank](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/toirant/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![reward](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/toirant/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)

A tiny offline Python companion: one program, no dependencies, that answers a conversation turn by the checker's nine rules.

How it works: it reads the case JSON, finds which earlier user lines the new message brings up (a shared word of 3+ letters), and replies with the given name, one word from the given mood's list, and every name from those lines — nothing from lines not brought up. Names the message gives go in `remember`. The reply always adds "tell me more", so it never repeats the companion's previous reply word for word.

Run it: place the case at `/input/<id>.in`, then `python3 main.py`; the answer lands at `/output/<id>.out`.
