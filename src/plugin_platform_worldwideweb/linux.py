"""What the World Wide Web tab attaches to on Linux, moved word for word from plugin-platform-firewall-linux 0.12.0's
apis.py (the tab was that plugin's until liminal-libs 1.105.0): libpcap, through which the library's capture reads the
packets at this machine's adapter; DB-IP's Lite City and ASN Lite files, which place them; OpenDNS's and Google's name
servers, asked for this network's public address; and the sources of the globe's layers (OpenStreetMap through the
Overpass API, Wikidata, EMODnet, the Internet Topology Zoo, OurAirports, GeoNames). Each card's pages were read on the
dates its VERIFIED constants give, by that plugin's builds; none was read again for this move."""
from __future__ import annotations

from liminal_libs.machines import geosources
from liminal_libs.sources.apis import Api, Area, Call, Link

WORLD_VERIFIED = "2026-11-15"  # the World Wide Web tab's cards (0.8.0): every address on them read on this day
MAN7 = "https://man7.org/linux/man-pages/"
DEBIAN = "https://manpages.debian.org/unstable/"
SYSTEMD = "https://www.freedesktop.org/software/systemd/man/latest/"
PCAP = "https://www.tcpdump.org/manpages/"
DBIP = "https://db-ip.com/"
READER = "https://github.com/maxmind/MaxMind-DB-Reader-python"
READER_DOCS = "https://maxminddb.readthedocs.io/"
NSLOOKUP = DEBIAN + "bind9-dnsutils/nslookup.1.en.html"
AMBIENT = SYSTEMD + "systemd.exec.html#AmbientCapabilities="  # a unit's ambient capabilities (systemd.exec(5))
VENV = "https://docs.python.org/3/library/venv.html"  # python3 -m venv --copies: a copy of Python of the platform's own

# -- what the World Wide Web tab downloads and asks (0.8.0): the library's Firewall base reads these off the plugin ------
# this month's GeoIP file, DB-IP's IP to City Lite in MaxMind DB form: {year} and {month} filled in by the library
# (dbip-city-lite-2026-11.mmdb.gz), last month's tried when this month's is not out yet; downloaded only on the user's word
GEOIP_URL = "https://download.db-ip.com/free/dbip-city-lite-{year}-{month}.mmdb.gz"

GEOIP_LICENCE = (  # DB-IP's own terms (db-ip.com/db/lite.php), in plain words, shown before the download and accepted
    "DB-IP's IP to City Lite database is licensed under the Creative Commons Attribution 4.0 International License "
    "(CC BY 4.0). You may use, share and adapt it for any purpose, even commercially, provided you credit DB-IP.com for "
    "the data, with a link back to db-ip.com on every page that shows or uses its results: this tab shows \"IP "
    "Geolocation by DB-IP\", linked, wherever its places are. It is DB-IP's free subset of its paid data, updated "
    "monthly, with reduced accuracy. The download is about 60 MB (about 121 MB unpacked), and one copy is kept on this "
    "machine.")

# liminal-libs 1.75.0: the ASN file beside it, DB-IP's IP to ASN Lite in MaxMind DB form ({year} and {month} filled in
# by the library), downloaded only on the user's word: each network's AS number and organisation
GEOIP_ASN_URL = "https://download.db-ip.com/free/dbip-asn-lite-{year}-{month}.mmdb.gz"

GEOIP_ASN_LICENCE = (  # DB-IP's own terms for it (db-ip.com/db/download/ip-to-asn-lite, read 2026-11-22), in plain words
    "DB-IP's IP to ASN Lite database is licensed under the Creative Commons Attribution 4.0 International License "
    "(CC BY 4.0). You may use, share and adapt it for any purpose, even commercially, provided you credit DB-IP.com for "
    "the data, with a link back to db-ip.com on every page that shows or uses its results: this tab shows \"IP "
    "Geolocation by DB-IP\", linked, wherever its networks are. It is updated monthly. The download is about 5 MB "
    "(9.2 MB unpacked, 485,292 ranges), and one copy is kept on this machine, beside the GeoIP file.")
ATTRIBUTION = {"text": "IP Geolocation by DB-IP", "url": "https://db-ip.com"}  # DB-IP's own link, as its terms give it

# 0.12.0 (liminal-libs 1.101.0, Monday list item 20; the user, 2026-11-19: "add a way to download different GEOIP
# sources"): the GeoIP sources the World Wide Web tab offers, places and networks chosen apart, the first the default
# (machines/geosources.py reads each dict; every host, licence and credit is named here, never in the library). DB-IP's
# two files are GEOIP_URL and GEOIP_ASN_URL above, in the same folders; each acceptance is kept in your own login store
# (licence-dbip-lite and licence-dbip-asn-lite) when you ask from the platform's page. IPinfo Lite, for networks, is
# named and not offered (the user, 2026-11-25: each source offered only after their yes): its row says it waits for your
# word, no button, no key asked, nothing downloaded. The Windows firewall plugin names the same dicts in the same words
# (its CITY_LITE_LICENCE and ASN_LITE_LICENCE, each with the line pointing to the full licence), and both plugins' tests
# pin their digest.
CC_BY_URL = "https://creativecommons.org/licenses/by/4.0/"
CC_BY_SA_URL = "https://creativecommons.org/licenses/by-sa/4.0/"

DBIP_CITY_WORDS = (
    "DB-IP's IP to City Lite is free under the Creative Commons Attribution 4.0 International licence (CC BY 4.0, "
    "creativecommons.org/licenses/by/4.0): it may be used, shared and changed for any purpose, as long as DB-IP is "
    "credited. So wherever its places are shown, this page says \"IP Geolocation by DB-IP\" with a link to db-ip.com. "
    "It comes as it is, with no warranty, and its places are approximate. The download is about 60 MB (about 121 MB "
    "unpacked); DB-IP puts out a new one each month. "
    + geosources.pointer(CC_BY_URL)
)

DBIP_ASN_WORDS = (
    "DB-IP's IP to ASN Lite is free under the Creative Commons Attribution 4.0 International licence (CC BY 4.0, "
    "creativecommons.org/licenses/by/4.0): it may be used, shared and changed for any purpose, as long as DB-IP is "
    "credited. So wherever its networks are shown, this page says \"IP Geolocation by DB-IP\" with a link to "
    "db-ip.com. It comes as it is, with no warranty. The download is about 5 MB (9.2 MB unpacked, 485,292 ranges); "
    "DB-IP puts out a new one each month. "
    + geosources.pointer(CC_BY_URL)
)
IPINFO_LITE = "https://ipinfo.io/data/ipinfo_lite.mmdb"  # the token goes in its query, the only way IPinfo's pages show

IPINFO_LITE_LICENCE = (
    "IPinfo Lite is free under the Creative Commons Attribution-ShareAlike 4.0 International licence (CC BY-SA 4.0), "
    "for commercial use too: it may be used, shared and changed for any purpose, as long as IPinfo is credited and what "
    "is shared of it, changed or not, is shared under the same licence. So wherever its networks are shown, this page "
    "says \"IP address data powered by IPinfo\" with a link to ipinfo.io. It comes as it is, with no warranty. It needs "
    "a free IPinfo account: its token is read from your own login store during the download and sent to ipinfo.io in "
    "the download's address alone. The file is about 24 MB, not packed; IPinfo puts out a new one every day, ten "
    "downloads a day per address, and an update is offered here a week after the file installed was built. "
    + geosources.pointer(CC_BY_SA_URL)
)

