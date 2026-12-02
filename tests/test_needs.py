"""What the plugin needs of a machine (0.3.1: NEEDS, the needs plan's rows, liminal-libs 1.103.0): the rows the
firewalls left to it with the World Wide Web tab (firewall-windows 0.11.2), each a part: the internet, for all the
tab reaches outside (every card of apis.py but the capture's: the downloads on a click, home's address from the name
servers PUBLIC_DNS names, RDAP and RIPE Atlas, the routes traced); the capture library, Npcap on Windows and libpcap on
Linux. Its base's NEEDS is read through getattr alone (by ast here: a plain WorldWideWeb.NEEDS would fail to load, the
library's base declaring none). Judged against the library's recorded machines; nothing of this machine is read."""
from __future__ import annotations

import ast
import copy
import inspect

import pytest

import plugin_platform_worldwideweb as module
from plugin_platform_worldwideweb import WorldWideWebPlugin, apis as cards, linux, windows

needs = pytest.importorskip("liminal_libs.needs", reason="the library has no needs module yet (1.103.0)")
machines = pytest.importorskip("liminal_libs.needs_machines")


def test_the_bases_needs_are_read_through_getattr_alone():
    tree = ast.parse(inspect.getsource(module))
    assert [n for n in ast.walk(tree) if isinstance(n, ast.Attribute) and n.attr == "NEEDS"] == []
    read = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "getattr"
            and len(n.args) == 3 and isinstance(n.args[1], ast.Constant) and n.args[1].value == "NEEDS"]
    assert len(read) == 1 and read[0].args[0].id == "WorldWideWeb"
    assert isinstance(read[0].args[2], ast.Tuple) and not read[0].args[2].elts
    assert not [n for n in ast.walk(tree) if isinstance(n, ast.AnnAssign) and getattr(n.target, "id", "") == "NEEDS"]


def test_its_rows_the_internet_npcap_on_windows_and_libpcap_on_linux_each_a_part():
    rows = WorldWideWebPlugin.NEEDS
    assert [(r[0], r[1], r[2]) for r in rows] == [("internet", "yes", "part"), ("windows:tool", "npcap", "part"),
                                                  ("linux:tool", "libpcap", "part")]
    assert all(len(r) == 4 and all(isinstance(x, str) and x for x in r) for r in rows)
    assert all(len(r[3]) <= needs.WORDS_CHARS for r in rows)
    words = {r[0]: r[3] for r in rows}
    assert "GeoIP" in words["internet"] and "home" in words["internet"]
    assert "capture" in words["windows:tool"] and "Npcap" in words["windows:tool"]
    assert "capture" in words["linux:tool"] and "libpcap" in words["linux:tool"]


# what the internet row's words call each card that reaches outside (every card but the capture's): a card added to
# apis.py without a word here fails the test below
REACHED = {"DB-IP": "GeoIP", "OpenDNS": "name servers", "Google's name servers": "name servers",
           "Overpass API": "street maps", "Wikidata": "data sets", "EMODnet": "data sets",
           "Internet Topology Zoo": "data sets", "OurAirports": "data sets", "GeoNames": "data sets",
           "Natural Earth": "data sets", "AfTerFibre": "data sets", "TopoHub": "data sets",
           "RIPE Atlas": "RIPE Atlas", "CelesTrak": "orbits", "sgp4": "sgp4"}


def _word_for(card) -> str | None:
    return next((word for start, word in REACHED.items() if card.name.startswith(start)), None)


def test_its_internet_words_name_every_card_that_reaches_outside_on_both_systems():
    """0.3.1: the internet row's words named the GeoIP download and home's place alone, but the tab reaches much more:
    the globe's data sets and street maps (Overpass, Wikidata, EMODnet, Natural Earth, AfTerFibre, TopoHub, GeoNames,
    OurAirports, the Topology Zoo), RIPE Atlas, the satellites' orbits (CelesTrak) and the sgp4 download, besides RDAP
    (its bootstrap files, RDAP_BOOTSTRAP) and the routes traced, which have no card. Every card of both systems but the
    capture's is named in them, through REACHED."""
    words = {r[0]: r[3] for r in WorldWideWebPlugin.NEEDS}["internet"]
    for system, apis in (("win32", cards.WINDOWS), ("linux", cards.LINUX)):
        capture = cards.for_system(system)["capture"]
        for card in apis:
            if card is capture:
                continue
            word = _word_for(card)
            assert word is not None, f"{system}: {card.name} reaches outside, and the internet row says nothing of it"
            assert word in words, (system, card.name, word)
    assert cards.RDAP_BOOTSTRAP and "RDAP" in words and "routes traced" in words


