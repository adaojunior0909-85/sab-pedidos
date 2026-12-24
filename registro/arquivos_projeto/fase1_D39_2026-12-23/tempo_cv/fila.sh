cd /tmp/w/bench; export PYTHONDONTWRITEBYTECODE=1
timeout 500 python3 mede.py P 9000 0.003 krig 60 o_P9000_krig.json 380 > l1 2>&1 &
timeout 500 python3 mede.py P 9000 0.02 krig 60 o_P9000_krig_02.json 380 > l2 2>&1 &
timeout 300 python3 mede.py TX 1000 0.02 anom 40 o_TX1000_anom_02.json 380 > l3 2>&1 &
wait
timeout 500 python3 mede.py P 9000 0.003 anom 60 o_P9000_anom.json 380 > l4 2>&1 &
timeout 300 python3 mede.py TX 1000 0.02 grad 20 o_TX1000_grad_02.json > l5 2>&1 &
wait
timeout 500 python3 mede.py P 9000 0.003 duas 30 o_P9000_duas.json > l6 2>&1 &
timeout 500 python3 mede.py P 3000 0.003 sat 40 o_P3000_sat.json 380 > l7 2>&1 &
wait
timeout 400 python3 mede.py P 9000 0.02 duas 30 o_P9000_duas_02.json > l8 2>&1 &
timeout 300 python3 mede.py P 3000 0.02 krig 40 o_P3000_krig_02.json 380 > l9 2>&1 &
wait; echo FIM > fim
