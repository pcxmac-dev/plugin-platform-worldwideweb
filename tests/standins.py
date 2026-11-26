"""The platform as the plugin meets it, stood in: a real app of the library (apps.App, so who may ask a hook is gated as
the platform gates it), a firewall plugin built on the library's Firewall base (its rules in memory, its socket table a
stand-in, its hosts database the test's own), and the plugin under test, its capture and its GeoIP files the test's.
Nothing here starts a process, opens a socket or reads this machine."""
from __future__ import annotations

import io
import threading
import urllib.error
from collections import deque
from datetime import datetime, timezone

from liminal_libs import capture
from liminal_libs.apps import App, asking
from liminal_libs.apps.authorization import EnvironmentLogin
from liminal_libs.capture import CaptureError, Packet
from liminal_libs.machines import routes as routes_module
from liminal_libs.machines.firewall import Firewall
from liminal_libs.machines.netstat import NetstatView
from liminal_libs.machines.world import WorldView
from liminal_libs.traffic import TrafficBook

from plugin_platform_worldwideweb import WorldWideWebPlugin

NOW = datetime(2026, 11, 15, 12, 0, tzinfo=timezone.utc).timestamp()
LAN = "192.168.1.20"  # this machine's address on its way out, as the stand-in capture says it
OWN = capture.own_addresses([LAN])
LONDON, CHANGCHUN, ROUTER, WEB6 = "81.2.69.142", "175.16.199.5", "192.168.1.1", "2a01:4f8:c17:1::5"


class Clock:
    def __init__(self, t: float = 1000.0):
        self.t = t

    def __call__(self) -> float:
        return self.t


class Feed:
    """A capture as a stand-in, pulled as a Watcher pulls one: opened, its packets handed, then nothing yet; closed."""

    def __init__(self, packets=(), address=LAN, fail_open=None):
        self.packets, self.address, self.fail_open = deque(packets), address, fail_open
        self.opened = self.closed = 0

    def open(self):
        if self.fail_open:
            raise CaptureError(self.fail_open)
        self.opened += 1

    def next(self):
        return self.packets.popleft() if self.packets else None

    def close(self):
        self.closed += 1


def pk(at, src, sport, dst, dport, flags=0, proto="tcp", length=60) -> Packet:
    """A packet as a capture hands it, its direction judged against this machine's addresses."""
    return Packet(at, src, sport, dst, dport, flags, 0, proto, length, capture.judge(src, dst, OWN))


def sock(remote="", remote_port=0, *, local=LAN, local_port=51000, state="established", program="msedge.exe",
         pid=4321, proto="tcp") -> dict:
    """One socket as the library's sockets.read gives it."""
    return {"proto": proto, "family": 6 if ":" in local else 4, "state": state, "local": local,
            "local_port": local_port, "remote": remote, "remote_port": remote_port, "pid": pid, "pids": [pid],
            "program": program, "path": "", "service": "", "service_title": "", "user": "", "started": NOW - 60,
            "process_started": None, "count": 1, "inode": 0, "seen": NOW - 60, "unread": {}}


def socket_table(*rows) -> dict:
    """This machine's socket table as sockets.read answers it, of the rows given (none by default)."""
    return {"system": "windows", "at": NOW, "awake": 100.0, "took": 0.004, "root": False, "starts": True,
            "read": ("tcp4", "tcp6", "udp4", "udp6"), "cut": False, "rows": list(rows), "notes": []}


class Downloads:
    """Downloads as a stand-in: each address asked for, and what it gives (bytes; any other address a 404)."""

    def __init__(self, answers=None):
        self.answers, self.asked = dict(answers or {}), []

    def __call__(self, url, timeout):
        self.asked.append(url)
        if url not in self.answers:
            raise urllib.error.HTTPError(url, 404, "Not Found", {}, None)
        return io.BytesIO(self.answers[url])


class StandInFirewall(Firewall):
    """A firewall plugin on the library's Firewall base: its rules in memory, its socket table `rows` (a stand-in),
    its hosts database the suite's in tmp_path. `refuse`: words its netstat_seen refuses with (another machine's)."""

    title = "A stand-in firewall"
    about = "rules kept in memory"
    api = "2.2"
    order = 950

    def __init__(self, name="firewall-windows", rows=(), refuse=""):
        self.name, self.rows, self.refuse = name, list(rows), refuse
        self.rules, self.readings = {}, 0
        self.held = threading.Lock()  # held while a service answers: the plugin must never wait on its own lock then

    def present(self) -> bool:
        return True

    def backend(self) -> str:
        return "the stand-in"

    def state(self) -> dict:
        return {"enabled": True, "profiles": {"Private": True}}

    def list_rules(self, owned_only=True):
        return list(self.rules.values())

    def add_rule(self, rule):
        self.rules[rule.name] = rule

    def delete_rule(self, name):
        return self.rules.pop(name, None) is not None

    def enable(self):
        pass

    def can_enable(self):
        return True

    def exposing(self, ports):
        return []

    def make_netstat_view(self) -> NetstatView:
        def reader():
            self.readings += 1
            return socket_table(*self.rows)
        return NetstatView(self.name, reader=reader, names={}, login_of=lambda: getattr(self, "login", None),
                           clock=Clock(), wall=lambda: NOW)

    def netstat_seen(self) -> dict:
        """The socket table's reading now, as the Netstat tab has it (the stand-in's)."""
        if self.refuse:
            raise ValueError(f"not for this machine: {self.refuse}")
        with self.held:
            return super().netstat_seen()


class LinuxStandIn(StandInFirewall):
    """A Linux firewall: it says what an XDP program drops before the capture sees it (`unseen`)."""

    HOOKS = (*StandInFirewall.HOOKS, "capture_unseen")
    READ_HOOKS = ("capture_unseen",)
    SERVICE_HOOKS = ("capture_unseen",)

    def __init__(self, name="firewall-linux", unseen="", **more):
        super().__init__(name, **more)
        self.unseen = unseen

    def capture_unseen(self, address) -> str:
        """What an XDP program drops at the adapter of `address` before the capture sees it (the stand-in's)."""
        return self.unseen


class Watched(WorldWideWebPlugin):
    """The plugin, its capture and its GeoIP folder the test's (`view`: WorldView's stand-ins), its routes traced by
    nobody (a stand-in tracer, its thread never started); `made` counts the views it made."""

    def __init__(self, system="win32", **view):
        super().__init__(system)
        self.view = {"capture_factory": Feed, "clock": Clock(), "wall": Clock(NOW), "book": TrafficBook(clock=lambda: 50.0),
                     "resolve": lambda version, servers: (None, "no name server answers in a test"), **view}
        self.made, self.traced = 0, []

    def make_world_view(self) -> WorldView:
        self.made += 1
        return WorldView(self.name, **{"sources": self.world_sources(), **self.view})

    def make_world_routes(self) -> routes_module.Routes:
        return routes_module.Routes(tracer=self.traced.append, start=lambda work: None, keep=self._keep_route,
                                    known=self._routed, stored=self._stored_routes)


class Frame(App):
    NAME = "platform"


def platform(*firewalls, plugin=None, pairs=None):
    """The app with the firewalls given and the plugin attached, in that order: (app, plugin)."""
    app = Frame(log=lambda m: None, login=EnvironmentLogin(env=dict(pairs or {})))
    for fw in firewalls:
        app.attach(fw)
    plugin = plugin or Watched()
    app.attach(plugin)
    return app, plugin


def page(app, name, hook, *args, **kwargs):
    """A hook asked as the platform's page asks it."""
    with asking.asking(asking.PAGE):
        return app.ask(name, hook, *args, **kwargs)
