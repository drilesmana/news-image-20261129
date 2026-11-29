#!/bin/bash
sleep 60
python3 duel.py rank3-320.png ours-320.png duel-prompt.txt duel3-rank3A-oursB.json > duel3b-retry.log 2>&1
sleep 20
python3 duel.py ours-320.png rank4-320.png duel-prompt.txt duel4-oursA-rank4B.json > duel4a-retry.log 2>&1
sleep 20
python3 duel.py rank4-320.png ours-320.png duel-prompt.txt duel4-rank4A-oursB.json > duel4b-retry.log 2>&1
sleep 20
python3 duel.py ours-320.png rank5-320.png duel-prompt.txt duel5-oursA-rank5B.json > duel5a-retry.log 2>&1
sleep 20
python3 duel.py rank5-320.png ours-320.png duel-prompt.txt duel5-rank5A-oursB.json > duel5b-retry.log 2>&1
echo RETRY_DONE
