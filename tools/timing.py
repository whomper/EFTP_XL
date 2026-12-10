#!/usr/bin/env python3
# EFTP_XL - transfer timings: this build against the last release
# Copyright (C) 2026 AERA | Erez Yaary. GPL-2.0-or-later, see COPYING.
"""The release gate's timings (CLAUDE.md, "No regressions"): the same
transfers with bin/EFTPXL.COM and with the last release's EFTPXL.COM,
side by side, and nothing may be slower.

Each case runs the real program in tools/sim.py against an FTP server
started here: 20K and 64K binary and 20K text, down to D1: and up to
the server, with BASIC off (RAMTOP $C0) and on ($A0). For each it
counts:

- the 6502 cycles the transfer takes (the run with it, less the same
  run without it), and the seconds that is on a 1.79 MHz Atari;
- the disk calls (D: OPEN, GET and PUT), which on a real drive cost
  far more than the cycles.

The FujiNet here waits a moment for the server's bytes before it
answers a status, and the clock goes by instructions, so a case gives
the same count every run; each still runs twice and keeps the lower.
A case is slower when its cycles are more than 1% over the release's,
or it makes more disk calls.

    tools/timing.py [--base FILE] [--new FILE]

--base is the release's EFTPXL.COM (by default fetched with
xl/tools/getrelease.py: the latest release); --new is the build
(bin/EFTPXL.COM). Exit status 1 when a case is slower.
"""
import argparse
import os
import select
import shutil
import subprocess
import sys
import tempfile
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sim  # noqa: E402
from test_sim import Server, USER, PASSWORD, BIG  # noqa: E402

HZ = 1_789_773          # an NTSC Atari's 6502
SLACK = 1.01            # cycles allowed over the release's


class SteadyFujiNet(sim.FujiNet):
    """the FujiNet, but a status waits up to 0.3 s for the server's
    bytes and then a little more for the rest of them, so the program
    sees the same amounts every run"""

    def _pump(self, c):
        if not c['rx'] and not c['eof']:
            select.select([c['sock']], [], [], 0.3)
            time.sleep(0.02)
        super()._pump(c)


def one(prg, keys, d1, ramtop):
    """a run: (cycles, {'OPEN': n, 'GET': n, 'PUT': n} on D:)"""
    s = sim.Sim(prg, sim.parse_keys(keys), 0x1D00, SteadyFujiNet(),
                sim.Disks({1: d1}))
    s.m.clock = 'steps'
    s.mem[sim.RAMTOP] = ramtop
    top = (ramtop * 256 - 0x3E1)        # MEMTOP as the OS sets it
    s.mem[0x2E5], s.mem[0x2E6] = top & 255, top >> 8
    dev, calls = s.m.cio.devices['D'], {'OPEN': 0, 'GET': 0, 'PUT': 0}
    for kind in calls:
        orig = getattr(dev, kind.lower())

        def counted(*a, _orig=orig, _kind=kind):
            calls[_kind] += 1
            return _orig(*a)
        setattr(dev, kind.lower(), counted)
    s.snapshot = lambda: None
    s.run()
    return s.m.mpu.processorCycles, calls


def best(prg, keys, d1, ramtop, clean):
    """the lower of two runs, cleaning up after each"""
    runs = []
    for _ in range(2):
        runs.append(one(prg, keys, d1, ramtop))
        clean()
    return min(runs, key=lambda r: r[0])