GEOIP_SOURCES = (
    {"id": "dbip", "title": "DB-IP Lite", "maker": "DB-IP", "hosts": ["download.db-ip.com"], "files": [
        {"role": "places", "title": "DB-IP IP to City Lite", "url": GEOIP_URL, "packing": "mmdb.gz",
         "size": "about 60 MB (about 121 MB unpacked)",
         "licence": {"words": DBIP_CITY_WORDS, "name": "CC BY 4.0", "pair": "dbip-lite", "version": "CC BY 4.0",
                     "url": CC_BY_URL},
         "credit": ATTRIBUTION},
        {"role": "networks", "title": "DB-IP IP to ASN Lite", "url": GEOIP_ASN_URL, "packing": "mmdb.gz",
         "size": "about 5 MB (9.2 MB unpacked)",
         "licence": {"words": DBIP_ASN_WORDS, "name": "CC BY 4.0", "pair": "dbip-asn-lite", "version": "CC BY 4.0",
                     "url": CC_BY_URL},
         "credit": ATTRIBUTION}]},
    {"id": "ipinfo", "title": "IPinfo Lite", "maker": "IPinfo", "hosts": ["ipinfo.io"],
     "keys": {"IPINFO_TOKEN": "token"}, "sends": "query", "query": "token", "offered": False, "files": [
         {"role": "networks", "title": "IPinfo Lite", "url": IPINFO_LITE, "packing": "mmdb", "shape": "ipinfo-lite",
          "stem": "ipinfo-lite", "size": "about 24 MB", "sent_on": ["dl.assets.ipinfo.io", "dl.ipinfo.io"],
          "checksum": "ipinfo-checksums", "checksum_url": IPINFO_LITE + "/checksums", "every_days": 7,
          "licence": {"words": IPINFO_LITE_LICENCE, "name": "CC BY-SA 4.0", "pair": "ipinfo-lite",
                      "version": "CC BY-SA 4.0", "url": CC_BY_SA_URL},
          "credit": {"text": "IP address data powered by IPinfo", "url": "https://ipinfo.io"}}]},
)

# the name servers asked for this network's public address, which the GeoIP file places as home when the user set no
# place of their own: each answers with the asker's own address, and the question names no other machine. (the name, its
# type, the server asked directly, whose), split by the server's IP version: an IPv6 address is asked over IPv6. The
# hw-stats plugin asks the same ones (its network.PUBLIC_SERVERS). The library asks each by its absolute name, a trailing
# dot added (world.servers_of, liminal-libs 1.55.0: myip.opendns.com.), so no search domain of this machine's goes with it.
PUBLIC_DNS = (
    ("myip.opendns.com", "a", "208.67.222.222", "OpenDNS"),  # resolver1.opendns.com: an A record of the asker's address
    ("o-o.myaddr.l.google.com", "txt", "216.239.32.10", "Google"),  # ns1.google.com: its text record holds it
    ("myip.opendns.com", "aaaa", "2620:119:35::35", "OpenDNS"),
    ("o-o.myaddr.l.google.com", "txt", "2001:4860:4802:32::a", "Google"),
)

# -- the World Wide Web tab's (0.8.0) ------------------------------------------------------------------------------------
CAPTURE = Api(
    name="libpcap (packet capture)",
    maker="the Tcpdump Group",
    about=("libpcap, the packet capture library tcpdump and Wireshark are built on: an adapter opened, a filter compiled "
           "and set, each packet read as it arrives, before nftables and iptables decide (a connection they drop still "
           "shows as its first packet arriving). On Linux it reads through the kernel's packet sockets. What an XDP "
           "program drops never reaches it: XDP runs before those sockets, so its drops are not seen at all. The "
           "library's capture.py calls the system's libpcap by ctypes, with no package between. The World "
           "Wide Web tab watches every TCP and UDP packet, IPv4 and IPv6, at the adapter of this machine's way out, the "
           "headers alone, only while the tab is shown and for 20 s after; only counts are kept, in memory. On the Linux "
           "the platform runs on only: inside a WSL distribution its own adapter (none at all under WSL 1, which gives "
           "libpcap no adapter to open); on Windows and macOS nothing is opened."),
    kind="sdk",
    base=("the system's libpcap (libpcap0.8 on Debian and Ubuntu; libpcap on Fedora, Arch and Alpine), through ctypes "
          "(the library's capture.py)"),
    version="libpcap 1.10 (1.10.7, of 2026-09-05, the newest stable; 1.11.0 in testing); every call used is in all of 1.x",
    auth=("root, or CAP_NET_RAW alone (all a capture that is not promiscuous needs), given by an administrator to the "
          "platform alone: AmbientCapabilities=CAP_NET_RAW in its system unit, or setcap cap_net_raw=ep on a copy of "
          "Python that is its own (python3 -m venv --copies, chmod 0750); never to the system's Python, which every "
          "program and every user runs, never CAP_NET_ADMIN, the right to rewrite the firewall, and never a password "
          "asked here"),
    limits="",
    costs="",
    links=(
        Link("tcpdump and libpcap", "https://www.tcpdump.org/", "docs"),
        Link("pcap(3PCAP)", PCAP + "pcap.3pcap.html", "reference"),
        Link("pcap-filter(7)", PCAP + "pcap-filter.7.html", "reference"),
        Link("pcap-linktype(7)", PCAP + "pcap-linktype.7.html", "reference"),
        Link("packet(7): Linux's packet sockets", MAN7 + "man7/packet.7.html", "reference"),
        Link("capabilities(7): CAP_NET_RAW", MAN7 + "man7/capabilities.7.html", "auth"),
        Link("systemd.exec(5): AmbientCapabilities=", AMBIENT, "auth"),
        Link("setcap(8)", MAN7 + "man8/setcap.8.html", "tool"),
        Link("venv: a copy of Python of its own (--copies)", VENV, "tool"),
        Link("libpcap's changes", "https://github.com/the-tcpdump-group/libpcap/blob/master/CHANGES", "changelog"),
        Link("libpcap's source", "https://github.com/the-tcpdump-group/libpcap", "source"),
    ),
    areas=(
        Area("Adapters", "the devices packets can be read from, and their addresses", PCAP + "pcap_findalldevs.3pcap.html",
             covered=("the adapter holding this machine's way-out address; every adapter's addresses (this machine's own) "
                      "to tell what came in from what went out, read again every 30 s while watching")),
        Area("Opening a capture", "an adapter opened, how much of each packet kept, promiscuous or not",
             PCAP + "pcap_open_live.3pcap.html",
             covered="the headers alone (128 bytes of each packet), not in promiscuous mode: this machine's own traffic"),
        Area("Filters", "BPF filters compiled from words and set in the kernel", PCAP + "pcap-filter.7.html",
             covered="(tcp or udp): every TCP and UDP packet, to and from any of this machine's addresses"),
        Area("Reading packets", "each packet as it arrives, with its time and its length", PCAP + "pcap_next_ex.3pcap.html",
             covered=("each packet's addresses, ports, TCP flags, IP version and size; read without blocking, its socket "
                      "waited on 150 ms at most, so watching stops soon after the tab is left")),
        Area("Link-layer headers", "what an adapter's packets begin with (Ethernet, Linux's cooked header, raw IP)",
             PCAP + "pcap-linktype.7.html", covered="where each packet's IP header starts"),
        Area("The right to capture", "root, or a program given CAP_NET_RAW (a capture that is not promiscuous needs no more)",
             MAN7 + "man7/capabilities.7.html",
             covered=("said only when libpcap says the right is missing and the platform is not root: how an "
                      "administrator gives CAP_NET_RAW alone to the platform alone (its system unit's AmbientCapabilities=, "
                      "or setcap on a copy of Python that is its own), never to the system's Python; as root, what else "
                      "may forbid packet sockets (a container, AppArmor, SELinux); no password asked")),
        Area("Packet sockets", "AF_PACKET, which libpcap reads through on Linux (TPACKET_V3 rings)",
             MAN7 + "man7/packet.7.html"),
        Area("Statistics", "the packets received, and those the kernel dropped for want of room", PCAP + "pcap_stats.3pcap.html"),
        Area("Writing a capture", "packets saved to a file Wireshark reads", PCAP + "pcap_dump_open.3pcap.html"),
        Area("The newer way to open", "pcap_create, then options (buffer size, immediate mode, time stamps), then pcap_activate",
             PCAP + "pcap_create.3pcap.html"),
    ),
    calls=(
        Call("pcap_findalldevs", "every capture device and its addresses", "Adapters",
             used="the adapter holding this machine's way-out address, and this machine's own addresses",
             docs=PCAP + "pcap_findalldevs.3pcap.html"),
        Call("pcap_freealldevs", "the device list freed", "Adapters", used="once the adapter is found",
             docs=PCAP + "pcap_findalldevs.3pcap.html"),
        Call("pcap_open_live", "a device opened for capture", "Opening a capture",
             used="the tab's capture: 128 bytes of each packet, not promiscuous", docs=PCAP + "pcap_open_live.3pcap.html"),
        Call("pcap_compile", "a filter compiled", "Filters", used="(tcp or udp)", docs=PCAP + "pcap_compile.3pcap.html"),
        Call("pcap_setfilter", "the filter set", "Filters", used="the same", docs=PCAP + "pcap_setfilter.3pcap.html"),
        Call("pcap_freecode", "the compiled filter freed", "Filters", used="once it is set", docs=PCAP + "pcap_freecode.3pcap.html"),
        Call("pcap_datalink", "the link-layer header type", "Link-layer headers", used="where each packet's IP header starts",
             docs=PCAP + "pcap_datalink.3pcap.html"),
        Call("pcap_setnonblock", "a capture read without blocking", "Reading packets",
             used="so a read waits on its socket no longer than its timeout", docs=PCAP + "pcap_setnonblock.3pcap.html"),
        Call("pcap_get_selectable_fd", "the capture's socket, to wait on with poll", "Reading packets",
             used="waited on for 150 ms at most before each read", docs=PCAP + "pcap_get_selectable_fd.3pcap.html"),
        Call("pcap_next_ex", "the next packet", "Reading packets", used="each packet while the tab is watched",
             docs=PCAP + "pcap_next_ex.3pcap.html"),
        Call("pcap_geterr", "the last error in words", "Reading packets", used="why packets could not be watched, said on the tab",
             docs=PCAP + "pcap_geterr.3pcap.html"),
        Call("pcap_close", "the capture closed", "Opening a capture",
             used="20 s after the tab was last shown, and when the plugin is detached", docs=PCAP + "pcap_close.3pcap.html"),
        Call("pcap_loop", "packets handed to a callback", "Reading packets", docs=PCAP + "pcap_loop.3pcap.html"),
        Call("pcap_stats", "the packets received and dropped", "Statistics", docs=PCAP + "pcap_stats.3pcap.html"),
        Call("pcap_dump_open", "a capture file opened for writing", "Writing a capture", docs=PCAP + "pcap_dump_open.3pcap.html"),
        Call("pcap_create", "a capture handle made, not yet active", "The newer way to open", docs=PCAP + "pcap_create.3pcap.html"),
        Call("pcap_activate", "a handle made by pcap_create activated", "The newer way to open",
             docs=PCAP + "pcap_activate.3pcap.html"),
        # the two ways the tab gives an administrator (world.capture_help), never made from here
        Call("AmbientCapabilities=CAP_NET_RAW",
             ("CAP_NET_RAW given to what a systemd unit starts: under [Service] of the platform's system unit "
              "(liminal-platform-boot.service, the Linux administration plugin's boot service), the platform and the "
              "programs it runs have it, and no one else"),
             "The right to capture", docs=AMBIENT, writes=True),
        Call("setcap cap_net_raw=ep <the platform's own python>",
             ("CAP_NET_RAW given to whoever runs that file: a copy of Python that is the platform's own (python3 -m venv "
              "--copies, chmod 0750, its group the platform's), never the system's; it lasts until the file is written "
              "again (python3 -m venv --upgrade copies it anew, without the right, and the tab then says so again)"),
             "The right to capture", docs=MAN7 + "man8/setcap.8.html", writes=True),
    ),
    verified=WORLD_VERIFIED,
)

