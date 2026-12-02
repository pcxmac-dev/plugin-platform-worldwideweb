"""plugin-platform-worldwideweb: the World Wide Web tab as a plugin of its own (Monday list item 33; the user,
2026-11-23: "the World Wide Web tab as a plugin of its own").

Until liminal-libs 1.105.0 the tab was the firewalls' (the user, 2026-11-14: "so for the firewall's both are going to
get a 'world wide web view' that shows the globe and the routes incoming all traffic, as well as monitoring port traffic
stats"): firewall-windows' from 0.6.0 and firewall-linux's from 0.8.0, drawn by the library's Firewall base. It is this
plugin's now, built on the library's WorldWideWeb base (liminal_libs.machines.worldweb), with everything it shows and
runs: the traffic watched at this machine's adapter while the tab is shown (or all the time, on your switch), each
place placed by the GeoIP files on this machine (downloaded only on your word, their licences accepted first), the
busiest ports, the routes traced to the hosts this machine talks with, each program's hosts as a firewall recorded them,
the internet's infrastructure drawn from the data sets you download, and (liminal-libs 1.104.0) the satellites of
Starlink, OneWeb and HughesNet in the sky, placed with the sgp4 package once you download it, their orbits refreshed
by themselves while the tab is open.

What only a firewall knows it asks of one through the platform (a plugin never imports another): the socket table's
reading, the hosts recorded, the routes kept, a route traced kept, the places it looked up kept; on Linux, what an XDP
program drops before the capture sees it. The firewall serving it is the one LIMINAL_WWW_FIREWALL names, else the first
attached that answers (firewall-windows on Windows, firewall-linux inside a Linux's platform). With none, the tab draws
the traffic it captures alone and says why. It offers one service back, `places`, which a firewall's Netstat tab asks
for its place column. The firewalls keep their rules, their Netstat tab and the hosts' recording.

Its settings are the system's and keep their names (LIMINAL_HOME_PLACE, LIMINAL_TRAFFIC_WATCHING, the GeoIP sources
chosen, each licence accepted), and so do its files (the GeoIP files in the data folder, the infrastructure's layers,
composite.db): nothing kept for a firewall's tab is lost. Its cards and data moved word for word from both firewalls'
apis.py (apis.py, windows.py, linux.py)."""
from __future__ import annotations

import sys

from liminal_libs import geo
from liminal_libs.machines.world import WorldView, size_words
from liminal_libs.machines.worldweb import WorldWideWeb

from . import apis as cards

__version__ = "0.3.1"
SERVING = "The firewall serving it"


def _platform() -> str:
    """The system the platform runs on, as Python names it (sys.platform). A test stands in for it."""
    return sys.platform


