"""What every test here shares: nothing real is reached, and the machine the tests run on never shows through.

As the firewalls' suites guarded their World Wide Web tab until it moved here (liminal-libs 1.105.0): no capture library
loaded and no route asked (capture.load_pcap, world.route_address, netpath.lan_address), no name server asked
(dns.query), nothing downloaded (world.fetch_url, urllib.request.urlopen), no process started (subprocess.Popen), no
route traced and no router looked up (netpath's probes, the routes' and the lookups' threads), and the socket table never
read for real (sockets.read): each reach fails the test, noted too so a reach inside a thread is seen. The data folder's
geoip/, the hosts database, the infrastructure layers' folder and (liminal-libs 1.104.0) the sgp4 package's packages/
are the test's own (tmp_path); the hosts are recorded only while a tab is shown (LIMINAL_HOSTS_RECORDING "shown" in
this process, which wins over a saved one). Not inside
WSL (world.under_wsl, sockets.under_wsl), no init known (world._init), and the system the test names (`system` on the
plugin), Windows by default. Each WorldView a test makes is stopped after it, and no watching thread is left."""
from __future__ import annotations

import subprocess
import threading
import time
import urllib.request

import pytest

import plugin_platform_worldwideweb as plugin_module
from liminal_libs import capture, dns, geo, hostbook, layout, netpath, sockets
from liminal_libs.machines import infrastructure, lookups, routes, world
from liminal_libs.machines.world import WorldView


class Reached(BaseException):
    """The code under test reached something real: not an Exception, so the code cannot swallow it."""


def wait_for(condition, seconds: float = 3.0) -> bool:
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        if condition():
            return True
        time.sleep(0.005)
    return condition()


def watching() -> list[threading.Thread]:
    return [t for t in threading.enumerate() if t.name == "traffic-watcher"]


@pytest.fixture(autouse=True)
def nothing_real(monkeypatch, tmp_path):
    reached: list[str] = []

    def refusing(name):
        def refuse(*args, **kwargs):
            reached.append(name)
            raise Reached(f"a test reached the real {name}")
        return refuse
    for module, name in ((capture, "load_pcap"), (netpath, "lan_address"), (world, "route_address"), (dns, "query"),
                         (world, "fetch_url"), (urllib.request, "urlopen"), (subprocess, "Popen"),
                         (sockets, "read"), (netpath, "_icmp_probe"), (lookups, "_ptr"), (lookups, "_get")):
        monkeypatch.setattr(module, name, refusing(f"{module.__name__}.{name}"), raising=False)
    monkeypatch.setattr(routes.Routes, "_thread", staticmethod(lambda work: None))
    monkeypatch.setattr(lookups.Lookups, "_thread", staticmethod(lambda work: None))
    monkeypatch.setattr(sockets, "known_names", lambda *args, **kwargs: {})
    monkeypatch.setattr(geo, "data_folder", lambda: tmp_path / "data" / "geoip")
    monkeypatch.setenv(hostbook.VARIABLE, "shown")
    monkeypatch.setattr(hostbook, "path", lambda: tmp_path / "liminal-data" / hostbook.FOLDER / hostbook.FILE)
    monkeypatch.setattr(hostbook, "_BOOKS", {})
    monkeypatch.setattr(infrastructure, "folder", lambda: tmp_path / "liminal-data" / infrastructure.FOLDER)
    # liminal-libs 1.104.0's sky: the sgp4 package's folder (packages/ in the data folder) the test's own
    monkeypatch.setattr(layout, "data_dir", lambda: tmp_path / "liminal-data")
    monkeypatch.setattr(world, "under_wsl", lambda *args, **kwargs: None)
    monkeypatch.setattr(sockets, "under_wsl", lambda *args, **kwargs: None)
    monkeypatch.setattr(world, "_init", lambda: "")
    monkeypatch.setattr(plugin_module, "_platform", lambda: "win32")
    made: list[WorldView] = []
    init = WorldView.__init__

    def tracked(self, *args, **kwargs):
        init(self, *args, **kwargs)
        made.append(self)
    monkeypatch.setattr(WorldView, "__init__", tracked)
    yield reached
    for view in made:
        view.stop()
    for book in list(hostbook._BOOKS.values()):
        try:
            book.close()
        except Exception:  # noqa: BLE001 - one a test broke on purpose
            pass
    assert wait_for(lambda: watching() == []), "a watching thread was left"
    assert wait_for(lambda: not [t for t in threading.enumerate() if t.name.endswith("-public-address")])
    assert reached == [], f"the test reached something real: {reached}"