DBIP_LITE = Api(
    name="DB-IP Lite City (GeoIP)",
    maker="DB-IP",
    about=("DB-IP's free IP to City Lite database: every IPv4 and IPv6 range with its continent, country, region, city and "
           "an approximate latitude and longitude, a subset of DB-IP's paid data with reduced accuracy, updated monthly, "
           "under the Creative Commons Attribution 4.0 International License. The World Wide Web tab downloads this "
           "month's file in MaxMind DB form (about 60 MB, 121 MB unpacked) only when you accept its licence on the tab, "
           "keeps one copy in the data folder, and looks each network up in it on this machine with the maxminddb "
           "package: no address is sent anywhere. \"IP Geolocation by DB-IP\", linked to db-ip.com, is shown wherever "
           "places are."),
    kind="feed",
    base=("https://download.db-ip.com/free/dbip-city-lite-<year>-<month>.mmdb.gz, kept in the data folder's geoip/ and "
          "read there"),
    version="the November 2026 file (7,777,816 ranges; MaxMind DB format 2.0), read with maxminddb 3.2.0",
    auth="none: no account and no key; its licence is accepted on the tab before the download",
    limits=("one file a month; downloaded only when you ask, one download at a time, and not again while that month's file "
            "is installed"),
    costs="",
    links=(
        Link("IP to City Lite", DBIP + "db/download/ip-to-city-lite", "docs"),
        Link("The City Lite file's MMDB fields", DBIP + "db/format/ip-to-city-lite/mmdb.html", "reference"),
        Link("DB-IP's databases", DBIP + "db/", "docs"),
        Link("The Lite databases: licence and attribution", DBIP + "db/lite.php", "terms"),
        Link("Creative Commons Attribution 4.0 International", "https://creativecommons.org/licenses/by/4.0/", "terms"),
        Link("The MaxMind DB format", "https://maxmind.github.io/MaxMind-DB/", "spec"),
        Link("maxminddb, the reader", READER_DOCS, "sdk"),
        Link("maxminddb's source", READER, "source"),
        Link("maxminddb's changes", READER + "/blob/main/HISTORY.rst", "changelog"),
        Link("maxminddb on PyPI", "https://pypi.org/project/maxminddb/", "tool"),
    ),
    areas=(
        Area("IP to City Lite", "each range's continent, country, region, city and approximate latitude and longitude",
             DBIP + "db/download/ip-to-city-lite",
             covered="each public network's place: drawn on the globe, and its country and city in the Places table"),
        Area("The monthly download", "this month's file, gzipped, updated monthly; no account", DBIP + "db/download/ip-to-city-lite",
             covered=("downloaded on your word once its licence is accepted (last month's when this month's is not out "
                      "yet), as a job whose progress shows in the plugin's panel and which stops by itself after 30 "
                      "minutes; over https from download.db-ip.com alone, a redirect anywhere else refused; unpacked into "
                      "the data folder in place of the older copy; Update… offered once the file installed is older than "
                      "this month")),
        Area("The licence and attribution", "CC BY 4.0: free to use, crediting DB-IP with a link back wherever its results are shown",
             DBIP + "db/lite.php",
             covered=("shown before the download and accepted in so many words, the acceptance kept in your own login "
                      "store when you ask from the platform's page (licence-dbip-lite, licence-dbip-asn-lite; 0.12.0); "
                      "\"IP Geolocation by DB-IP\" linked beside the places")),
        Area("The MMDB file", ("a MaxMind DB 2.0 search tree of networks; each record's city.names, location, "
                               "country.iso_code, continent and subdivisions"), DBIP + "db/format/ip-to-city-lite/mmdb.html",
             covered=("read with maxminddb, memory-mapped, never read whole into memory, and mapped only while the tab is "
                      "watched (let go once watching stops, mapped again at its next ask); the last 4096 answers kept, "
                      "each cut short; the local network's addresses never looked up")),
        Area("IP to Country Lite", "each range's country alone (732,796 ranges)", DBIP + "db/download/ip-to-country-lite"),
        Area("IP to ASN Lite", "each range's AS number and organisation (485,292 ranges)", DBIP + "db/download/ip-to-asn-lite",
             covered="each network's AS number and operator, in the hop table and with the places: read on this PC from the data folder's geoip/asn/, beside the GeoIP file, memory-mapped as it is"),
        Area("The CSV files", "the same data as CSV (City Lite's is 660 MB unpacked)", DBIP + "db/download/ip-to-city-lite"),
        Area("The lookup API", "an address's place asked of DB-IP's servers; never asked here, for it would send the address away",
             DBIP + "api/doc.php"),
        Area("The paid databases", "DB-IP's full data: location, ISP and more, more accurate", DBIP + "db/"),
    ),
    calls=(
        Call("GET https://download.db-ip.com/free/dbip-city-lite-<year>-<month>.mmdb.gz", "a month's City Lite file, gzipped",
             "The monthly download",
             used=("Download… and Update… in the GeoIP sources table (0.12.0; Install the GeoIP file… before), on your "
                   "word, as a job: this month's, then last month's on a 404; https on every hop, from download.db-ip.com alone"),
             docs=DBIP + "db/download/ip-to-city-lite"),
        Call("GET https://download.db-ip.com/free/dbip-city-lite-<year>-<month>.csv.gz", "the same as CSV", "The CSV files",
             docs=DBIP + "db/download/ip-to-city-lite"),
        Call("GET https://download.db-ip.com/free/dbip-country-lite-<year>-<month>.mmdb.gz", "a month's Country Lite file",
             "IP to Country Lite", docs=DBIP + "db/download/ip-to-country-lite"),
        Call("GET https://download.db-ip.com/free/dbip-asn-lite-<year>-<month>.mmdb.gz", "a month's ASN Lite file",
             "IP to ASN Lite", used="Download… and Update… in the GeoIP sources table (0.12.0; Install the ASN file… before), once you accept its licence, run by the platform as a job: this month's, else last month's; https on every hop, from download.db-ip.com alone", docs=DBIP + "db/download/ip-to-asn-lite"),
        Call("maxminddb.open_database(<file>, MODE_MMAP_EXT)", "the file opened, memory-mapped by the C extension",
             "The MMDB file", used="the file opened for lookups (MODE_MMAP, pure Python, without the extension); a download checked",
             docs=READER_DOCS),
        Call("Reader.get(<address>)", "an address's record", "The MMDB file", used="each public network's place", docs=READER),
        Call("Reader.get_with_prefix_len(<address>)", "a record and its network's prefix length", "The MMDB file",
             used="a download checked: its search tree leads to a record", docs=READER),
        Call("Reader.metadata()", "the file's build time, IP version, record size and node count", "The MMDB file",
             used="the file's date (Update… once it is older than this month), and a download checked", docs=READER_DOCS),
        Call("maxminddb.open_database(<file>, MODE_MEMORY)", "the whole file read into memory", "The MMDB file",
             docs=READER_DOCS),
        Call("GET api.db-ip.com/v2/<key>/<address>", "an address's place, asked of DB-IP", "The lookup API",
             docs=DBIP + "api/doc.php"),
    ),
    verified=WORLD_VERIFIED,
)

