"""Install a verified private GitHub revision on the local Space tailnet host."""
import argparse
import fcntl
import hashlib
import io
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time
from urllib.error import HTTPError
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
STATE = Path.home()/'.local/share/zettelkasten-web'
UNIT = Path.home()/'.config/systemd/user/zettelkasten-web.service'
TS = '/mnt/c/Program Files/Tailscale/tailscale.exe'
CURL = '/mnt/c/Windows/System32/curl.exe'
UNIT_NAME = UNIT.name
LOCAL = 'http://127.0.0.1:19247'


def run(*args, **kwargs):
    return subprocess.check_output(args, **kwargs)


def ctl(*args):
    return run('systemctl', '--user', *args)


def pinned_origin():
    status = json.loads(run(TS,'status','--json'))
    owner = status['User'][str(status['Self']['UserID'])]['LoginName']
    host = status['Self']['DNSName'].rstrip('.')+':8444'
    conf = json.loads(run(TS,'serve','status','--json'))
    if (not owner or not owner.isascii() or conf.get('AllowFunnel',{}).get(host)
        or conf.get('Web',{}).get(host,{}).get('Handlers') != {'/':{'Proxy':LOCAL}}
        or not conf.get('TCP',{}).get('8444',{}).get('HTTPS')):
        raise ValueError('Expected the dedicated private Serve proxy and a signed-in node owner.')
    return owner, 'https://'+host


def switch(name, target):
    link = STATE / (name+'.next')
    link.unlink(missing_ok=True)
    link.symlink_to(target)
    link.replace(STATE/name)


def verify_live(release, address):
    for _ in range(20):
        if subprocess.run(['systemctl','--user','is-active','--quiet',UNIT_NAME]).returncode == 0:
            try:
                urlopen(LOCAL+'/graph.json', timeout=2).close()
            except HTTPError as error:
                if error.code == 403:
                    break
            except OSError:
                pass
        time.sleep(.35)
    else:
        raise RuntimeError('Anonymous origin access must be denied.')
    for name in ('index.html','graph.json','views.js','app.js','style.css','fonts/PretendardVariable.woff2','fonts/OFL.txt'):
        data = run(CURL,'-fsS','--max-time','15',address+'/'+name)
        if hashlib.sha256(data).digest() != hashlib.sha256((release/'dist'/name).read_bytes()).digest():
            raise RuntimeError('Live asset mismatch: '+name)


def build(revision):
    remote = run('git','-C',ROOT,'remote','get-url','origin').decode().strip()
    if remote not in ('https://github.com/shdkej/zettelkasten.git','git@github.com:shdkej/zettelkasten.git'):
        raise ValueError('Expected the private note repository.')
    main = run('git','-C',ROOT,'ls-remote','origin','refs/heads/main').decode().split()[0]
    if not re.fullmatch('[0-9a-f]{40}',revision) or revision != main:
        raise ValueError('Publish the current GitHub main SHA.')
    release = STATE / 'releases' / revision
    release.parent.mkdir(mode=0o700,exist_ok=True)
    if release.exists():
        return release
    with tempfile.TemporaryDirectory(dir=STATE) as tmp:
        src = Path(tmp)/'src'
        archive = run('git','-C',ROOT,'archive',revision,'--','wiki','catalog','web')
        with tarfile.open(fileobj=io.BytesIO(archive)) as blob:
            blob.extractall(src,filter='data')
        stage = Path(tmp)/'publish'
        stage.mkdir()
        run(sys.executable,'-B',src/'web/build.py',stage/'dist','--revision',revision)
        for name in ('server.py', UNIT_NAME):
            shutil.copyfile(src/'web'/name,stage/name)
        stage.rename(release)
    return release


def publish(revision):
    owner, url = pinned_origin()
    old = (STATE/'current').resolve(strict=True) if (STATE/'current').is_symlink() else None
    release = (STATE/'previous').resolve(strict=True) if revision == 'previous' else build(revision)
    owner_file = STATE/'owner'
    if owner_file.exists() and owner_file.read_text().strip() != owner:
        raise ValueError('Configured owner differs from the node owner.')
    if not owner_file.exists():
        owner_file.write_text(owner+'\n')
    if UNIT.exists() and UNIT.read_bytes() != (release/UNIT_NAME).read_bytes():
        raise ValueError('Existing unit differs from this release.')
    UNIT.parent.mkdir(parents=True,exist_ok=True)
    had_unit = UNIT.exists()
    if not had_unit:
        shutil.copyfile(release/UNIT_NAME,UNIT)
    try:
        switch('current',release)
        ctl('daemon-reload')
        ctl('enable',UNIT_NAME)
        ctl('restart',UNIT_NAME)
        verify_live(release,url)
        if old and old != release:
            switch('previous',old)
    except BaseException:
        if old:
            switch('current',old)
            ctl('restart',UNIT_NAME)
            verify_live(old,url)
        else:
            ctl('disable','--now',UNIT_NAME)
            (STATE/'current').unlink(missing_ok=True)
            if not had_unit:
                UNIT.unlink(missing_ok=True)
                ctl('daemon-reload')
        raise
    print(url+'/',release.name)


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('revision',help='Current published SHA, or previous to roll back')
    args=parser.parse_args()
    os.umask(0o077)
    STATE.mkdir(parents=True,mode=0o700,exist_ok=True)
    with (STATE/'release.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        publish(args.revision)
