cd ~/noyau-hybride
cp -c scm/img-unix.img comparaison/u.run.img
python3 comparaison/unix.py comparaison/u.run.img comparaison/o-unix-v6 "/opt/unix/pdp11.darwin-x86_64 /opt/unix/v6.ini"
rm -f comparaison/u.run.img
echo UNIX FINI