OPENDNS = Api(
    name="OpenDNS (myip.opendns.com)",
    maker="Cisco (OpenDNS)",
    about=("OpenDNS's resolvers answer the name myip.opendns.com, asked of them directly, with the asker's own public "
           "address: an A record over IPv4, an AAAA record over IPv6. The World Wide Web tab asks resolver1 "
           "(208.67.222.222, and 2620:119:35::35 over IPv6) for this network's public address, which the GeoIP file "
           "places as this machine's home on the globe when you set no place of your own: only once a GeoIP file is "
           "installed, once while the plugin is attached, and again 15 minutes after none was given. The name is asked "
           "as an absolute one (myip.opendns.com., a trailing dot), so none of this machine's search domains is added to "
           "it. The question names no other machine: no peer's address is sent. OpenDNS documents its resolvers, not "
           "this name."),
    kind="dns",
    base=("nslookup -type=a -timeout=3 -retry=1 myip.opendns.com. 208.67.222.222; -type=aaaa at 2620:119:35::35 (BIND's "
          "nslookup: dnsutils on Debian and Ubuntu, bind-utils on Fedora, bind-tools on Arch and Alpine; without it the "
          "tab says so and asks nothing)"),
    version="OpenDNS's public resolvers (208.67.222.222, 208.67.220.220)",
    auth="none: a public DNS question",
    limits=("none published; the tab asks at most once an IP version while the plugin is attached, and again 15 minutes "
            "after none was given"),
    costs="",
    links=(
        Link("OpenDNS's setup guide (its resolvers' addresses)", "https://www.opendns.com/setupguide/", "guide"),
        Link("OpenDNS", "https://www.opendns.com/", "docs"),
        Link("OpenDNS's support", "https://www.opendns.com/support/", "guide"),
        Link("Cisco Umbrella's status", "https://status.umbrella.cisco.com/", "status"),
        Link("OpenDNS's terms", "https://www.opendns.com/consumer-terms/", "terms"),
        Link("OpenDNS's privacy policy", "https://www.opendns.com/privacy-policy/", "terms"),
        Link("nslookup(1)", NSLOOKUP, "tool"),
    ),
    areas=(
        Area("The asker's own address", "myip.opendns.com, answered with the address the question came from",
             "https://www.opendns.com/setupguide/", covered="this network's public IPv4 and IPv6 address: home on the globe"),
        Area("Its resolvers", "public resolvers anyone may use, with filtering for accounts", "https://www.opendns.com/setupguide/"),
        Area("FamilyShield", "resolvers that block adult content (208.67.222.123, 208.67.220.123)", "https://www.opendns.com/setupguide/"),
        Area("Accounts and filtering", "a network's own filtering, set up on its dashboard", "https://www.opendns.com/support/"),
    ),
    calls=(
        # as the library asks them (dns.public_address: each answer waited for 3 s, once more if none; the name absolute)
        Call("nslookup -type=a -timeout=3 -retry=1 myip.opendns.com. 208.67.222.222", "the asker's IPv4 address",
             "The asker's own address", used="this network's public IPv4 address (asked first)",
             docs="https://www.opendns.com/setupguide/"),
        Call("nslookup -type=aaaa -timeout=3 -retry=1 myip.opendns.com. 2620:119:35::35",
             "the asker's IPv6 address, asked over IPv6", "The asker's own address",
             used="this network's public IPv6 address, when no IPv4 one was given"),
        Call("nslookup <name> 208.67.222.222", "any name resolved by OpenDNS", "Its resolvers",
             docs="https://www.opendns.com/setupguide/"),
    ),
    verified=WORLD_VERIFIED,
)

GOOGLE = Api(
    name="Google's name servers (o-o.myaddr.l.google.com)",
    maker="Google",
    about=("Google's own name servers (ns1.google.com) answer the text record of o-o.myaddr.l.google.com with the address "
           "the question came from. The World Wide Web tab asks them for this network's public address when OpenDNS gives "
           "none, as the home of this machine on the globe; the name is asked as an absolute one (a trailing dot), and "
           "the question names no other machine. Google documents no page for this name; its Public DNS pages, linked "
           "here, cover its DNS service and its terms."),
    kind="dns",
    base=("nslookup -type=txt -timeout=3 -retry=1 o-o.myaddr.l.google.com. 216.239.32.10 (ns1.google.com; "
          "2001:4860:4802:32::a over IPv6; BIND's nslookup)"),
    version="Google's authoritative servers for google.com",
    auth="none: a public DNS question",
    limits="none published; asked only when OpenDNS gives no public address",
    costs="",
    links=(
        Link("Google Public DNS", "https://developers.google.com/speed/public-dns", "docs"),
        Link("Google Public DNS: frequently asked questions", "https://developers.google.com/speed/public-dns/faq", "guide"),
        Link("Google Public DNS: DNS over HTTPS (JSON)", "https://developers.google.com/speed/public-dns/docs/doh/json", "reference"),
        Link("Google Public DNS's terms", "https://developers.google.com/speed/public-dns/terms", "terms"),
        Link("Google Public DNS's privacy", "https://developers.google.com/speed/public-dns/privacy", "terms"),
        Link("nslookup(1)", NSLOOKUP, "tool"),
    ),
    areas=(
        Area("The asker's own address", "o-o.myaddr.l.google.com's text record, asked of ns1.google.com directly",
             covered="this network's public IPv4 and IPv6 address, when OpenDNS gives none: home on the globe"),
        Area("Google Public DNS", "the public resolvers (8.8.8.8, 8.8.4.4)", "https://developers.google.com/speed/public-dns/docs/using"),
        Area("DNS over HTTPS", "names resolved over HTTPS, as JSON too", "https://developers.google.com/speed/public-dns/docs/doh"),
    ),
    calls=(
        # as the library asks them (dns.public_address), as OpenDNS's are
        Call("nslookup -type=txt -timeout=3 -retry=1 o-o.myaddr.l.google.com. 216.239.32.10",
             "the asker's address, in a text record", "The asker's own address",
             used="this network's public IPv4 address, when OpenDNS gives none"),
        Call("nslookup -type=txt -timeout=3 -retry=1 o-o.myaddr.l.google.com. 2001:4860:4802:32::a",
             "the same, asked over IPv6", "The asker's own address",
             used="this network's public IPv6 address, when no IPv4 one was given and OpenDNS gives none"),
        Call("GET https://dns.google/resolve?name=<name>&type=<type>", "a name resolved over HTTPS, as JSON",
             "DNS over HTTPS", docs="https://developers.google.com/speed/public-dns/docs/doh"),  # where its address is given
    ),
    verified=WORLD_VERIFIED,
)

