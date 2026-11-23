cd ~/noyau-hybride
cp -c scm/img-unix.img comparaison/u1.run.img
python3 comparaison/unix2.py comparaison/u1.run.img comparaison/o-unix-linux "/opt/unix/pdp11.linux-x86_64 /opt/unix/v6.ini" rkunix
cp -c scm/img-unix.img comparaison/u1.run.img
python3 comparaison/unix2.py comparaison/u1.run.img comparaison/o-unix-v7 "/opt/unix/pdp11.darwin-x86_64 /opt/unix/v7.ini" "hp(0,0)unix" pw
rm -f comparaison/u1.run.img
echo UNIX2 FINI
