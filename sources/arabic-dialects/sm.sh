cd /root/w/dial
for k in apc arq aec ayn; do python3 dial.py $k & done; wait
cd /root/w/dial2
for k in acq acw ayh acx abv ars; do python3 dial2.py $k & done; wait