# -- the Netstat tab, the hosts database and the globe's internet infrastructure (0.9.0) -------------------------------
# The tab, the database and the globe's filters and layers are the library's Firewall base's (liminal-libs 1.65.0:
# sockets.py, hostbook.py, machines/netstat.py, machines/infrastructure.py). The tab reads the kernel's socket tables
# (PROCFS); what the globe's layers are downloaded from is this plugin's to name, since the library names no outside
# host: the data sets of INFRASTRUCTURE, each a plain dict of the library's infrastructure.DataSet keys (read by the
# base as Firewall.INFRASTRUCTURE: so an older library, which reads none, still loads this module), downloaded only on
# your click once its licence is accepted, as a job; and the cards of where they come from. Every address on the first
# four of these cards was read on NETSTAT_VERIFIED, the Topology Zoo's on GLOBE_VERIFIED (its repository, its licence
# and its records: progress/globe-research.md, nothing downloaded).
NETSTAT_VERIFIED = "2026-11-18"
GLOBE_VERIFIED = "2026-11-19"
OVERPASS = "https://overpass-api.de/api/interpreter"  # OpenStreetMap's data, through the public Overpass server
WDQS = "https://query.wikidata.org/sparql"  # Wikidata's query service
EMODNET_WFS = "https://ows.emodnet-humanactivities.eu/geoserver/emodnet/wfs"  # EMODnet Human Activities' WFS
OSM_WIKI = "https://wiki.openstreetmap.org/wiki/"
OVERPASS_DOC = "https://dev.overpass-api.de/overpass-doc/en/"  # the Overpass API's own manual, by its author
GEOSERVER_WFS = "https://docs.geoserver.org/latest/en/user/services/wfs/"  # the WFS EMODnet runs is GeoServer's
WDQS_MANUAL = "https://www.mediawiki.org/wiki/Wikidata_Query_Service/User_Manual"  # the query service's own
EMODNET_RECORD = "https://emodnet.ec.europa.eu/geonetwork/srv/api/records/39ebe289-410b-4a5d-88a4-51bfcde538de"
ZOO_REPO = "https://github.com/mroughan/InternetTopologyZoo"  # the Internet Topology Zoo's repository (CC BY 4.0)
ZOO_RAW = "https://raw.githubusercontent.com/mroughan/InternetTopologyZoo/main/"  # its files, as they are
ZOO_GML = ZOO_RAW + "gml.tar.gz"  # every network's map in GML, one gzipped tar: 348,613 bytes (2026-11-19)
ZOO_RECORD = "https://researchdata.edu.au/internet-topology-zoo-data-set/4045587"  # Adelaide University's record
ZOO_DOI = "https://doi.org/10.25909/30153949.v1"  # the data set's DOI (figshare)
NETZSCHLEUDER = "https://networks.skewed.de/net/internet_top_pop"  # its points of presence, as Netzschleuder keeps them
OSM_CREDIT = {"text": "© OpenStreetMap contributors", "url": "https://www.openstreetmap.org/copyright"}
WIKIDATA_CREDIT = {"text": "Wikidata", "url": "https://www.wikidata.org/wiki/Wikidata:Licensing"}

EMODNET_CREDIT = {"text": "EMODnet Human Activities; data originator Cogea Srl",
                  "url": "https://emodnet.ec.europa.eu/en/"}

ZOO_CREDIT = {"text": "Internet Topology Zoo (Knight, Nguyen, Falkner, Bowden, Roughan, IEEE JSAC 2011), Adelaide "
                      "University, CC BY 4.0", "url": ZOO_REPO}

ODBL = ("OpenStreetMap's data is free under the Open Database License 1.0 (opendatacommons.org/licenses/odbl/1-0): it "
        "may be copied, used and adapted as long as OpenStreetMap and its contributors are credited, and a "
        "changed copy passed on to others stays under the same licence. So wherever these features are drawn the "
        "page says \"© OpenStreetMap contributors\", linked to openstreetmap.org/copyright. It is what volunteers "
        "have mapped: incomplete in places, and it comes as it is.")

CC0 = ("Wikidata's structured data is in the public domain (Creative Commons Zero, "
       "creativecommons.org/publicdomain/zero/1.0): it may be used for anything and no credit is required; the page "
       "names Wikidata all the same. A place with no coordinates of its own is put where its seat or its town is, and "
       "it comes as it is.")

EMODNET_LICENCE = (
    "EMODnet's telecom cable routes are free under the Creative Commons Attribution 4.0 International licence "
    "(creativecommons.org/licenses/by/4.0): they may be copied, shared and adapted for any purpose, commercial uses "
    "included, as long as they are credited, the licence is linked and changes are said. Their record asks for these "
    "words: \"This data was downloaded from the EMODnet Portal (https://emodnet.ec.europa.eu/en/). The data originator "
    "is Cogea Srl.\" So wherever these routes are drawn the page says \"EMODnet Human Activities; data originator "
    "Cogea Srl\", linked to emodnet.ec.europa.eu, and the globe draws them thinned (no two vertices nearer than 0.02 "
    "degrees). They are the actual routes as six national sources gave them (Germany's BSH, Spain's CICA, France's "
    "SHOM and SIGCables, Malta's IOI-MOC, the United Kingdom's OGA); Dutch cables are withheld by their source for "
    "security, and the data comes as it is.")

ZOO_LICENCE = (
    "The Internet Topology Zoo's maps are free under the Creative Commons Attribution 4.0 International licence "
    "(creativecommons.org/licenses/by/4.0), as its repository's LICENSE and Adelaide University's record of it say: "
    "they may be copied, shared and adapted for any purpose, commercial uses included, as long as they are credited, "
    "the licence is linked and changes are said. So wherever its networks are drawn the page says \"Internet Topology "
    "Zoo (Knight, Nguyen, Falkner, Bowden, Roughan, IEEE JSAC 2011), Adelaide University, CC BY 4.0\", linked to its "
    "repository, and each network is named with the year of its map. What is changed: of each network only its newest "
    "map is drawn, from 2000 on, and of it only its own points of presence that have a place and the links between "
    "them, each drawn as the great circle between its two ends. These are logical links as the operators' public maps "
    "showed them about 2010 and 2011, placed at their cities: not the networks of today, nor the routes their fibre "
    "takes. The data comes as it is.")

OSM = {"format": "overpass", "url": OVERPASS, "source": "OpenStreetMap, through the Overpass API",
       "licence_name": "ODbL 1.0", "licence": ODBL, "credit": OSM_CREDIT}

# EMODnet's six telecom cable layers (its WFS's capabilities, read 2026-11-17: the power cables' three left out)
EMODNET_LAYERS = ("emodnet:bshcontiscables", "emodnet:cicacables", "emodnet:shomcables", "emodnet:sigcables",
                  "emodnet:maltacables", "emodnet:ukfibrecables")

# Each data set as the library reads it: its address and query, its download's size (an estimate, said as one), its
# licence's words (shown before the download and accepted in so many words) and its credit (beside every feature
# drawn), and `wait`, the seconds each socket operation of its download waits at most: the query's own time limit and a
# margin, for a server may be silent while a query runs (Overpass' [timeout:180] and [timeout:300]; the Wikidata Query
# Service's deadline of 60 s). The data sets are the same as the Windows firewall plugin's, in the same order (their
# digest pinned in both plugins' tests). The Overpass queries ask for tags alone (out tags), a point for each feature
# that is no line (center) and a line's geometry (geom): nothing about this machine or its traffic. A line on land on
# power poles (power=minor_line, local distribution: 6,394 of communication=line's 15,775, taginfo 2026-11-18) is left
# out, which leaves the lines most like backbones. Wikidata's data centres are asked with their kinds (P279*: colocation
# centres among them, 211 items against 168, a count of 2026-11-19). The Topology Zoo's archive is the file alone, its
# size as GitHub gave it (2026-11-19).
# liminal-libs 1.72.1: IANA's RDAP bootstrap files, IPv4 and IPv6: which registry holds an address, its routers'
# networks then looked up of that registry (the library's machines/lookups.py, within the registries' limits); named
# here, as every outside host is, never in the library
RDAP_BOOTSTRAP = ("https://data.iana.org/rdap/ipv4.json", "https://data.iana.org/rdap/ipv6.json")

# liminal-libs 1.73.0: what routers' names are read with (machines/names.py), drawn as layers too, each downloaded on
# the user's click with its size and its licence first
OURAIRPORTS_CSV = "https://davidmegginson.github.io/ourairports-data/airports.csv"  # 12.2 MB (2026-11-22)

OURAIRPORTS_LICENCE = ("OurAirports releases all of its data to the public domain: it may be used for any purpose, "
                       "with no permission needed, and comes with no guarantee of accuracy or fitness for use.")