class WorldWideWebPlugin(WorldWideWeb):
    name = "worldwideweb"
    ICON = "globe"
    SECTION = "os"  # beside the firewalls, under the platform's OS plugins
    title = "World Wide Web"
    about = ("The traffic at this machine's adapter, the hosts each program talks with and the internet's "
             "infrastructure, on a globe")
    api = "2.2"
    version = __version__
    order = 712  # after firewall-windows (710) and firewall-linux (711)
    # what the tab reaches, named here since the library names no outside host (apis.py)
    GEOIP_SOURCES = cards.GEOIP_SOURCES
    INFRASTRUCTURE = cards.INFRASTRUCTURE
    RDAP_BOOTSTRAP = cards.RDAP_BOOTSTRAP
    GEOIP_URL = cards.GEOIP_URL
    GEOIP_ASN_URL = cards.GEOIP_ASN_URL
    ATTRIBUTION = cards.ATTRIBUTION
    PUBLIC_DNS = cards.PUBLIC_DNS
    # What it needs of a machine (0.3.1; liminal_libs.needs, 1.103.0, read by name and never called), the rows the
    # firewalls left to it with the tab (firewall-windows 0.11.2), each a part: the internet, for everything the tab
    # reaches outside (each card of apis.py but the capture's: the downloads, each on a click; home's address from the
    # name servers; RDAP's and RIPE Atlas' lookups; the routes traced); the capture library, Npcap on Windows and
    # libpcap on Linux (the capture's card). Without one the tab still draws what it can and says why. Its base's rows,
    # should it ever declare any, are read through getattr alone.
    NEEDS = (*getattr(WorldWideWeb, "NEEDS", ()),
             ("internet", "yes", "part",
              "its downloads, each on a click (GeoIP, the globe's data sets and street maps, the satellites' orbits, "
              "sgp4); home's address from name servers; RDAP and RIPE Atlas lookups; routes traced"),
             ("windows:tool", "npcap", "part",
              "the traffic's capture at the adapter (Npcap's wpcap.dll); without it the tab draws the hosts a firewall "
              "recorded"),
             ("linux:tool", "libpcap", "part",
              "the traffic's capture at the adapter (the system's libpcap); without it the tab draws the hosts a "
              "firewall recorded"))

    def __init__(self, system: str | None = None):
        said = cards.for_system(system or _platform())
        self.apis = said["apis"]
        self.GEOIP_LICENCE, self.GEOIP_ASN_LICENCE = said["licence"], said["asn_licence"]
        self.SKY_PACKAGE = said["sky"]  # liminal-libs 1.104.0: the sgp4 wheel this system pins for its machine
        self._cards = said

    def present(self) -> bool:
        """Whether the tab can be drawn here: always (with no capture library it still shows the hosts recorded)."""
        return True

    def not_for_here(self) -> str:
        """For every system the platform runs on: what one lacks (a capture library, a firewall) is said on the tab."""
        return ""

    def status(self) -> dict:
        """The plugin's Main tab: the firewall serving the tab, the capture and the GeoIP files, asking nothing anew."""
        serving = self.firewall()
        named = self._named()
        facts = [[SERVING, serving or "none yet: chosen at the tab's first ask among those attached"]]
        if named:
            facts.append(["Named by LIMINAL_WWW_FIREWALL", named])
        offered = self.firewalls()
        facts.append(["Firewalls attached that can serve it", ", ".join(offered) or "none"])
        view = self.world_view(make=False)
        capture = self._capture_words(view) if isinstance(view, WorldView) else "not started: the tab is not shown yet"
        facts.append(["Capture", capture])
        facts.append(["GeoIP file", self._geoip_words(view)])
        summary = (f"served by {serving}" if serving else "no firewall serving yet") + "; " + capture.split(":")[0]
        return {"present": True, "summary": summary, "valid": True, "why": "",
                "tables": [{"title": "The World Wide Web tab", "columns": [{"title": "What"}, {"title": "Now"}],
                            "rows": facts}]}

    def api_facts(self) -> dict:
        """What the tab knows of what it reaches, asking nothing and starting nothing: whether it watches, at which
        adapter, the packets it read; the GeoIP file it places with; each data set downloaded or not, under its source's
        card. Nothing of the capture before the tab was first asked since the plugin was attached."""
        out: dict[str, dict[str, str]] = {}
        view = self.world_view(make=False)
        if isinstance(view, WorldView):
            d = view.describe()
            w = d.get("watching") or {}
            out[self._cards["capture"].name] = {"Watching": self._capture_words(view),
                                                "Packets read": f"{int(w.get('packets') or 0):,} in all: counted, none kept"}
            out[self._cards["geoip"].name] = {"GeoIP file": self._geoip_words(view)}
        net = self.netstat_view(make=False)
        try:
            sets = (net.describe() or {}).get("sets") if net is not None else None
        except Exception:  # noqa: BLE001 - a view that cannot say: no facts (its tab says why)
            sets = None
        for s in sets or ():
            card = self._cards["layers"].get(str(s.get("format") or "")) if isinstance(s, dict) else None
            if card is not None:
                out.setdefault(card, {})[str(s.get("title") or s.get("id") or "a data set")] = data_set_words(s)
        if self.firewall():
            out.setdefault(self._cards["capture"].name, {})[SERVING] = self.firewall()
        return out

    def _capture_words(self, view) -> str:
        d = view.describe()
        w = d.get("watching") or {}
        error = d.get("error") or w.get("error") or ""
        if w.get("running"):
            at = f" at the adapter of {d['address']}" if d.get("address") else ""
            return f"watching{at}"
        if error:
            return f"not watching: {error}"
        return "not watching: only while the tab is shown, unless watching is set to always"

    def _geoip_words(self, view) -> str:
        geoip = view.describe().get("geoip") if isinstance(view, WorldView) else None
        if geoip:
            built = ", ".join(x for x in ((f"built {geoip['date']}" if geoip.get("date") else ""),
                                          (size_words(geoip["size"]) if geoip.get("size") else "")) if x)
            return str(geoip.get("file") or "") + (f", {built}" if built else "") + ": looked up on this machine"
        readable, why = geo.available()
        if not readable:
            return f"none can be read here: {why}"
        return ("none read yet: the tab says at its first ask whether one is installed, and offers DB-IP's once you "
                "accept its licence")


def data_set_words(s: dict) -> str:
    """A data set of the globe as its card's fact says it: being downloaded, its file that does not read, what is
    installed of it, or that it is not downloaded yet."""
    if s.get("downloading"):
        return "being downloaded now (its progress is in the plugin's panel)"
    if s.get("problem"):
        return str(s["problem"])
    if s.get("installed"):
        n, dropped = int(s.get("features") or 0), int(s.get("dropped") or 0)
        return (f"{n:,} feature{'' if n == 1 else 's'}, fetched {str(s.get('fetched') or '')[:10]} "
                f"({size_words(int(s.get('bytes') or 0))})" + (f"; {dropped:,} left out" if dropped else ""))
    return ("not downloaded: the World Wide Web tab's Internet infrastructure table offers it, its size and licence "
            "said first")


MACHINE = WorldWideWebPlugin()