def test_its_capture_words_name_each_systems_capture_card():
    """Npcap's row is the capture card Windows is given (for_system), libpcap's Linux's."""
    words = {r[0]: r[3] for r in WorldWideWebPlugin.NEEDS}
    on_windows, on_linux = cards.for_system("win32"), cards.for_system("linux")
    assert on_windows["capture"] is windows.NPCAP and "wpcap.dll" in windows.NPCAP.base
    assert "wpcap.dll" in words["windows:tool"]
    assert on_linux["capture"] is linux.CAPTURE and "libpcap" in linux.CAPTURE.base
    assert "libpcap" in words["linux:tool"]
    assert {whose for *_, whose in cards.PUBLIC_DNS} == {"OpenDNS", "Google"}


def test_the_librarys_own_check_of_them():
    assert needs.says(WorldWideWebPlugin) and needs.problems(WorldWideWebPlugin) == []
    assert needs.problems(module.MACHINE) == []


def _judged(raw, **over):
    from liminal_libs import facts

    raw = copy.deepcopy(raw)
    raw.update(over)
    a = needs.judge(needs.declared(WorldWideWebPlugin), facts.parse_windows(raw))
    return a, {r["attribute"]: r["state"] for r in a["rows"]}


def test_judged_met_or_unknown_on_every_recorded_machine_and_never_hidden():
    """Parts alone: no machine's facts take it out of the list. On a Linux the Npcap row is not that system's (na), on a
    Windows libpcap's."""
    rows = needs.declared(WorldWideWebPlugin)
    for name in machines.WINDOWS:
        a = needs.judge(rows, machines.facts_of(name))
        assert a["met"] is True and a["sort"] == "", name
        assert {r["attribute"]: r["state"] for r in a["rows"]}["linux:tool"] == "na", name
    for name in machines.LINUX:
        a = needs.judge(rows, machines.facts_of(name))
        assert a["met"] is True and a["sort"] == "", name
        assert {r["attribute"]: r["state"] for r in a["rows"]}["windows:tool"] == "na", name


def test_its_parts_each_said_alone_the_plugin_staying():
    pc = machines.WINDOWS["this-pc"][1]
    a, states = _judged(pc, tools={"npcap": True})
    assert a["met"] is True and states == {"internet": "met", "windows:tool": "met", "linux:tool": "na"}
    a, states = _judged(pc, tools={"npcap": False})
    assert a["met"] is True and a["sort"] == ""  # its part alone: the tab draws the hosts a firewall recorded
    assert states == {"internet": "met", "windows:tool": "unmet", "linux:tool": "na"}
    offline = {"nlm": 0x1, "probing": True, "proxy": "", "sunk": "", "why": ""}  # NCSI: no internet
    a, states = _judged(pc, tools={"npcap": True}, internet=offline,
                        readings=[[1763419200.0, "no"], [1763419230.0, "no"]])  # two readings 30 s apart
    assert a["met"] is True and a["sort"] == ""  # the GeoIP file kept and a place set still place everything
    assert states == {"internet": "unmet", "windows:tool": "met", "linux:tool": "na"}
    said = {r["attribute"]: r for r in a["rows"]}["internet"]
    assert said["strength"] == "part" and "GeoIP" in said["words"]


def test_libpcaps_part_said_alone_on_a_linux_the_plugin_staying():
    for tools, state in (({"libpcap": True}, "met"), ({"libpcap": False}, "unmet"), ({}, "unknown")):
        facts = machines.facts_of("ubuntu-26.04")
        facts["tools"] = tools
        a = needs.judge(needs.declared(WorldWideWebPlugin), facts)
        assert a["met"] is True and a["sort"] == "", tools  # its part alone: the tab draws the hosts recorded
        assert {r["attribute"]: r["state"] for r in a["rows"]}["linux:tool"] == state, tools