OURAIRPORTS_CREDIT = {"text": "OurAirports", "url": "https://ourairports.com/data/"}
GEONAMES_CITIES = "https://download.geonames.org/export/dump/cities15000.zip"  # 3.2 MB (2026-11-22)

GEONAMES_LICENCE = ("GeoNames' data is free under the Creative Commons Attribution 4.0 licence: it may be used, "
                    "shared and adapted for any purpose, GeoNames credited as its source.")
GEONAMES_CREDIT = {"text": "GeoNames", "url": "https://www.geonames.org/"}

INFRASTRUCTURE = (
    {**OSM, "id": "osm-datacentres", "title": "Data centres", "size": 2_000_000, "wait": 210,
     "about": "about 5,000 sites, and its few exchange points",
     "query": '[out:json][timeout:180];(nwr["telecom"="data_center"];nwr["building"="data_center"];'
              'nwr["telecom"="internet_exchange"];);out tags center qt;'},
    # a submarine cable's telecom categories: the OSM wiki's own word for fibre (optical), the spellings mapped beside
    # it (taginfo, 2026-11-18: telephone 749, fibre_optic 366, fiber_optic 64, optical 5, telefon 2, telegraph,
    # communication and telephone/fibre_optic 1 each), telephone's and telegraph's; power, mooring, ferry, sensor and
    # the like are left out
    {**OSM, "id": "osm-cables", "title": "Submarine cables and landing stations", "size": 3_000_000, "wait": 210,
     "about": "about 1,200 cable ways and 60 landing stations",
     "query": '[out:json][timeout:180];(way["seamark:type"="cable_submarine"]'
              '["seamark:cable_submarine:category"~"^(fibre_optic|fiber_optic|optical|telephone|telegraph|telefon|'
              'communication|telephone/fibre_optic)$"];'
              'way["communication"="line"]["location"="underwater"];way["communication"="line"]["submarine"="yes"];);'
              'out tags geom qt;nwr["telecom"="cable_landing_station"];out tags center qt;'},
    {**OSM, "id": "osm-lines", "title": "Telecom lines on land (partial)", "size": 15_000_000, "wait": 330,
     "about": "about 13,000 ways, none on power poles; no country is complete",
     "query": '[out:json][timeout:300];(way["communication"="line"]["location"!="underwater"]["submarine"!="yes"]'
              '[!"power"];way["telecom"="line"];way["telecom"="cable"];);out tags geom qt;'},
    {"id": "wikidata", "title": "Exchange points, ground stations and teleports", "format": "sparql", "url": WDQS,
     "source": "Wikidata", "licence_name": "CC0", "licence": CC0, "credit": WIKIDATA_CREDIT, "size": 200_000,
     "wait": 90, "about": "about 340 places, some data centres among them",
     "query": 'SELECT DISTINCT ?item ?itemLabel ?kind ?coord ?operatorLabel WHERE { { VALUES ?kind { wd:Q1433061 '
              'wd:Q1349167 wd:Q10379228 } ?item wdt:P31 ?kind . } UNION { VALUES ?kind { wd:Q671224 } ?item '
              'wdt:P31/wdt:P279* ?kind . } OPTIONAL { ?item wdt:P625 ?own } OPTIONAL { ?item wdt:P159/wdt:P625 ?seat '
              '} OPTIONAL { ?item wdt:P131/wdt:P625 ?place } BIND(COALESCE(?own, ?seat, ?place) AS ?coord) '
              'FILTER(BOUND(?coord)) OPTIONAL { ?item wdt:P137 ?operator } SERVICE wikibase:label { '
              'bd:serviceParam wikibase:language "en" } }'},
    {"id": "emodnet-cables", "title": "Telecom cable routes in European waters", "format": "geojson",
     "url": EMODNET_WFS, "source": "EMODnet Human Activities, through its WFS", "licence_name": "CC BY 4.0",
     "licence": EMODNET_LICENCE, "credit": EMODNET_CREDIT, "size": 4_000_000, "wait": 120,
     "about": "actual routes in European waters, and French cables beyond, from six national sources",
     "query": "service=WFS&version=1.1.0&request=GetFeature&typeName=" + ",".join(EMODNET_LAYERS)
              + "&outputFormat=application/json&srsName=EPSG:4326"},
    {"id": "topology-zoo", "title": "Backbone networks, about 2010-2011", "format": "gml", "url": ZOO_GML,
     "source": "the Internet Topology Zoo (Adelaide University), through GitHub", "licence_name": "CC BY 4.0",
     "licence": ZOO_LICENCE, "credit": ZOO_CREDIT, "size": 348_613, "wait": 60,
     "about": ("261 maps of backbone networks (GÉANT, Internet2, ESnet, Sprint, NTT, Cogent and more), each network's "
               "newest drawn: logical links, not fibre")},
    # liminal-libs 1.73.0: the airports' codes and the cities routers' names are read with, drawn as layers too
    {"id": "ourairports", "title": "Airports and their codes", "format": "ourairports", "url": OURAIRPORTS_CSV,
     "source": "OurAirports, through its data's mirror on GitHub", "licence_name": "Public domain",
     "licence": OURAIRPORTS_LICENCE, "credit": OURAIRPORTS_CREDIT, "size": 12_800_000, "wait": 180,
     "about": "the world's large and medium airports with a three-letter code: routers' names are read with them"},
    {"id": "geonames-cities", "title": "Cities of the world", "format": "geonames", "url": GEONAMES_CITIES,
     "source": "GeoNames", "licence_name": "CC BY 4.0", "licence": GEONAMES_LICENCE, "credit": GEONAMES_CREDIT,
     "size": 3_400_000, "wait": 120,
     "about": "the cities of 15,000 people or more: named on the globe, and routers' names read with them"},
)

OVERPASS_API = Api(
    name="Overpass API",
    maker="the Overpass API's makers (Roland Olbricht), its public server run for OpenStreetMap's community",
    about=("Overpass answers queries of OpenStreetMap's data: every feature with the tags asked, with its point or its "
           "line. The globe's internet infrastructure asks it once a data set, on your click, after you accept "
           "OpenStreetMap's licence (ODbL 1.0): its data centres and exchange points, its submarine cables and their "
           "landing stations, its telecom lines on land (those on power poles left out). Each query asks for tags and "
           "places alone and says nothing "
           "about this machine or its traffic; the request carries the plugin's name and version as its User-Agent, "
           "nothing of yours. The answer is read on this machine, its points and lines kept in the data folder's "
           "infrastructure/ in place of an older copy, and the download itself is not kept. Its public servers are "
           "volunteers', busy at times (a 429 or a 504 is asked once more a minute later, then said), and their rules "
           "frown on apps leaning on them: nothing is asked by itself, and a data set is asked again only on your "
           "click. What volunteers mapped is incomplete in places."),
    kind="query",
    base=OVERPASS,
    version="Overpass API 0.7, its query language Overpass QL, answering in JSON",
    auth="none: no account and no key",
    limits=("about 10,000 requests and 1 GB of downloads a day for one user, by the public server's own rules; each "
            "query's own time limit ([timeout:180], [timeout:300]); busy at times"),
    costs="",
    links=(
        Link("Overpass API", OSM_WIKI + "Overpass_API", "docs"),
        Link("Overpass QL", OSM_WIKI + "Overpass_API/Overpass_QL", "reference"),
        Link("The Overpass API's manual", OVERPASS_DOC, "guide"),
        Link("Commons: the public servers' rules", OVERPASS_DOC + "preface/commons.html", "limits"),
        Link("The public server's own page", "https://overpass-api.de/", "docs"),
        Link("Tag: telecom=data_center", OSM_WIKI + "Tag:telecom%3Ddata_center", "reference"),
        Link("Tag: seamark:type=cable_submarine", OSM_WIKI + "Tag:seamark:type%3Dcable_submarine", "reference"),
        Link("Tag: telecom=cable_landing_station", OSM_WIKI + "Tag:telecom%3Dcable_landing_station", "reference"),
        Link("Key: communication", OSM_WIKI + "Key:communication", "reference"),
        Link("Telecoms", OSM_WIKI + "Telecoms", "guide"),
        Link("OpenStreetMap's copyright and licence", "https://www.openstreetmap.org/copyright", "terms"),
        Link("The Open Database License 1.0", "https://opendatacommons.org/licenses/odbl/1-0/", "terms"),
        Link("Attribution guidelines", "https://osmfoundation.org/wiki/Licence/Attribution_Guidelines", "terms"),
    ),
    areas=(
        Area("Queries", "the interpreter: Overpass QL's queries of OpenStreetMap's features by their tags",
             OSM_WIKI + "Overpass_API/Overpass_QL",
             covered=("three queries of tags, one a data set, asked on your click: data centres (telecom=data_center, "
                      "building=data_center) and exchange points (telecom=internet_exchange); submarine cables "
                      "(seamark:type=cable_submarine of the telecom categories: optical, fibre_optic and fiber_optic, "
                      "telephone, telegraph and their kin; communication=line under water) and landing stations "
                      "(telecom=cable_landing_station); telecom lines on land, those on power poles (power=*) left "
                      "out")),
        Area("JSON output", "[out:json]: each element with its tags, a centre point or a line's geometry",
             OSM_WIKI + "Overpass_API/Overpass_QL",
             covered="read on this machine: the points and lines kept, thinned and bounded, in the data folder"),
        Area("The server's status", "/api/status: the slots a client has now and when the next one frees",
             OVERPASS_DOC + "preface/commons.html"),
        Area("Other outputs", "XML, CSV and the counts of what a query finds", OSM_WIKI + "Overpass_API/Overpass_QL"),
        Area("Changes over time", "a query of the data as it was at a date, or of what changed between two",
             OSM_WIKI + "Overpass_API/Overpass_QL"),
    ),
    calls=(
        Call("GET /api/interpreter?data=<query>", "the features a query asks for", "Queries",
             used=("Download… on the World Wide Web tab's Internet infrastructure table, once a data set, on your "
                   "word once its licence is accepted, as a job the page may cancel; https on every hop, to this host "
                   "alone"),
             docs=OSM_WIKI + "Overpass_API"),
        Call("POST /api/interpreter", "the same query in the request's body", "Queries",
             docs=OSM_WIKI + "Overpass_API"),
        Call("GET /api/status", "this client's slots now", "The server's status",
             docs=OVERPASS_DOC + "preface/commons.html"),
    ),
    verified=NETSTAT_VERIFIED,
)

