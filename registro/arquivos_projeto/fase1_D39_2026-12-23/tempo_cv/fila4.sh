cd /tmp/w/bench; export PYTHONDONTWRITEBYTECODE=1
MEM4=1 K4=40 timeout 500 python3 mede4k.py P 9000 0.005 anom 60 o_P9000_anom4_005.json 380 > l10 2>&1; echo a > fim2
MEM4=1 K4=64 timeout 400 python3 mede4k.py P 9000 0.02 krig 60 o_P9000_krig4_02.json 380 > l11 2>&1
MEM4=1 K4=96 timeout 400 python3 mede4k.py P 9000 0.003 krig 60 o_P9000_krig4.json 380 > l12 2>&1; echo b > fim3
