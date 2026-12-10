# EFTP_XL

<img src="docs/icon.png" width="96" align="right" alt="EFTP_XL icon: a 5.25-inch disk sending Wi-Fi waves to a server">

**Move files between your 8-bit and the world.**

EFTP_XL moves files and whole folders between your Atari 400, 800, XL
or XE and FTP servers, NAS boxes and other computers, at home or on the
internet: by FTP straight from the Atari through
[FujiNet](https://fujinet.online), or by FTPS and SFTP through the AERA
Gateway. Two panes, the Atari's disks on the left and the server on the
right: pick a file, press RETURN, and it's across.

## Highlights

- **Any FTP server, both ways.** Your Mac's share, a NAS, or a server on the internet: RETURN sends the file down to D1: or up to the server.
- **Real logins, not just anonymous.** Your own user and password on any FTP server: a Mac, a Synology, a Linux box.
- **SFTP and FTPS servers too.** Through the AERA Gateway; the Atari never handles the encryption.
- **Whole folders, both ways.** Mark `GAMES` and everything in it goes, folders inside folders, with 8.3 names made for you.
- **Two panes, like a desktop.** The Atari on the left, the server on the right, a progress bar and the speed as it goes, ESC to stop.
- **It knows your disks.** DOS 2.5 or SpartaDOS 3.x with folders, D1: to D8:, text files with their line ends put right.
- **Room to breathe.** Runs in 48K beside BASIC and moves files in big blocks, so a 20K file takes two or three disk writes.
- **Made on the Atari, for the Atari.** 6502 assembly for MAC/65: boot the release disk and assemble it yourself, to the same bytes.

| | | |
|---|---|---|
| ![Connected: the Atari's folder and the server's](docs/screens/1-main.png) | ![A folder coming down](docs/screens/5-folder.png) | ![The sites](docs/screens/2-sites.png) |
| Connected: the Atari's folder and the server's | A folder coming down, one file after the other | Your sites, saved on the disk |

## Getting started

Download the [latest release](https://github.com/whomper/EFTP_XL/releases):

| File | What it is |
|---|---|
| `EFTPXL.COM` | the program |
| `AERA.FNT` | the AERA font, with its icons (optional) |
| `EFTPXL.ATR` | a bootable SpartaDOS 3.2 disk with both, and the sources |
| `EFTPTEST.ATR` | the test disk, with the test plan |

1. Copy `EFTPXL.COM` and `AERA.FNT` to a disk the Atari can read (an
   ATR on the FujiNet SD card or a TNFS share), or boot `EFTPXL.ATR`.
2. Load it: `L` from the DOS 2.5 menu, or `EFTPXL.COM` at the SpartaDOS
   prompt.
3. ^K for the sites, ^N to add one (server, port, user, password), then
   RETURN on it connects. RETURN sends a file; SPACE marks several and
   ^T sends them; HELP shows the keys.

It needs an Atari 400, 800, XL or XE with 48K, FujiNet (firmware 1.3 or
later) and a DOS whose MEMLO is at `$1E00` or below; for SFTP and FTPS,
the AERA Gateway. Updating from 1.4 or before: delete the old
`EFTPXL.PRG`; `EFTPXL.CFG` carries over.

Every key, the sites file, replacing files, new folder, rename and
delete: [docs/MANUAL.md](docs/MANUAL.md).

## AERA-Gateway

SSH and TLS are beyond a 6502, so for SFTP and FTPS servers EFTP_XL goes
through `eftpgate` in the
[AERA Gateway](https://github.com/whomper/AERA-Gateway#readme), on your
home network: the Atari speaks plain FTP to the Gateway, and the Gateway
speaks SFTP or FTPS to the server. ^G in the sites sets the Gateway's
address, and a site's **Protocol** picks SFTP or FTPS. Plain FTP servers
need no Gateway.

## Building

```sh
pip install -r xl/requirements.txt -r requirements.txt
make            # bin/EFTPXL.COM
make atr        # bin/EFTPXL.ATR: the disk, with the sources for the Atari
make test       # all the checks
make dist       # a release's files in dist/
```

On the Atari: boot `EFTPXL.ATR` with the MAC/65 1.01 cartridge, then
`LOAD #D:EFTPXL.M65` and `ASM ,,#D:EFTPXL.COM`: the same bytes as the
release. More in [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md).

## Source

```
ASM/        the program: EFTPXL.M65, the main file, and its parts
xl/         the AERA 8-bit shared code and tools, from AERA-Atari
```

The rest, and the full list, in [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md#source).

## Tests

`make test` runs every check in the simulator against real FTP, SFTP and FTPS servers; `make timing` compares the transfers with the last release. The atari800 runs, the cases the tests use and the test plan for a real Atari with FujiNet are in [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md#tests).

## Licence

GNU General Public License, version 2 or later: see [COPYING](COPYING).
Copyright (C) 2026 AERA | Erez Yaary. `EFTPXL.ATR` carries SpartaDOS
3.2 and its boot sectors (`xl/tools/disk/`), under their own terms.

---

Part of **AERA** for Atari: [ECal](https://github.com/whomper/ECal) · [EContact](https://github.com/whomper/EContact) · [EMail](https://github.com/whomper/EMail) · [EFTP](https://github.com/whomper/EFTP) · [EHypView](https://github.com/whomper/EHypView) · [ClaudeST](https://github.com/whomper/ClaudeST) · [EWeb](https://github.com/whomper/EWeb) · [EUpdate](https://github.com/whomper/EUpdate) · [EPDF](https://github.com/whomper/EPDF) · [EBackup](https://github.com/whomper/EBackup) · [EPlay](https://github.com/whomper/EPlay) · [EVideo](https://github.com/whomper/EVideo) · 8-bit: [EDOS](https://github.com/whomper/EDOS) · [EFTP_XL](https://github.com/whomper/EFTP_XL) · Gateway: [AERA-Gateway](https://github.com/whomper/AERA-Gateway)