WIKIDATA = Api(
    name="Wikidata Query Service",
    maker="the Wikimedia Foundation",
    about=("Wikidata's SPARQL endpoint answers queries of its structured data. The globe asks it once, on your click: "
           "the internet exchange points, data centres (of every kind: colocation centres among them), ground stations "
           "and teleports Wikidata places (by their own coordinates, else their seat's or their place's), with their "
           "names and operators in English. Its data is "
           "in the public domain (CC0): no credit is required, and the globe names Wikidata all the same. The query "
           "says nothing about this machine; the request's User-Agent is the plugin's name and version alone, and a "
           "refusal for want of a contact in it is said in words (none is sent from here)."),
    kind="query",
    base=WDQS,
    version="SPARQL 1.1, its results as JSON (format=json)",
    auth="none: no account and no key",
    limits=("a hard deadline of 60 s a query; one client (its User-Agent and address) 60 s of processing time a "
            "minute and 30 queries in error a minute; a client without a good User-Agent may be blocked"),
    costs="",
    links=(
        Link("Wikidata Query Service: the user manual", WDQS_MANUAL, "docs"),
        Link("Wikidata's SPARQL query service", "https://www.wikidata.org/wiki/Wikidata:SPARQL_query_service", "guide"),
        Link("Query limits", "https://www.wikidata.org/wiki/Wikidata:SPARQL_query_service/query_limits", "limits"),
        Link("Wikidata's licensing", "https://www.wikidata.org/wiki/Wikidata:Licensing", "terms"),
        Link("The User-Agent policy",
             "https://foundation.wikimedia.org/wiki/Policy:Wikimedia_Foundation_User-Agent_Policy", "terms"),
        Link("SPARQL 1.1 Query Language", "https://www.w3.org/TR/sparql11-query/", "spec"),
        Link("The query service", "https://query.wikidata.org/", "console"),
        Link("Creative Commons Zero", "https://creativecommons.org/publicdomain/zero/1.0/", "terms"),
    ),
    areas=(
        Area("SPARQL queries", "Wikidata's items and statements asked with SPARQL, answered as JSON",
             "https://www.mediawiki.org/wiki/Wikidata_Query_Service/User_Manual",
             covered=("one query, on your click: items that are internet exchange points (Q1433061), data centres "
                      "(Q671224, and its subclasses through P279*), ground stations (Q1349167) or teleports "
                      "(Q10379228), each with its coordinates, its label and its operator's")),
        Area("Labels", "the label service: an item's name in the languages asked",
             "https://www.mediawiki.org/wiki/Wikidata_Query_Service/User_Manual", covered="names in English"),
        Area("The entity data", "an item's whole record as JSON, by its id",
             "https://www.mediawiki.org/wiki/Wikidata_Query_Service/User_Manual"),
        Area("Federated queries", "SERVICE clauses asking other SPARQL endpoints",
             "https://www.mediawiki.org/wiki/Wikidata_Query_Service/User_Manual"),
    ),
    calls=(
        Call("GET /sparql?format=json&query=<query>", "a query's results as JSON", "SPARQL queries",
             used=("Download… on the World Wide Web tab's Internet infrastructure table, once, on your word once its "
                   "licence is accepted, as a job the page may cancel; https on every hop, to this host alone"),
             docs="https://www.mediawiki.org/wiki/Wikidata_Query_Service/User_Manual"),
        Call("POST /sparql", "the same query in the request's body", "SPARQL queries",
             docs="https://www.mediawiki.org/wiki/Wikidata_Query_Service/User_Manual"),
        Call("GET https://www.wikidata.org/wiki/Special:EntityData/<id>.json", "one item's whole record",
             "The entity data", docs="https://www.mediawiki.org/wiki/Wikidata_Query_Service/User_Manual"),
    ),
    verified=NETSTAT_VERIFIED,
)

EMODNET = Api(
    name="EMODnet Human Activities (WFS)",
    maker="EMODnet, the European Commission's marine data network (its data originator Cogea Srl)",
    about=("EMODnet Human Activities serves its layers through a GeoServer WFS. The globe asks it once, on your click, "
           "after you accept its licence (CC BY 4.0): the telecom cables' actual routes in European waters, and "
           "French cables beyond, from six national sources (Germany's BSH, Spain's CICA, France's SHOM and SIGCables, "
           "Malta's IOI-MOC, the United Kingdom's OGA), as GeoJSON, longitude first. The request names its six "
           "layers and nothing about this machine; the answer is read here, its lines kept thinned in the data "
           "folder's infrastructure/, and credited as its record asks wherever they are drawn. Its power cables are "
           "not asked for."),
    kind="query",
    base=EMODNET_WFS,
    version="WFS 1.1.0 (its server offers 1.0.0 to 2.0.0), GetFeature answered as GeoJSON (application/json)",
    auth="none: no account and no key",
    limits="none named (its capabilities: Fees NONE, AccessConstraints NONE); served through Cloudflare",
    costs="",
    links=(
        Link("The cables' record (Cables, Telecommunication, Actual Routes)", EMODNET_RECORD, "docs"),
        Link("The WFS's capabilities", EMODNET_WFS + "?service=WFS&request=GetCapabilities", "reference"),
        Link("EMODnet Human Activities", "https://emodnet.ec.europa.eu/en/human-activities", "guide"),
        Link("The EMODnet portal", "https://emodnet.ec.europa.eu/en/", "docs"),
        Link("GeoServer's WFS", GEOSERVER_WFS, "reference"),
        Link("GeoServer's WFS: axis order", GEOSERVER_WFS + "axis_order/", "reference"),
        Link("GeoServer's WFS: output formats", GEOSERVER_WFS + "outputformats/", "reference"),
        Link("GeoServer's WFS reference", GEOSERVER_WFS + "reference/", "reference"),
        Link("Creative Commons Attribution 4.0 International", "https://creativecommons.org/licenses/by/4.0/", "terms"),
    ),
    areas=(
        Area("Features (GetFeature)", "a layer's features, in the output format and the axis order asked",
             GEOSERVER_WFS + "reference/",
             covered=("the six telecom cable layers in one request, as GeoJSON with srsName=EPSG:4326 (longitude "
                      "first), on your click: their LineString and MultiLineString parts drawn as cables")),
        Area("Capabilities", "what the service offers: its layers, their coordinates, its output formats",
             EMODNET_WFS + "?service=WFS&request=GetCapabilities"),
        Area("A layer's schema (DescribeFeatureType)", "a layer's properties and their types",
             GEOSERVER_WFS + "reference/"),
        Area("The maps (WMS)", "the same layers drawn as images", "https://emodnet.ec.europa.eu/en/human-activities"),
        Area("The record's files", "the routes as a shapefile and a geodatabase in one zip", EMODNET_RECORD),
        Area("The power cables", "the three power cable layers beside the telecom ones", EMODNET_RECORD),
    ),
    calls=(
        Call("GET /geoserver/emodnet/wfs?service=WFS&version=1.1.0&request=GetFeature&typeName=<layers>"
             "&outputFormat=application/json&srsName=EPSG:4326", "the layers' features as GeoJSON, longitude first",
             "Features (GetFeature)",
             used=("Download… on the World Wide Web tab's Internet infrastructure table, once, on your word once its "
                   "licence is accepted, as a job the page may cancel; https on every hop, to this host alone"),
             docs=GEOSERVER_WFS + "reference/"),
        Call("GET /geoserver/emodnet/wfs?service=WFS&request=GetCapabilities", "the service's capabilities",
             "Capabilities", docs=GEOSERVER_WFS + "reference/"),
        Call("GET /geoserver/emodnet/wfs?service=WFS&request=DescribeFeatureType&typeName=<layer>",
             "a layer's schema", "A layer's schema (DescribeFeatureType)", docs=GEOSERVER_WFS + "reference/"),
    ),
    verified=NETSTAT_VERIFIED,
)

