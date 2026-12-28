cd /root/w/dial
for k in apc arq aec ayn; do python3 dial.py $k & done; wait
