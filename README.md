# One Packet, One Genius Upgrade

[![make.fun](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)
[![rank](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/tiars837/one-liner-packet-09-dec/rank.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)
[![reward](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/tiars837/one-liner-packet-09-dec/reward.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)

One vivid sentence naming the single best real-world upgrade that turns a
packet of instant noodles into a restaurant-grade bowl — an entry for the
[make.fun bounty](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8).

## The entry

> Whisk a spoonful of inky black-garlic oil into the broth until it turns smoky, nutty and glossy, and the packet tastes like a Kumamoto ramen bar.

145 characters, one sentence. The upgrade is a spoonful of black-garlic oil
(mayu), the signature topping of Kumamoto ramen: smoky, nutty and glossy,
whisked into the broth. A home cook can buy it or make it tonight by
charring garlic in oil until black and blending it smooth.

## How it works

`main.py` (Python 3.13, standard library only, no network) writes the
sentence to `/output/entry.txt`. It is deterministic — the same bytes on
every run — and clears only the contents of the output directory, never
the directory itself, so it is safe under the grader's mounted `/output`.

Run it locally:

```sh
python3 main.py
cat /output/entry.txt
```