TOPOLOGY_ZOO = Api(
    name="Internet Topology Zoo",
    maker="Adelaide University (S. Knight, H. Nguyen, N. Falkner, R. Bowden, M. Roughan), its repository on GitHub",
    about=("261 maps of networks' backbones (some networks mapped in several years), transcribed from the operators' "
           "own public maps of about 2010 and 2011: "
           "research and education networks (GÉANT, Internet2, ESnet, RENATER, NORDUnet and more) and carriers "
           "(Sprint, UUNET, Cogent, NTT, Hurricane Electric and more), each with its points of presence, their places "
           "(at their cities) and the links between them, kept as a long-term store and not updated. The globe asks "
           "for its archive of GML maps once, on your click, after you accept its licence (CC BY 4.0), unpacks it in "
           "memory alone (nothing of it is written out but what is drawn), and draws each network's newest map as "
           "backbones and their points of presence: logical links between cities, not the routes of fibre, and not "
           "today's networks. The request names the file alone and nothing about this machine."),
    kind="feed",
    base=ZOO_GML,
    version=("its repository's main branch as read on 2026-11-19: gml.tar.gz, 348,613 bytes, one GML file a map "
             "(the maps' own dates about 2010 and 2011, older ones of some networks beside them)"),
    auth="none: no account and no key",
    limits="none named for one file; asked once on your click, waited for 60 s",
    costs="",
    links=(
        Link("The Internet Topology Zoo's repository", ZOO_REPO, "docs"),
        Link("Its licence: CC BY 4.0", ZOO_RAW + "LICENSE", "terms"),
        Link("Adelaide University's record (Research Data Australia)", ZOO_RECORD, "reference"),
        Link("The data set's DOI", ZOO_DOI, "reference"),
        Link("Its points of presence, as Netzschleuder keeps them", NETZSCHLEUDER, "reference"),
        Link("Creative Commons Attribution 4.0 International", "https://creativecommons.org/licenses/by/4.0/", "terms"),
    ),
    areas=(
        Area("The maps in GML", "every network's map in GML, one gzipped tar archive", ZOO_REPO,
             covered=("the archive, asked once on your click and unpacked in memory alone: of each network its newest "
                      "map, from 2000 on, its own points of presence with a place and the links between them")),
        Area("The maps in GraphML", "the same maps in GraphML (XML), in an archive of their own", ZOO_REPO),
        Area("One network's file", "a network's map alone, by its name, in GML or GraphML", ZOO_REPO),
        Area("The records", "the data set's record at Research Data Australia and its DOI at figshare", ZOO_RECORD),
    ),
    calls=(
        Call(f"GET {ZOO_GML}", "every network's map in GML, one gzipped tar archive", "The maps in GML",
             used=("Download… on the World Wide Web tab's Internet infrastructure table, once, on your word once its "
                   "licence is accepted, as a job the page may cancel; https on every hop, to this host alone"),
             docs=ZOO_REPO),
        Call(f"GET {ZOO_RAW}graphml.tar.gz", "every network's map in GraphML, one gzipped tar archive",
             "The maps in GraphML", docs=ZOO_REPO),
        Call(f"GET {ZOO_RAW}graphml/<network>.graphml", "one network's map in GraphML", "One network's file",
             docs=ZOO_REPO),
    ),
    verified=GLOBE_VERIFIED,
)

# liminal-libs 1.73.0: the sources of what routers' names are read with (the library's machines/names.py)
ROUTERS_VERIFIED = "2026-11-22"  # the two cards' pages, read on 2026-11-22

OURAIRPORTS_API = Api(
    name="OurAirports",
    maker="OurAirports (David Megginson and its contributors), its data mirrored on GitHub",
    about=("OurAirports keeps the world's airports, each with its codes, its place, its town and its country, and "
           "releases all of it to the public domain. The globe asks for its airports file once, on your click: each "
           "large or medium airport with a three-letter code is kept as a point of the airports layer, and routers' "
           "names are read with the codes (sea, fra) to place each router at its airport's town where the trace's "
           "time allows it. The request names the file alone and nothing about this machine."),
    kind="feed",
    base=OURAIRPORTS_CSV,
    version="airports.csv as its mirror served it on 2026-11-22: 12.2 MB, one row an airport, its codes among them",
    auth="none: no account and no key",
    limits="none named for one file; asked once on your click, waited for 180 s",
    costs="",
    links=(
        Link("OurAirports' data", "https://ourairports.com/data/", "docs"),
        Link("Its data's mirror on GitHub", "https://github.com/davidmegginson/ourairports-data", "reference"),
    ),
    areas=(
        Area("The airports", "every airport, heliport and seaplane base it knows, one CSV file",
             "https://ourairports.com/data/",
             covered="the file, asked once on your click: the large and medium airports with a three-letter code"),
        Area("The rest", "runways, frequencies, navigation aids, countries and regions, a file each",
             "https://ourairports.com/data/"),
    ),
    calls=(
        Call(f"GET {OURAIRPORTS_CSV}", "every airport it knows, one CSV file", "The airports",
             used=("Download… on the World Wide Web tab's Internet infrastructure table, once, on your word, as a job "
                   "the page may cancel; https on every hop, to this host alone"),
             docs="https://ourairports.com/data/"),
    ),
    verified=ROUTERS_VERIFIED,
)

GEONAMES_API = Api(
    name="GeoNames",
    maker="GeoNames (geonames.org)",
    about=("GeoNames keeps the world's places, free under CC BY 4.0, and offers them as files by kind and size. The "
           "globe asks for its file of the cities of 15,000 people or more once, on your click: each is kept as a "
           "point of the cities layer, the most people first (20,000 of them), named on the globe as it comes nearer, "
           "and routers' names are read with them (a city's name, or a city and its state as sttlwa). The request "
           "names the file alone and nothing about this machine."),
    kind="feed",
    base=GEONAMES_CITIES,
    version="cities15000.zip as served on 2026-11-22: 3.2 MB, one text file, one tab-separated row a city",
    auth="none: no account and no key (its web services need one; its files do not)",
    limits="none named for its files; asked once on your click, waited for 120 s",
    costs="",
    links=(
        Link("GeoNames' files", "https://download.geonames.org/export/dump/", "docs"),
        Link("Its licence: CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/", "terms"),
    ),
    areas=(
        Area("The cities", "the cities of 15,000 people or more, one zipped text file",
             "https://download.geonames.org/export/dump/",
             covered="the file, asked once on your click: every city in it, the most people first"),
        Area("Its other files", "all its places, by country, and the smaller towns' files",
             "https://download.geonames.org/export/dump/"),
        Area("Its web services", "searches and lookups, with an account", "https://www.geonames.org/export/"),
    ),
    calls=(
        Call(f"GET {GEONAMES_CITIES}", "the cities of 15,000 people or more", "The cities",
             used=("Download… on the World Wide Web tab's Internet infrastructure table, once, on your word, as a job "
                   "the page may cancel; https on every hop, to this host alone"),
             docs="https://download.geonames.org/export/dump/"),
    ),
    verified=ROUTERS_VERIFIED,
)
