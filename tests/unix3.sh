cd ~/noyau-hybride
cp -c scm/img-unix.img comparaison/u3.run.img
python3 comparaison/unix3.py comparaison/u3.run.img comparaison/o-unix-v7b "/opt/unix/pdp11.darwin-x86_64 /opt/unix/v7.ini" x
rm -f comparaison/u3.run.img
echo UNIX3 FINI
