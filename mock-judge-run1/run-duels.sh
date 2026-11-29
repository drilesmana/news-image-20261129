#!/bin/bash
set -x
python3 duel.py rank1-320.png ours-320.png duel-prompt.txt duel1-rank1A-oursB.json > duel1b.log 2>&1
python3 duel.py ours-320.png rank2-320.png duel-prompt.txt duel2-oursA-rank2B.json > duel2a.log 2>&1
python3 duel.py rank2-320.png ours-320.png duel-prompt.txt duel2-rank2A-oursB.json > duel2b.log 2>&1
python3 duel.py ours-320.png rank3-320.png duel-prompt.txt duel3-oursA-rank3B.json > duel3a.log 2>&1
python3 duel.py rank3-320.png ours-320.png duel-prompt.txt duel3-rank3A-oursB.json > duel3b.log 2>&1
python3 duel.py ours-320.png rank4-320.png duel-prompt.txt duel4-oursA-rank4B.json > duel4a.log 2>&1
python3 duel.py rank4-320.png ours-320.png duel-prompt.txt duel4-rank4A-oursB.json > duel4b.log 2>&1
python3 duel.py ours-320.png rank5-320.png duel-prompt.txt duel5-oursA-rank5B.json > duel5a.log 2>&1
python3 duel.py rank5-320.png ours-320.png duel-prompt.txt duel5-rank5A-oursB.json > duel5b.log 2>&1
echo ALL_DONE
