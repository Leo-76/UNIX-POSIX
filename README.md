# UNIX-POSIX-DEBIAN (privé)

UNIX V6 et V7 (PDP-11) qui tournent **dans le simulateur SIMH 3.9-0**, lui-même exécuté **sur le noyau hybride XNU/Linux** de PureDarwin, sous QEMU.

Ce dépôt est privé. Il contient les scripts de test, les captures réelles et les résultats. L'image disque est en release privée.

## Aperçu

UNIX V6 (`login: root`, `ls`) dans SIMH sur le noyau hybride, SIMH Darwin :

![UNIX V6 sous SIMH sur le noyau hybride](captures/v6-simh-darwin/u3.png)

UNIX V7 (`Boot`, `hp(0,0)unix`, `login: root`, `ls`), SIMH Darwin :

![UNIX V7 sous SIMH sur le noyau hybride](captures/v7-simh-darwin/v4.png)

Captures réelles, prises par `screendump` du moniteur QEMU, sans retouche.

## Ce qui est démontré

Trois essais, sans fenêtre, sur des copies de l'image `img-unix` (QEMU, `-accel hvf`, 4 Go, 1 CPU) :

| Essai | Séquence tapée | Résultat |
|---|---|---|
| SIMH Darwin (Mach-O) + V6 | `/opt/unix/pdp11.darwin-x86_64 /opt/unix/v6.ini`, `rkunix`, `root`, `ls` | prompt `@`, `login: root`, `#`, `ls` affiche `bin dev etc lib mnt rkunix unix usr…` |
| SIMH Linux (ELF statique) + V6 | idem avec `pdp11.linux-x86_64` | identique. Message `set cpu idle` : « Command not allowed » (sans conséquence) |
| SIMH Darwin + V7 | `boot`, `hp(0,0)unix`, Ctrl-D, `root`, `root`, `ls` | `mem = 2020544`, `login:`, `Password:`, `ls` affiche `bin boot dev etc lib nunix unix usr…` |

Captures dans `captures/`. Scripts dans `tests/` (`unix.py` V6 Darwin, `unix2.py` V6 Linux, `unix3.py` V7).

## Ce qui n'est pas démontré

- V7 avec SIMH Linux : non testé.
- Compiler un programme dans V6/V7 depuis cette image : non testé (fait ailleurs, sur macOS).
- Appels système utilisés par SIMH sur le noyau hybride (`lsxtrace`) : non relevés.
- Un seul passage par essai, pas de test de durée.
- V6/V7 sont des systèmes PDP-11 émulés : ils ne démarrent pas sur du matériel x86 et ne remplacent pas un bureau.

## Licence

V5, V6 et V7 sont sous la licence jointe `LICENCE-UNIX.txt` (usage non commercial, copie intégrale de la licence avec toute redistribution). SIMH : licence MIT, projet d'origine https://github.com/simh/simh (tag v3.9-0).