def measure(prg, port, root, d1):
    """{(case, way): (cycles, disk calls)} for one program"""
    site = f'^K^NTest\\n127.0.0.1\\n{port}\\n{USER}\\n{PASSWORD}\\n/\\n\\n  \\n\\n\\n\\w^Q'
    for f in os.listdir(d1):
        if f == 'EFTPXL.CFG':
            os.remove(os.path.join(d1, f))
    one(prg, site, d1, 0xC0)            # the site, saved in EFTPXL.CFG
    out = {}
    for ramtop, way in ((0xC0, 'BASIC off'), (0xA0, 'BASIC on')):
        idle, idle_calls = best(prg, '^K\\n\\w\\s^Q', d1, ramtop, lambda: None)
        for case, keys, gone in (
                ('20K binary down', '^K\\n\\wB\\n\\w\\s^Q', os.path.join(d1, 'BIG.BIN')),
                ('64K binary down', '^K\\n\\wW\\n\\w\\s^Q', os.path.join(d1, 'WIDE.BIN')),
                ('20K text down', '^K\\n\\wT\\n\\w\\s^Q', os.path.join(d1, 'TEXT.TXT')),
                ('20K binary up', '^K\\n\\w\\tU\\n\\w\\s^Q', os.path.join(root, 'UP.BIN')),
                ('64K binary up', '^K\\n\\w\\tV\\n\\w\\s^Q', os.path.join(root, 'V64.BIN')),
                ('20K text up', '^K\\n\\w\\tUU\\n\\w\\s^Q', os.path.join(root, 'UP.TXT'))):
            cyc, calls = best(prg, keys, d1, ramtop,
                              lambda p=gone: os.path.exists(p) and os.remove(p))
            disk = {k: calls[k] - idle_calls[k] for k in calls}
            out[(case, way)] = (cyc - idle, disk)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--base', help="the release's EFTPXL.COM")
    ap.add_argument('--new', default=os.path.join(sim.ROOT, 'bin', 'EFTPXL.COM'))
    args = ap.parse_args()
    tmp = tempfile.mkdtemp(prefix='eftptiming')
    try:
        base, label = args.base, 'base'
        if not base:
            rel = os.path.join(tmp, 'release')
            subprocess.run([sys.executable, os.path.join(sim.ROOT, 'xl', 'tools', 'getrelease.py'),
                            'EFTP_XL', rel, 'EFTPXL.COM'], check=True)
            base = os.path.join(rel, 'EFTPXL.COM')
            label = open(os.path.join(rel, 'EFTP_XL.VERSION')).read().strip()
        root, d1 = os.path.join(tmp, 'srv'), os.path.join(tmp, 'd1')
        os.makedirs(root)
        os.makedirs(d1)
        n20, n64 = 20 * 1024, 64 * 1024
        big64 = (BIG * 3)[:n64]
        txt20 = b''.join(b'line %05d of a text: 32 bytes.\n' % i for i in range(n20 // 32))
        for name, data in (('big.bin', BIG[:n20]), ('wide.bin', big64), ('text.txt', txt20)):
            open(os.path.join(root, name), 'wb').write(data)
        for name, data in (('UP.BIN', BIG[:n20]), ('V64.BIN', big64),
                           ('UP.TXT', txt20.replace(b'\n', b'\x9b'))):
            open(os.path.join(d1, name), 'wb').write(data)
        shutil.copy(os.path.join(sim.ROOT, 'xl', 'font', 'AERA.FNT'), d1)
        server = Server(root)
        try:
            old = measure(base, server.port, root, d1)
            new = measure(args.new, server.port, root, d1)
        finally:
            server.close()
    finally:
        shutil.rmtree(tmp)

    print(f'{"case":28} {label:>18} {"this build":>18}  disk calls (OPEN/GET/PUT)')
    slower = []
    for key in old:
        (oc, od), (nc, nd) = old[key], new[key]
        name = f'{key[0]}, {key[1]}'
        worse = nc > oc * SLACK or sum(nd.values()) > sum(od.values())
        if worse:
            slower.append(name)
        disk = lambda d: '/'.join(str(d[k]) for k in ('OPEN', 'GET', 'PUT'))  # noqa: E731
        print(f'{name:28} {oc / HZ:9.2f}s {oc:>8,} {nc / HZ:9.2f}s {nc:>8,}  '
              f'{disk(od)} -> {disk(nd)}{"  SLOWER" if worse else ""}')
    print(f'{len(slower)} slower' if slower else 'nothing slower')
    return 1 if slower else 0


if __name__ == '__main__':
    sys.exit(main())
