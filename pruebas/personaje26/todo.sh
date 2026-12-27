cd /home/claude/t/p26; for x in "n A n" "m A m" "k B j" "j A j" "a A a"; do python3 ext.py $x >/dev/null; done
(cd A/cab; python3 c3b.py 7n,7m,7j,7a); (cd B/cab; python3 c3b.py 7j); python3 rostro.py
for t in A B; do (cd $t/c4; python3 seg.py; python3 h5.py); done; python3 ojos.py
