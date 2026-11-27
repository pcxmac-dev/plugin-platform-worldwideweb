"""What the World Wide Web tab attaches to on Windows, moved word for word from plugin-platform-firewall-windows 0.9.0's
apis.py (the tab was that plugin's until liminal-libs 1.105.0): Npcap, through which the library's capture reads the
packets at this PC's adapter; DB-IP's IP to City Lite and ASN Lite files, which place them; OpenDNS's and Google's name
servers, asked for this network's public address; and the sources of the globe's layers (OpenStreetMap through the
Overpass API, Wikidata, EMODnet, the Internet Topology Zoo, OurAirports, GeoNames). Each card's pages were read on the
dates its VERIFIED constants give, by that plugin's builds; none was read again for this move.

The globe's newer sources (liminal-libs 1.104.0; moved word for word from plugin-platform-firewall-windows 0.10.0's apis.py
with the tab), their pages read on 2026-11-26 (`VERIFIED_GLOBE2`): Natural Earth, AfTerFibre, TopoHub, RIPE
Atlas, CelesTrak and the sgp4 package on PyPI, each a card (GLOBE2), their data sets GLOBE2_SETS at the end of
INFRASTRUCTURE, and the sgp4 wheels this system pins (SGP4_WHEELS; this machine's SGP4_PACKAGE, sgp4_package)."""
from __future__ import annotations

from liminal_libs.machines import geosources
from liminal_libs.sources.apis import Api, Area, Call, Link

VERIFIED_WORLD = "2026-11-15"  # the World Wide Web tab's Npcap and DB-IP cards: their makers' pages read then

# the name servers' cards: their pages as the hw-stats plugin read them (its OPENDNS and GOOGLE cards), OpenDNS's setup
# guide and Google Public DNS's questions read again on 2026-11-15
VERIFIED_DNS = "2026-11-11"

# -- the World Wide Web tab (0.6.0) --------------------------------------------------------------------------------------
# What the library's Firewall base is given (its GEOIP_URL, GEOIP_LICENCE, ATTRIBUTION and PUBLIC_DNS), and the cards of
# what the tab reaches with them.
DBIP_SITE = "https://db-ip.com/"
DBIP_DB = DBIP_SITE + "db/"
DBIP_FREE = "https://download.db-ip.com/free/"

# One month's IP to City Lite file, as DB-IP's download page gives it, the library filling in {year} and {month} (2026,
# 11): what Install the GeoIP file… downloads, this month's, or last month's while this month's is not out yet.
CITY_LITE = DBIP_FREE + "dbip-city-lite-{year}-{month}.mmdb.gz"

# Its licence in plain words, shown in both confirmations before the download (the second one accepts it).
CITY_LITE_LICENCE = (
    "DB-IP's IP to City Lite is free under the Creative Commons Attribution 4.0 International licence (CC BY 4.0, "
    "creativecommons.org/licenses/by/4.0): it may be used, shared and changed for any purpose, as long as DB-IP is "
    "credited. So wherever its places are shown, this page says \"IP Geolocation by DB-IP\" with a link to db-ip.com. "
    "It comes as it is, with no warranty, and its places are approximate. The download is about 60 MB (about 121 MB "
    "unpacked); DB-IP puts out a new one each month."
)

# liminal-libs 1.75.0: one month's IP to ASN Lite, the ASN file beside it (each network's AS number and operator in the
# hop table), as DB-IP's download page gives it (read 2026-11-22), the library filling in {year} and {month}
ASN_LITE = DBIP_FREE + "dbip-asn-lite-{year}-{month}.mmdb.gz"

ASN_LITE_LICENCE = (
    "DB-IP's IP to ASN Lite is free under the Creative Commons Attribution 4.0 International licence (CC BY 4.0, "
    "creativecommons.org/licenses/by/4.0): it may be used, shared and changed for any purpose, as long as DB-IP is "
    "credited. So wherever its networks are shown, this page says \"IP Geolocation by DB-IP\" with a link to "
    "db-ip.com. It comes as it is, with no warranty. The download is about 5 MB (9.2 MB unpacked, 485,292 ranges); "
    "DB-IP puts out a new one each month."
)
DBIP_CREDIT = {"text": "IP Geolocation by DB-IP", "url": "https://db-ip.com"}  # the link DB-IP's Lite licence asks for

# 0.9.0 (liminal-libs 1.101.0, Monday list item 20; the user, 2026-11-19: "add a way to download different GEOIP
# sources"): the GeoIP sources the World Wide Web tab offers, places and networks chosen apart, the first the default
# (machines/geosources.py reads each dict; every host, licence and credit is named here, never in the library). DB-IP's
# two files are the ones above, at the same addresses and in the same folders, their words as before with the line
# pointing to the full licence; each acceptance is kept in your own login store (licence-dbip-lite and
# licence-dbip-asn-lite) when you ask from the platform's page. IPinfo Lite, for networks, is named and not offered
# (the user, 2026-11-25: each source offered only after their yes): its row says it waits for your word, no button, no
# key asked, nothing downloaded. The Linux firewall plugin names the same dicts, and both plugins' tests pin their digest.
CC_BY_URL = "https://creativecommons.org/licenses/by/4.0/"
CC_BY_SA_URL = "https://creativecommons.org/licenses/by-sa/4.0/"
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
        {"role": "places", "title": "DB-IP IP to City Lite", "url": CITY_LITE, "packing": "mmdb.gz",
         "size": "about 60 MB (about 121 MB unpacked)",
         "licence": {"words": CITY_LITE_LICENCE + " " + geosources.pointer(CC_BY_URL), "name": "CC BY 4.0",
                     "pair": "dbip-lite", "version": "CC BY 4.0", "url": CC_BY_URL},
         "credit": DBIP_CREDIT},
        {"role": "networks", "title": "DB-IP IP to ASN Lite", "url": ASN_LITE, "packing": "mmdb.gz",
         "size": "about 5 MB (9.2 MB unpacked)",
         "licence": {"words": ASN_LITE_LICENCE + " " + geosources.pointer(CC_BY_URL), "name": "CC BY 4.0",
                     "pair": "dbip-asn-lite", "version": "CC BY 4.0", "url": CC_BY_URL},
         "credit": DBIP_CREDIT}]},
    {"id": "ipinfo", "title": "IPinfo Lite", "maker": "IPinfo", "hosts": ["ipinfo.io"],
     "keys": {"IPINFO_TOKEN": "token"}, "sends": "query", "query": "token", "offered": False, "files": [
         {"role": "networks", "title": "IPinfo Lite", "url": IPINFO_LITE, "packing": "mmdb", "shape": "ipinfo-lite",
          "stem": "ipinfo-lite", "size": "about 24 MB", "sent_on": ["dl.assets.ipinfo.io", "dl.ipinfo.io"],
          "checksum": "ipinfo-checksums", "checksum_url": IPINFO_LITE + "/checksums", "every_days": 7,
          "licence": {"words": IPINFO_LITE_LICENCE, "name": "CC BY-SA 4.0", "pair": "ipinfo-lite",
                      "version": "CC BY-SA 4.0", "url": CC_BY_SA_URL},
          "credit": {"text": "IP address data powered by IPinfo", "url": "https://ipinfo.io"}}]},
)

# The name servers asked directly (no resolver between) for the asker's own address, which places home on the globe when
# you set no place: (the name, its type, the server, whose), the hw-stats plugin's own (its network.PUBLIC_SERVERS). The
# library asks one version's servers in turn, IPv4's first, IPv6's only when IPv4's gave no public address, each name
# made absolute (world.servers_of: myip.opendns.com., so no DNS search suffix of this PC's is sent with it).
NAME_SERVERS = (
    ("myip.opendns.com", "a", "208.67.222.222", "OpenDNS"),  # resolver1.opendns.com
    ("o-o.myaddr.l.google.com", "txt", "216.239.32.10", "Google"),  # ns1.google.com: its text record holds it
    ("myip.opendns.com", "aaaa", "2620:119:35::35", "OpenDNS"),
    ("o-o.myaddr.l.google.com", "txt", "2001:4860:4802:32::a", "Google"),
)
NPCAP_SITE = "https://npcap.com/"
NPCAP_GUIDE = NPCAP_SITE + "guide/"

# Npcap's install option "Restrict Npcap driver's access to Administrators only", where its developer's guide says the
# options are kept, as the library's capture reads it (capture.npcap_admin_only: read access alone) before asking Npcap
NPCAP_ADMIN_ONLY = r"HKLM\SYSTEM\CurrentControlSet\Services\npcap\Parameters\AdminOnly"
PCAP = "https://www.tcpdump.org/manpages/"
READER = "https://github.com/maxmind/MaxMind-DB-Reader-python"
OPENDNS_GUIDE = "https://www.opendns.com/setupguide/"
GOOGLE_DNS = "https://developers.google.com/speed/public-dns"
COMMANDS = "https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/"

NPCAP = Api(
    name="Npcap (packet capture)",
    maker="Nmap Software",
    about=("A packet capture driver and library for Windows from the Nmap Project, with libpcap's API (wpcap.dll): an "
           "adapter opened, a filter compiled and set, each packet read as it arrives at the adapter, before Windows Firewall "
           "decides, so an attempt the firewall drops still shows. The library calls wpcap.dll by ctypes, no package "
           "between. While the World Wide Web tab is shown, and for 20 s after its last ask, the packets at the adapter "
           "of this PC's way out are read, their headers alone, and counted by port and by network: none is kept, and "
           "nothing is watched while the tab is not looked at."),
    kind="sdk",
    base=r"wpcap.dll in %SystemRoot%\System32\Npcap, through ctypes (liminal-libs capture.py)",
    version=("Npcap 1.88 on this PC, installed with Wireshark 4.6.9 (its wpcap.dll is libpcap 1.10.6); 1.90, of "
             "2026-10-21, is the newest"),
    auth=("any user: Npcap is installed here without \"Restrict Npcap driver's access to Administrators only\" (AdminOnly=0 "
          "in the npcap service's Parameters), so watching needs no administrator and no UAC. Installed for administrators "
          "only, Npcap has its NpcapHelper ask for elevation (a UAC prompt) as soon as a process that is no administrator "
          "lists or opens an adapter; so that option is read from the registry first (read access alone, nothing started), "
          "and then a platform that is no administrator asks Npcap nothing, not even loading it: the tab says to install "
          "Npcap again with the option unticked, or to run the platform as an administrator, and never asks for an "
          "administrator or a password itself. A platform run as an administrator watches as it is, with no prompt"),
    limits=("asked every 2 s while the tab is shown; watching ends 20 s after the last ask and when the plugin is "
            "detached; when it cannot start (Npcap missing, or installed for administrators only) it is tried again 15 s "
            "later at the soonest, the option read again; what is counted stays within the library's caps (256 ports here "
            "and as many elsewhere, 512 networks), no packet kept"),
    costs=("Npcap's free license covers five computers (virtual machines and containers count among them). Copies "
           "installed and used only with Nmap, Wireshark or Microsoft Defender for Identity do not count, but this PC's "
           "does: it came with Wireshark, and Liminal uses it directly, through wpcap.dll. More computers, or redistributing "
           "it, need a paid Npcap OEM license"),
    links=(
        Link("Npcap", NPCAP_SITE, "docs"),
        Link("The Npcap guide", NPCAP_GUIDE, "guide"),
        Link("Npcap Users' Guide (installing it; its options, administrators only among them)",
             NPCAP_GUIDE + "npcap-users-guide.html", "guide"),
        Link("Developing software with Npcap (where its install options are kept: AdminOnly among them)",
             NPCAP_GUIDE + "npcap-devguide.html", "reference"),
        Link("Npcap's API (pcap)", NPCAP_GUIDE + "wpcap/pcap.html", "reference"),
        Link("Npcap internals", NPCAP_GUIDE + "npcap-internals.html", "reference"),
        Link("pcap-filter(7)", PCAP + "pcap-filter.7.html", "reference"),
        Link("Npcap's changes", NPCAP_SITE + "changelog", "changelog"),
        Link("Npcap OEM", NPCAP_SITE + "oem/", "pricing"),
        Link("Npcap's license", "https://github.com/nmap/npcap/blob/master/LICENSE", "terms"),
    ),
    areas=(
        Area("Adapters", "the devices packets can be read from, and their addresses", PCAP + "pcap_findalldevs.3pcap.html",
             covered=("the adapter holding this PC's address on its way out (the default route's), and every adapter's "
                      "addresses, which tell what comes in from what goes out")),
        Area("Opening a capture", "an adapter opened, how much of each packet kept", PCAP + "pcap_open_live.3pcap.html",
             covered="the headers alone (128 bytes of each packet), not in promiscuous mode, a buffer timeout of 150 ms"),
        Area("Filters", "BPF filters compiled from words and set", PCAP + "pcap-filter.7.html",
             covered="(tcp or udp): every TCP and UDP packet, IPv4 and IPv6, to and from any of this PC's addresses"),
        Area("Reading packets", "each packet as it arrives, with its time", PCAP + "pcap_next_ex.3pcap.html",
             covered="each packet's addresses, ports, TCP flags and size on the wire, counted, never kept"),
        Area("Administrators only", ("an install option that keeps capture to administrators (AdminOnly): any other "
                                     "process that opens a capture has NpcapHelper ask for elevation (UAC)"),
             NPCAP_GUIDE + "npcap-users-guide.html",
             covered=("read first, from the registry: off on this PC, so watching runs as you; on, Npcap is opened only by "
                      "a platform run as an administrator, and asked nothing by one that is none, the tab saying to install "
                      "it again without the option or to run the platform as an administrator")),
        Area("Loopback capture", "this PC's traffic to itself, on the NPF_Loopback adapter", NPCAP_GUIDE + "npcap-devguide.html"),
        Area("Raw 802.11", "Wi-Fi frames in monitor mode, with their radiotap headers", NPCAP_SITE),
        Area("Writing a capture", "packets saved to a file Wireshark reads", PCAP + "pcap_dump_open.3pcap.html"),
        Area("The newer way to open", "pcap_create, then options, then pcap_activate", PCAP + "pcap_create.3pcap.html"),
    ),
    calls=(
        # read before any pcap_ call below (review F1): Npcap installed for administrators only asks for UAC otherwise
        Call(NPCAP_ADMIN_ONLY, "Npcap's option for administrators only, a REG_DWORD: 1 when it was ticked", "Administrators only",
             used=("read, with read access alone, before Npcap is asked for its adapters or to open one, with whether the "
                   "platform is an administrator (IsUserAnAdmin): when the option is on and it is none, Npcap is asked "
                   "nothing"),
             docs=NPCAP_GUIDE + "npcap-devguide.html"),
        Call("pcap_findalldevs", "every capture device and its addresses", "Adapters",
             used="the adapter to watch, and this PC's addresses (again every 30 s while it is watched)",
             docs=PCAP + "pcap_findalldevs.3pcap.html"),
        Call("pcap_freealldevs", "the device list freed", "Adapters", used="after each listing",
             docs=PCAP + "pcap_findalldevs.3pcap.html"),
        Call("pcap_open_live", "a device opened for capture", "Opening a capture",
             used="the tab's capture: 128 bytes of each packet, not promiscuous, packets handed on within 150 ms",
             docs=PCAP + "pcap_open_live.3pcap.html"),
        Call("pcap_compile", "a filter compiled", "Filters", used="(tcp or udp)", docs=PCAP + "pcap_compile.3pcap.html"),
        Call("pcap_setfilter", "the filter set", "Filters", used="the same", docs=PCAP + "pcap_setfilter.3pcap.html"),
        Call("pcap_freecode", "the compiled filter freed", "Filters", used="once it is set", docs=PCAP + "pcap_freecode.3pcap.html"),
        Call("pcap_datalink", "the link layer's type", "Reading packets", used="where each packet's IP header starts",
             docs=PCAP + "pcap_datalink.3pcap.html"),
        Call("pcap_next_ex", "the next packet", "Reading packets", used="each packet while the tab is watched",
             docs=PCAP + "pcap_next_ex.3pcap.html"),
        Call("pcap_geterr", "the last error in words", "Reading packets", used="why packets could not be watched, on the tab",
             docs=PCAP + "pcap_geterr.3pcap.html"),
        Call("pcap_close", "the capture closed", "Opening a capture",
             used="when watching ends: 20 s after the tab's last ask, or the plugin detached", docs=PCAP + "pcap_close.3pcap.html"),
        Call("pcap_loop", "packets handed to a callback", "Reading packets", docs=PCAP + "pcap_loop.3pcap.html"),
        Call("pcap_dump_open", "a capture file opened for writing", "Writing a capture", docs=PCAP + "pcap_dump_open.3pcap.html"),
        Call("pcap_create", "a capture handle made, not yet active", "The newer way to open", docs=PCAP + "pcap_create.3pcap.html"),
    ),
    verified=VERIFIED_WORLD,
)

DBIP = Api(
    name="DB-IP IP to City Lite",
    maker="DB-IP",
    about=("DB-IP's free database of where IP addresses are: every IPv4 and IPv6 range (7,777,816 of them in November "
           "2026's file) with its continent, country, region, city and approximate latitude and longitude, a new file "
           "at the start of each month, under CC BY 4.0. The World Wide Web tab places with it each public network "
           "traffic came from or went to, and this network's public address for home, looking them up in the file on "
           "this PC: no address is sent anywhere. The file is downloaded only when you ask, its licence shown and "
           "accepted first."),
    kind="feed",
    base="https://download.db-ip.com/free/dbip-city-lite-<year>-<month>.mmdb.gz, kept in the data folder's geoip/",
    version="IP to City Lite in the MMDB format (MaxMind DB 2.0), monthly: November 2026's built on 2026-11-01",
    auth=("none: no account and no key; its licence, CC BY 4.0, accepted on the page before the download, the acceptance "
          "kept in your own login store when you ask from the platform's page (licence-dbip-lite, licence-dbip-asn-lite; "
          "0.9.0)"),
    limits=("a new file each month, about 60 MB to download (121 MB unpacked); downloaded only on your word, this "
            "month's or, while it is not out yet, last month's, and a month's file never twice: Update…, offered once the "
            "file installed is an earlier month's, fetches this month's in its place; one copy kept; an install stops by "
            "itself after 30 minutes, the download included"),
    costs="",
    links=(
        Link("DB-IP's free Lite databases", DBIP_DB + "lite.php", "docs"),
        Link("IP to City Lite", DBIP_DB + "download/ip-to-city-lite", "reference"),
        Link("IP to City Lite's MMDB format", DBIP_DB + "format/ip-to-city-lite/mmdb.html", "reference"),
        Link("The MaxMind DB format", "https://maxmind.github.io/MaxMind-DB/", "spec"),
        Link("maxminddb, the reader", READER, "sdk"),
        Link("CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/", "terms"),
    ),
    areas=(
        Area("IP to City Lite", "each range's continent, country, region, city and approximate latitude and longitude",
             DBIP_DB + "download/ip-to-city-lite",
             covered="each public network on the globe placed by one of its addresses, and this network's public address for home"),
        Area("The MMDB file", "the MaxMind DB format, version 2.0, which free readers read",
             DBIP_DB + "format/ip-to-city-lite/mmdb.html",
             covered=("read on this PC from the data folder's geoip/, memory-mapped by maxminddb (never loaded whole) while "
                      "the tab is watched, its last 4,096 answers kept; let go once watching stops")),
        Area("The credit", "attribution to DB-IP.com, with a link back wherever its results are shown", DBIP_DB + "lite.php",
             covered="\"IP Geolocation by DB-IP\", linked to db-ip.com, on the globe and with the Places table while the file is open"),
        Area("IP to Country Lite", "each range's continent and country alone (8.1 MB)", DBIP_DB + "download/ip-to-country-lite"),
        Area("IP to ASN Lite", "each range's network: its AS number and organisation (9.2 MB)", DBIP_DB + "download/ip-to-asn-lite",
             covered="each network's AS number and operator, in the hop table and with the places: read on this PC from the data folder's geoip/asn/, beside the GeoIP file, memory-mapped as it is"),
        Area("The CSV files", "each Lite file as CSV, for a database to import (City Lite's is 660 MB)",
             DBIP_DB + "download/ip-to-city-lite"),
        Area("The full databases", "DB-IP's commercial databases, updated daily: IP to Country, Location, ISP, Location + ISP",
             DBIP_DB),
        Area("The lookup API", "an address looked up on DB-IP's servers, free in small numbers or with a paid key; never "
             "used here, since the address would leave this PC", DBIP_SITE + "api/doc.php"),
    ),
    calls=(
        Call("GET https://download.db-ip.com/free/dbip-city-lite-<year>-<month>.mmdb.gz", "one month's IP to City Lite, gzipped",
             "IP to City Lite",
             used=("Download… and Update… in the GeoIP sources table (0.9.0; Install the GeoIP file… before), once you "
                   "accept its licence, run by the platform as a job (its progress in the plugin's panel, its Cancel there): this month's, else last month's (a 404 while this month's is not out); "
                   "https on every hop, from download.db-ip.com alone; stopped after 30 minutes, and when the plugin is "
                   "detached"),
             docs=DBIP_DB + "download/ip-to-city-lite"),
        Call("maxminddb.open_database(<file>, MODE_MMAP_EXT)", "the file opened, memory-mapped by the reader's C extension",
             "The MMDB file",
             used=("the newest file in the data folder's geoip/, opened when the tab is asked, let go when watching stops "
                   "(opened again at the next ask)"), docs=READER),
        Call("Reader.get(<address>)", "the record of the range holding an address", "The MMDB file",
             used="each public network's place, and this network's public address's; never a local address's", docs=READER),
        Call("GET https://download.db-ip.com/free/dbip-country-lite-<year>-<month>.mmdb.gz", "one month's IP to Country Lite",
             "IP to Country Lite", docs=DBIP_DB + "download/ip-to-country-lite"),
        Call("GET https://download.db-ip.com/free/dbip-asn-lite-<year>-<month>.mmdb.gz", "one month's IP to ASN Lite",
             "IP to ASN Lite", used="Download… and Update… in the GeoIP sources table (0.9.0; Install the ASN file… before), once you accept its licence, run by the platform as a job: this month's, else last month's; https on every hop, from download.db-ip.com alone", docs=DBIP_DB + "download/ip-to-asn-lite"),
        Call("GET https://download.db-ip.com/free/dbip-city-lite-<year>-<month>.csv.gz", "one month's IP to City Lite as CSV",
             "The CSV files", docs=DBIP_DB + "download/ip-to-city-lite"),
    ),
    verified=VERIFIED_WORLD,
)

ASKED = ("once while the plugin is attached, the first time the World Wide Web tab is shown with a GeoIP file installed and "
         "no place of yours set (again 15 minutes later at the soonest when no address was given)")

# what goes out with each question, as the library sends it (dns.query through world.servers_of) and Windows' nslookup asks
SENT = ("The name goes absolute, with a trailing dot, so none of this PC's DNS search suffixes is sent with it; "
        "Windows' nslookup first asks the server for its own name (the PTR record of the server's own address: its "
        "\"Server:\" line), then the question. Nothing else goes out, never a peer's address.")
WAIT = "-timeout=3 -retry=1"  # nslookup's wait for each answer and its one retry (dns.PUBLIC_WAIT_S)

OPENDNS = Api(
    name="OpenDNS (myip.opendns.com)",
    maker="Cisco (OpenDNS)",
    about=("OpenDNS's resolvers answer the name myip.opendns.com, asked of them directly, with the asker's own public "
           "address: an A record over IPv4, an AAAA record over IPv6. The World Wide Web tab asks resolver1 "
           "(208.67.222.222, and 2620:119:35::35 over IPv6) for this network's public address, which the GeoIP file then "
           "places as home on the globe when you set no place of your own. " + SENT + " OpenDNS documents the "
           "resolvers, not this name."),
    kind="dns",
    base=f"nslookup -type=a {WAIT} myip.opendns.com. 208.67.222.222; -type=aaaa at 2620:119:35::35 (windowless)",
    version="OpenDNS's public resolvers (208.67.222.222, 208.67.220.220)",
    auth="none: a public DNS question",
    limits="none published; asked " + ASKED,
    costs="",
    links=(
        Link("OpenDNS's setup guide (its resolvers' addresses)", OPENDNS_GUIDE, "guide"),
        Link("OpenDNS", "https://www.opendns.com/", "docs"),
        Link("OpenDNS's support", "https://www.opendns.com/support/", "guide"),
        Link("Cisco Umbrella's status", "https://status.umbrella.cisco.com/", "status"),
        Link("OpenDNS's terms", "https://www.opendns.com/consumer-terms/", "terms"),
        Link("OpenDNS's privacy policy", "https://www.opendns.com/privacy-policy/", "terms"),
        Link("nslookup", COMMANDS + "nslookup", "tool"),
    ),
    areas=(
        Area("The asker's own address", "myip.opendns.com, answered with the address the question came from", OPENDNS_GUIDE,
             covered="this network's public IPv4 address, and its IPv6 one when there is no public IPv4 address"),
        Area("Its resolvers", "public resolvers anyone may use, with filtering for accounts", OPENDNS_GUIDE),
        Area("FamilyShield", "resolvers that block adult content (208.67.222.123, 208.67.220.123)", OPENDNS_GUIDE),
        Area("Accounts and filtering", "a network's own filtering, set up on its dashboard", "https://www.opendns.com/support/"),
    ),
    calls=(
        Call(f"nslookup -type=a {WAIT} myip.opendns.com. 208.67.222.222", "the asker's IPv4 address", "The asker's own address",
             used="this network's public IPv4 address, for home on the globe (asked first)", docs=OPENDNS_GUIDE),
        Call(f"nslookup -type=aaaa {WAIT} myip.opendns.com. 2620:119:35::35", "the asker's IPv6 address, asked over IPv6",
             "The asker's own address", used="this network's public IPv6 address, when neither server gives an IPv4 one"),
        Call("nslookup <name> 208.67.222.222", "any name resolved by OpenDNS", "Its resolvers", docs=OPENDNS_GUIDE),
    ),
    verified=VERIFIED_DNS,
)

GOOGLE = Api(
    name="Google's name servers (o-o.myaddr.l.google.com)",
    maker="Google",
    about=("Google's own name servers (ns1.google.com) answer the text record of o-o.myaddr.l.google.com with the address "
           "the question came from. The World Wide Web tab asks them for this network's public address, for home on the "
           "globe, when OpenDNS gives none. " + SENT + " Google documents no page for this name; its Public DNS pages, "
           "linked here, cover its DNS service and its terms."),
    kind="dns",
    base=(f"nslookup -type=txt {WAIT} o-o.myaddr.l.google.com. 216.239.32.10 (ns1.google.com; 2001:4860:4802:32::a over "
          "IPv6), windowless"),
    version="Google's authoritative servers for google.com",
    auth="none: a public DNS question",
    limits="none published; asked only when OpenDNS gives no public address, " + ASKED,
    costs="",
    links=(
        Link("Google Public DNS", GOOGLE_DNS, "docs"),
        Link("Google Public DNS: frequently asked questions", GOOGLE_DNS + "/faq", "guide"),
        Link("Google Public DNS: DNS over HTTPS (JSON)", GOOGLE_DNS + "/docs/doh/json", "reference"),
        Link("Google Public DNS's terms", GOOGLE_DNS + "/terms", "terms"),
        Link("Google Public DNS's privacy", GOOGLE_DNS + "/privacy", "terms"),
        Link("nslookup", COMMANDS + "nslookup", "tool"),
    ),
    areas=(
        Area("The asker's own address", "o-o.myaddr.l.google.com's text record, asked of ns1.google.com directly",
             covered="this network's public IPv4 or IPv6 address, when OpenDNS gives none"),
        Area("Google Public DNS", "the public resolvers (8.8.8.8, 8.8.4.4)", GOOGLE_DNS + "/docs/using"),
        Area("DNS over HTTPS", "names resolved over HTTPS, as JSON too", GOOGLE_DNS + "/docs/doh"),
    ),
    calls=(
        Call(f"nslookup -type=txt {WAIT} o-o.myaddr.l.google.com. 216.239.32.10", "the asker's address, in a text record",
             "The asker's own address", used="this network's public IPv4 address, when OpenDNS gives none"),
        Call(f"nslookup -type=txt {WAIT} o-o.myaddr.l.google.com. 2001:4860:4802:32::a", "the same, asked over IPv6",
             "The asker's own address", used="this network's public IPv6 address, when no IPv4 one was given and OpenDNS gives none"),
        Call("GET https://dns.google/resolve?name=<name>&type=<type>", "a name resolved over HTTPS, as JSON",
             "DNS over HTTPS", docs=GOOGLE_DNS + "/docs/doh/json"),
    ),
    verified=VERIFIED_DNS,
)

# -- the Netstat tab, the hosts database and the globe's internet infrastructure (0.7.0) -------------------------------
# The Netstat tab reads Windows' own socket tables through the library's sockets.read_windows (every call documented:
# its WINDOWS_CALLS are the SOCKETS card's), and the hosts database is fed from the same readings, kept on this PC
# alone. The globe's layers are drawn from data sets downloaded only on your word, one request each, whose addresses,
# queries, licences and credits are named here, since the library names no outside host (its Firewall base's
# INFRASTRUCTURE): OpenStreetMap's features through the public Overpass server, Wikidata's places through its query
# service, EMODnet's cable routes through its WFS, whose capabilities offer GeoJSON (B-critique S11), and the Internet
# Topology Zoo's maps of backbone networks, one archive of GML files in its repository. Their pages were read on
# 2026-11-18 (`VERIFIED_NETSTAT`), EMODnet's capabilities on 2026-11-17, the Topology Zoo's repository, licence and
# records on 2026-11-19 (`VERIFIED_GLOBE`: progress/globe-research.md, nothing downloaded).
VERIFIED_NETSTAT = "2026-11-18"
VERIFIED_GLOBE = "2026-11-19"
OVERPASS = "https://overpass-api.de/api/interpreter"  # the public Overpass server's (FOSSGIS runs it)
WDQS = "https://query.wikidata.org/sparql"  # the Wikidata Query Service's SPARQL endpoint
EMODNET_WFS = "https://ows.emodnet-humanactivities.eu/geoserver/emodnet/wfs"  # EMODnet Human Activities' WFS
ZOO_REPO = "https://github.com/mroughan/InternetTopologyZoo"  # the Internet Topology Zoo's repository (CC BY 4.0)
ZOO_RAW = "https://raw.githubusercontent.com/mroughan/InternetTopologyZoo/main/"  # its files, as they are
ZOO_GML = ZOO_RAW + "gml.tar.gz"  # every network's map in GML, one gzipped tar: 348,613 bytes (2026-11-19)
ZOO_RECORD = "https://researchdata.edu.au/internet-topology-zoo-data-set/4045587"  # Adelaide University's record
ZOO_DOI = "https://doi.org/10.25909/30153949.v1"  # the data set's DOI (figshare)
NETZSCHLEUDER = "https://networks.skewed.de/net/internet_top_pop"  # its points of presence, as Netzschleuder keeps them
OSM_WIKI = "https://wiki.openstreetmap.org/wiki/"
OVERPASS_DOC = "https://dev.overpass-api.de/overpass-doc/en/"
WDQS_MANUAL = "https://www.mediawiki.org/wiki/Wikidata_Query_Service/User_Manual"
WIKIDATA_WIKI = "https://www.wikidata.org/wiki/"
GEOSERVER_WFS = "https://docs.geoserver.org/latest/en/user/services/wfs/"
EMODNET_PORTAL = "https://emodnet.ec.europa.eu/en/"
EMODNET_RECORD = "https://emodnet.ec.europa.eu/geonetwork/srv/api/records/39ebe289-410b-4a5d-88a4-51bfcde538de"

# EMODnet's six telecommunication cable layers (its capabilities' "Telecommunication Cables - ..."; the power cables'
# pcables* are not telecom), one national source each: Germany's BSH, Spain's CICA, France's SHOM and SIGCables,
# Malta's IOI-MOC, the United Kingdom's OGA
EMODNET_LAYERS = ("emodnet:bshcontiscables", "emodnet:cicacables", "emodnet:shomcables", "emodnet:sigcables",
                  "emodnet:maltacables", "emodnet:ukfibrecables")

# Each data set's credit, drawn wherever its features are, as its licence asks; and its licence in plain words, shown in
# both confirmations before its download (the second one accepts it)
OSM_CREDIT = {"text": "© OpenStreetMap contributors", "url": "https://www.openstreetmap.org/copyright"}
WIKIDATA_CREDIT = {"text": "Wikidata", "url": WIKIDATA_WIKI + "Wikidata:Licensing"}
EMODNET_CREDIT = {"text": "EMODnet Human Activities; data originator Cogea Srl", "url": EMODNET_PORTAL}

ZOO_CREDIT = {"text": "Internet Topology Zoo (Knight, Nguyen, Falkner, Bowden, Roughan, IEEE JSAC 2011), Adelaide "
                      "University, CC BY 4.0", "url": ZOO_REPO}

ODBL = ("OpenStreetMap's data is free under the Open Database License 1.0 (opendatacommons.org/licenses/odbl/1-0): it "
        "may be copied, used and adapted as long as OpenStreetMap and its contributors are credited, and a changed "
        "copy passed on to others stays under the same licence. So wherever these features are drawn the page says "
        "\"© OpenStreetMap contributors\", linked to openstreetmap.org/copyright. It is what volunteers have mapped: "
        "incomplete in places, and it comes as it is.")

CC0 = ("Wikidata's structured data is in the public domain (Creative Commons Zero, "
       "creativecommons.org/publicdomain/zero/1.0): it may be used for anything and no credit is required; the page "
       "names Wikidata all the same. A place with no coordinates of its own is put where its seat or its town is, and "
       "it comes as it is.")

CC_BY = ("EMODnet's telecom cable routes are free under the Creative Commons Attribution 4.0 International licence "
         "(creativecommons.org/licenses/by/4.0): they may be copied, shared and adapted for any purpose, commercial "
         "uses included, as long as they are credited, the licence is linked and changes are said. Their record "
         "asks for these words: \"This data was downloaded from the EMODnet Portal (https://emodnet.ec.europa.eu/en/). "
         "The data originator is Cogea Srl.\" So wherever these routes are drawn the page says \"EMODnet Human "
         "Activities; data originator Cogea Srl\", linked to emodnet.ec.europa.eu, and the globe draws them thinned "
         "(no two vertices nearer than 0.02 degrees). They are the actual routes as six national sources gave them "
         "(Germany's BSH, Spain's CICA, France's SHOM and SIGCables, Malta's IOI-MOC, the United Kingdom's OGA); "
         "Dutch cables are withheld by their source for security, and the data comes as it is.")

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

# The data sets the globe may draw (the library's infrastructure.DataSet, as plain dicts its Firewall base reads), in
# the order its table lists them. `size` is an estimate where the maker gives none (B-research-infrastructure 4.1, 5.2,
# 5.3, 6.2, 7.3), said as one; `wait` is how long each socket operation of the download waits: the query's own time
# limit and a margin, for a server may be silent while a query runs (Overpass's [timeout:N]; the query service stops a
# query at 60 s). Overpass prints each site's centre and each line's route with its tags alone (out tags center, out
# tags geom: no node ids, nothing of who mapped it), sorted by place (qt). OpenStreetMap's tags as its Telecoms page
# gives them: a submarine cable is communication=line with location=underwater, submarine=yes, or seamark:type=
# cable_submarine of a telecom category (the eight below); a line on land is communication=line, telecom=line or
# telecom=cable, and one on power poles (power=minor_line, local distribution: 6,394 of communication=line's 15,775,
# taginfo 2026-11-18) is left out, which leaves the lines most like backbones. Wikidata's data centres are asked with
# their kinds (P279*: colocation centres among them, 211 items against 168, a count of 2026-11-19). EMODnet's WFS is
# asked for GeoJSON with its coordinates longitude first (srsName=EPSG:4326, which GeoServer reads as
# longitude/latitude). The Topology Zoo's archive is the file alone, its size as GitHub gave it (2026-11-19).
OSM = {"format": "overpass", "url": OVERPASS, "source": "OpenStreetMap, through the Overpass API",
       "licence_name": "ODbL 1.0", "licence": ODBL, "credit": OSM_CREDIT}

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

# liminal-libs 1.104.0 (the Monday list's items 24, 28, 29 and 32): more of the globe's data sets, each downloaded on
# your click with its size and its licence first, kept in the plugin's own database (infrastructure.db) as the eight
# above are. Their makers' pages were read on 2026-11-26 (`VERIFIED_GLOBE2`), nothing downloaded: Natural Earth's roads
# and railways pages (their links send the file on to naciscdn.org, Natural Earth's own CDN), AfTerFibre's map (its
# fibre is served only as its map's vector tiles now), TopoHub's repository, RIPE Atlas's probes archive, its built-in
# measurements and its terms, CelesTrak's GP data formats (CATNR names one satellite a request) and usage policy, and
# the sgp4 package's files on PyPI (their sizes and sha256 read from its own file list).
VERIFIED_GLOBE2 = "2026-11-26"
NATURAL_EARTH_SITE = "https://www.naturalearthdata.com/"
NATURAL_EARTH_DOWNLOAD = NATURAL_EARTH_SITE + "http//www.naturalearthdata.com/download/10m/cultural/"  # its own links
NATURAL_EARTH_ROADS = NATURAL_EARTH_DOWNLOAD + "ne_10m_roads.zip"  # 8.66 MB, version 5.0.0 (2026-11-26)
NATURAL_EARTH_RAILWAYS = NATURAL_EARTH_DOWNLOAD + "ne_10m_railroads.zip"  # 14.42 MB, version 4.0.0 (2026-11-26)
# its North America supplement (XNR Productions' roads, denser): 45.57 MB, version 4.0.0, on the roads page (2026-11-26)
NATURAL_EARTH_ROADS_NA = NATURAL_EARTH_DOWNLOAD + "ne_10m_roads_north_america.zip"
NATURAL_EARTH_CDN = "naciscdn.org"  # where its download links send the file on to
AFTERFIBRE_SITE = "https://afterfibre.opentelecomdata.org/"  # afterfibre.nsrc.org sends you here (2026-11-26)
AFTERFIBRE_TILES = "https://d316kar6yg8hyq.cloudfront.net/africa-fiber/{z}/{x}/{y}.mvt"  # its map's tiles, layer fiber
AFTERFIBRE_BOUNDS = [-17.42, -34.50, 55.74, 36.87]  # its TileJSON's bounds: west, south, east, north
TOPOHUB_REPO = "https://github.com/piotrjurkiewicz/topohub"
TOPOHUB_WORLD = "https://raw.githubusercontent.com/piotrjurkiewicz/topohub/master/data/backbone/world.json"  # 1.04 MB
ATLAS_PROBES = "https://ftp.ripe.net/ripe/atlas/probes/archive/meta-latest"  # every probe and anchor, bzip2, 2 MB
ATLAS_LATEST = "https://atlas.ripe.net/api/v2/measurements/5151/latest/"  # the built-in IPv4 traceroute's newest
ATLAS_LATEST6 = "https://atlas.ripe.net/api/v2/measurements/6152/latest/"  # ... and the IPv6 one's (the user's)
ATLAS_TERMS = "https://www.ripe.net/manage-ips-and-asns/db/support/documentation/ripe-atlas-terms-and-conditions/"
CELESTRAK_GP = "https://celestrak.org/NORAD/elements/gp.php"  # CelesTrak's GP elements, its CSV (the OMM fields)
# HughesNet's three geostationary satellites by their catalogue numbers, each drawn with its full 25-degree cap (the
# user, 2026-11-26: "Full 25° cap"; no beams' countries are named, none having been read from Hughes' own pages)
HUGHESNET = {"38551": "EchoStar XVII (Jupiter 1)", "41893": "EchoStar XIX (Jupiter 2)",
             "57479": "EchoStar XXIV (Jupiter 3)"}

NATURAL_EARTH_CREDIT = {"text": "Made with Natural Earth", "url": NATURAL_EARTH_SITE}
AFTERFIBRE_CREDIT = {"text": "AfTerFibre, NSRC", "url": AFTERFIBRE_SITE}
TOPOHUB_CREDIT = {"text": "TopoHub (P. Jurkiewicz, SoftwareX 24, 2023)", "url": TOPOHUB_REPO}
ATLAS_CREDIT = {"text": "RIPE Atlas (RIPE NCC)", "url": "https://atlas.ripe.net/"}
CELESTRAK_CREDIT = {"text": "CelesTrak (T.S. Kelso)", "url": "https://celestrak.org/"}
NATURAL_EARTH_LICENCE = (
    "Natural Earth's data is in the public domain: its terms say every version of its map data on its website is, so "
    "it may be used in any way, changed or not, commercial uses included, with no permission asked. No credit is "
    "required; the page says \"Made with Natural Earth\", as Natural Earth suggests. These are the roads and railways "
    "at 1:10m, ferries left out: where traffic goes, not where fibre is. They are drawn as a stand-in for fibre where "
    "none is mapped, since long-haul fibre most often runs beside them, and routes found along them alone say so. The "
    "file is asked at the link Natural Earth publishes on its own site, which sends it on once to naciscdn.org, "
    "Natural Earth's own CDN: no other host is followed. The data comes as it is.")
AFTERFIBRE_LICENCE = (
    "AfTerFibre's licence is unconfirmed. Its site today states no licence of its own; records of it elsewhere (the "
    "EU's Africa Knowledge Platform, whose page could not be read here) say it is under the Creative Commons "
    "Attribution 4.0 International licence (creativecommons.org/licenses/by/4.0), and that could not be confirmed. It "
    "is offered as that licence asks: wherever its fibre is drawn the page says \"AfTerFibre, NSRC\", linked to its "
    "site, and what is changed is said. What is changed: its map's tiles are read at one zoom (5), so a route is drawn "
    "thinned, and of each route only who runs it, whose it is, whether it is lit and its country are kept; its "
    "contributors' names and e-mail addresses are never kept. Its undersea layer is another maker's and is not asked "
    "for. It comes as it is.")
TOPOHUB_LICENCE = (
    "TopoHub's repository on GitHub is under the MIT licence, which lets its contents be used, copied, changed and "
    "passed on for any purpose, as long as its copyright notice goes with them. No licence is stated for its data or "
    "for the sources its model is built from, so this is the repository's licence and no more. The page credits it as "
    "\"TopoHub (P. Jurkiewicz, SoftwareX 24, 2023)\", linked to its repository. Its backbones are a model: cities and "
    "the land and submarine links between them as TopoHub builds them, not any operator's map; its cities are drawn as "
    "a layer of their own, whose title says no licence is stated for its data. The data comes as it is.")
ATLAS_LICENCE = (
    "RIPE Atlas's data is the RIPE NCC's, under its RIPE Atlas Service Terms and Conditions (version 3.5, in force "
    "since 4 November 2025). Their article 4.5 says any commercial use of it needs the RIPE NCC's permission first, and "
    "article 10.2 that its databases are passed on to others only with its written authorisation. So it is downloaded "
    "for non-commercial use on this PC alone and never passed on; commercial use needs the RIPE NCC's permission. The "
    "page credits it as \"RIPE Atlas (RIPE NCC)\", linked to atlas.ripe.net. The traceroutes are the newest result of "
    "every connected probe asked, anchors among them, one request for each 300 probes. The data comes as it is.")
CELESTRAK_LICENCE = (
    "CelesTrak states no licence for the orbits it publishes: they are the US Space Force's general perturbations "
    "elements (from its 18th Space Defense Squadron), passed on free of charge by CelesTrak (T.S. Kelso). Its usage "
    "policy asks that they are fetched no more than once an update (every 2 hours), asked compressed, used only from "
    "an answer that is OK, that any other answer stops the download and is shown to a person, and that nothing is "
    "asked for 15 minutes after a 500 or 503. So they are asked first on your click, compressed; after that they are "
    "fetched again by themselves every 2 hours at the soonest, and only while the World Wide Web tab is open, never "
    "while it is closed. Update… is not offered before 2 hours, any answer but OK stops the refreshing and is said on "
    "the tab until you update them yourself, and after a 500 or 503 nothing is asked for 15 minutes. The page credits "
    "it as \"CelesTrak (T.S. Kelso)\", linked to celestrak.org. The orbits come as they are: a satellite's place from "
    "them is good to a few kilometres for some days.")
NATURAL_EARTH = {"format": "shapefile", "source": "Natural Earth", "licence_name": "Public domain",
                 "licence": NATURAL_EARTH_LICENCE, "credit": NATURAL_EARTH_CREDIT, "hosts": [NATURAL_EARTH_CDN],
                 "stand_in": True, "step": 0.05, "wait": 120}
ATLAS = {"source": "RIPE Atlas (RIPE NCC)", "licence_name": "RIPE Atlas terms 3.5 (non-commercial)",
         "licence": ATLAS_LICENCE, "credit": ATLAS_CREDIT}
CELESTRAK = {"format": "omm-csv", "url": CELESTRAK_GP, "source": "CelesTrak", "licence_name": "none stated by CelesTrak",
             "licence": CELESTRAK_LICENCE, "credit": CELESTRAK_CREDIT, "retry": False, "every": 7200, "gzip": True,
             "refresh": True, "pause": 900, "wait": 120}  # the user, 2026-11-26: "Refresh by itself"
GLOBE2_SETS = (
    # item 24: Africa's fibre on land, as its map's tiles at zoom 5 (56 of them, asked one after another on the one
    # click); the roads and railways, a stand-in for fibre where none is mapped
    {"id": "afterfibre", "title": "Africa's terrestrial fibre", "format": "mvt", "layer": "fibre", "member": "fiber",
     "url": AFTERFIBRE_TILES, "tiles": {"zoom": 5, "bounds": AFTERFIBRE_BOUNDS}, "size": 3_000_000,
     "source": "AfTerFibre (NSRC), its map's tiles", "licence_name": "unconfirmed (CC BY 4.0, as records say)",
     "licence": AFTERFIBRE_LICENCE, "credit": AFTERFIBRE_CREDIT, "wait": 60,
     "about": ("Africa's fibre on land as NSRC's AfTerFibre maps it, live and planned, its licence unconfirmed; its "
               "contributors' names and addresses are never kept")},
    {**NATURAL_EARTH, "id": "ne-roads", "title": "Major roads (a stand-in for fibre)", "layer": "roads",
     "url": NATURAL_EARTH_ROADS, "member": "ne_10m_roads", "size": 8_660_000, "drop": {"featurecla": ["Ferry"]},
     "about": ("the world's major roads at 1:10m, ferries left out: where no fibre is mapped, long-haul fibre most "
               "often runs beside them")},
    {**NATURAL_EARTH, "id": "ne-railways", "title": "Railways (a stand-in for fibre)", "layer": "railways",
     "url": NATURAL_EARTH_RAILWAYS, "member": "ne_10m_railroads", "size": 14_420_000,
     "drop": {"featurecla": ["Railroad ferry"]},
     "about": "the world's railways at 1:10m, train ferries left out: a stand-in for fibre, as the roads"},
    # the user, 2026-11-26: North America's denser roads, offered on its own click, its limit raised for it alone
    {**NATURAL_EARTH, "id": "ne-roads-na", "title": "North America's roads (a stand-in for fibre)", "layer": "roads",
     "url": NATURAL_EARTH_ROADS_NA, "size": 45_570_000, "most": 96 << 20, "drop": {"featurecla": ["Ferry"]},
     "wait": 180,
     "about": ("North America's roads at 1:10m, denser than the world's (XNR Productions'), ferries left out: 45.6 MB, "
               "its limit raised for it alone")},
    # items 28 and 29: sources of the composite database, each behind its download
    {"id": "topohub-world", "title": "The world's backbones, a model (TopoHub)", "format": "topohub",
     "url": TOPOHUB_WORLD, "size": 1_040_000, "source": "TopoHub, through GitHub",
     "licence_name": "MIT, the repository's; its data's own not stated", "licence": TOPOHUB_LICENCE,
     "credit": TOPOHUB_CREDIT, "wait": 60,
     "about": ("cities and the land and submarine links between them, as TopoHub models them: a model, not an "
               "operator's map, and no licence stated for its data")},
    {**ATLAS, "id": "atlas-probes", "title": "RIPE Atlas probes and anchors", "format": "atlas-probes",
     "url": ATLAS_PROBES, "size": 2_000_000, "wait": 60,
     "about": "every probe's and anchor's place, country and network: where RIPE Atlas measures from"},
    # the user, 2026-11-26: every connected probe's results, not the anchors' alone (some 12,000 probes: about 50 MB,
    # its limit raised for it alone), and the IPv6 measurement (6152) beside the IPv4 one (5151)
    {**ATLAS, "id": "atlas-traceroutes", "title": "RIPE Atlas traceroutes from its probes (IPv4)",
     "format": "atlas-latest", "url": ATLAS_LATEST, "query": "format=json", "needs": "atlas-probes", "ask": "probes",
     "size": 50_000_000, "most": 100 << 20, "wait": 120,
     "about": ("the newest IPv4 traceroute of every connected probe and anchor: routers near a probe placed, and the "
               "links between routers")},
    {**ATLAS, "id": "atlas-traceroutes6", "title": "RIPE Atlas traceroutes from its probes (IPv6)",
     "format": "atlas-latest", "url": ATLAS_LATEST6, "query": "format=json", "needs": "atlas-probes", "ask": "probes",
     "family": 6, "size": 25_000_000, "most": 64 << 20, "wait": 120,
     "about": ("the newest IPv6 traceroute of every connected probe with IPv6 (its size an estimate: fewer probes "
               "have IPv6)")},
    # item 32: the satellites' orbits, one constellation a data set, in this order (its colour: --sky-1, -2, -3)
    {**CELESTRAK, "id": "celestrak-starlink", "title": "Starlink's orbits", "constellation": "starlink",
     "query": "GROUP=starlink&FORMAT=csv", "size": 2_000_000,
     "about": "every Starlink satellite's orbit, as CelesTrak publishes it: no more often than every 2 hours"},
    {**CELESTRAK, "id": "celestrak-oneweb", "title": "Eutelsat OneWeb's orbits", "constellation": "oneweb",
     "query": "GROUP=oneweb&FORMAT=csv", "size": 120_000, "about": "every OneWeb satellite's orbit"},
    {**CELESTRAK, "id": "celestrak-hughesnet", "title": "HughesNet's satellites", "constellation": "hughesnet",
     "queries": [f"CATNR={n}&FORMAT=csv" for n in HUGHESNET], "size": 3_000,
     "about": "EchoStar XVII (Jupiter 1), XIX (Jupiter 2) and XXIV (Jupiter 3), geostationary, each its full cap"},
)

# liminal-libs 1.108.0 (Monday list item 25, street maps on the globe; the user, 2026-11-26: "From 64x" and "Your area
# only"): the countries' and the states' names and the states' boundaries (Natural Earth, public domain), the counties'
# names and the cities and towns (GeoNames, CC BY 4.0), and a region's major roads, buildings and counties' boundaries
# round your home place and each region you add (OpenStreetMap through the Overpass API, ODbL), each downloaded on your
# click with its size and its licence first. Their pages were read on 2026-11-26 (`VERIFIED_MAPS`), nothing
# downloaded: Natural Earth's countries page (ne_10m_admin_0_countries.zip, 4.7 MB, 5.1.1), its states and provinces
# page (ne_10m_admin_1_states_provinces.zip, 14.22 MB, 5.1.1; ne_10m_admin_1_states_provinces_lines.zip, 5.72 MB,
# 5.1.0) and its terms of use; GeoNames' export folder (cities500.zip, 13 MB, some 185,000 places; admin2Codes.txt,
# 2.3 MB) and its readme; the Overpass API's commons (about 10,000 queries and 1 GB a day) and its output formats.
# The label points' fields (LABEL_X, LABEL_Y, MIN_LABEL; longitude, latitude, min_label) are Natural Earth's own
# names of them; a file without them is refused in words when it is read, nothing kept.
VERIFIED_MAPS = "2026-11-26"
NATURAL_EARTH_COUNTRIES = NATURAL_EARTH_DOWNLOAD + "ne_10m_admin_0_countries.zip"  # 4.7 MB, 5.1.1 (2026-11-26)
NATURAL_EARTH_STATES = NATURAL_EARTH_DOWNLOAD + "ne_10m_admin_1_states_provinces.zip"  # 14.22 MB, 5.1.1
NATURAL_EARTH_STATE_LINES = NATURAL_EARTH_DOWNLOAD + "ne_10m_admin_1_states_provinces_lines.zip"  # 5.72 MB, 5.1.0
GEONAMES_PLACES = "https://download.geonames.org/export/dump/cities500.zip"  # 13 MB (2026-11-26)
GEONAMES_DIVISIONS = "admin2Codes.txt"  # beside it: 2.3 MB, the second-order divisions' names (2026-11-26)
NATURAL_EARTH_MAP_LICENCE = (
    "Natural Earth's data is in the public domain: its terms say every version of its map data on its website is, so "
    "it may be used in any way, changed or not, commercial uses included, with no permission asked. No credit is "
    "required; the page says \"Made with Natural Earth\", as Natural Earth suggests. These are its countries' and "
    "states' names, placed where its records say a label goes and from the zoom its records rank them at, and its "
    "states' and provinces' boundaries at 1:10m, which draw the borders as Natural Earth does: as they are on the "
    "ground, not as every country claims them. The file is asked at the link Natural Earth publishes on its own site, "
    "which sends it on once to naciscdn.org, Natural Earth's own CDN: no other host is followed. The data comes as it "
    "is.")
GEONAMES_PLACES_LICENCE = (
    "GeoNames' data is free under the Creative Commons Attribution 4.0 licence (creativecommons.org/licenses/by/4.0): "
    "it may be used, shared and adapted for any purpose, commercial uses included, as long as GeoNames is credited, "
    "the licence is linked and changes are said. So wherever its towns and counties are drawn the page says "
    "\"GeoNames\", linked to geonames.org. What is changed: a county (a second-order division) is named at the middle "
    "of its towns in the cities' file, GeoNames giving it no place of its own, and one with no town there is not "
    "named; a town is drawn from a zoom by its people. The two files are asked one after the other on the one click. "
    "The data comes as it is.")
OSM_REGION_LICENCE = (
    ODBL + " What is asked: the major roads (motorway, trunk, primary, secondary and tertiary, and their links), the "
    "buildings and the counties' boundaries (admin_level 6) of a region 20 km across round a place, your home place "
    "as the globe knows it or one you added, each way's tags and the places of its points alone (no node ids, nothing "
    "of who mapped it), in pieces of 0.05 degrees asked one after another of the public Overpass server, within its "
    "usage policy (about 10,000 queries and 1 GB a day). Of each way only its name or its number is kept, its points "
    "a metre apart at the nearest. The request holds the region's box and the kinds of way, never this machine's "
    "address.")
OSM_REGION_QUERY = ('[out:xml][timeout:120][bbox:{bbox}];(way["highway"~"^(motorway|trunk|primary|secondary|tertiary)'
                    '(_link)?$"];way["building"];way["boundary"="administrative"]["admin_level"="6"];);out tags geom '
                    'qt;')
MAPS_SETS = (
    {**NATURAL_EARTH, "id": "ne-countries", "title": "Countries' names", "layer": "countrynames",
     "url": NATURAL_EARTH_COUNTRIES, "member": "ne_10m_admin_0_countries", "size": 4_700_000, "stand_in": False,
     "licence": NATURAL_EARTH_MAP_LICENCE, "label": {"lon": "LABEL_X", "lat": "LABEL_Y", "rank": "MIN_LABEL"},
     "about": ("every country's name at the place Natural Earth labels it, from the zoom it ranks it at: its records "
               "alone are read, the borders being the globe's own")},
    {**NATURAL_EARTH, "id": "ne-states", "title": "States' and provinces' names", "layer": "statenames",
     "url": NATURAL_EARTH_STATES, "member": "ne_10m_admin_1_states_provinces", "size": 14_220_000,
     "stand_in": False, "licence": NATURAL_EARTH_MAP_LICENCE,
     "label": {"lon": "longitude", "lat": "latitude", "rank": "min_label"},
     "about": "every state's and province's name, some 4,600, each from the zoom Natural Earth ranks it at"},
    {**NATURAL_EARTH, "id": "ne-state-lines", "title": "States' and provinces' boundaries", "layer": "states",
     "url": NATURAL_EARTH_STATE_LINES, "member": "ne_10m_admin_1_states_provinces_lines", "size": 5_720_000,
     "stand_in": False, "licence": NATURAL_EARTH_MAP_LICENCE, "step": 0.01,
     "about": "the boundaries between states and provinces at 1:10m, a point kept every 0.01 degrees"},
    {"id": "geonames-places", "title": "Cities, towns and counties", "format": "geonames-places",
     "url": GEONAMES_PLACES, "also": [GEONAMES_DIVISIONS], "source": "GeoNames", "licence_name": "CC BY 4.0",
     "licence": GEONAMES_PLACES_LICENCE, "credit": GEONAMES_CREDIT, "size": 15_600_000, "most": 48 << 20,
     "wait": 180,
     "about": ("some 185,000 places of 500 people or more (cities from 32x), and the counties named at the middle of "
               "their towns (16x): two files, 15.3 MB, on one click")},
    {"id": "osm-streets", "title": "Major roads and buildings", "format": "osm-xml", "url": OVERPASS,
     "query": OSM_REGION_QUERY, "region": {"km": 20, "piece": 0.05}, "source": "OpenStreetMap, through the Overpass "
     "API", "licence_name": "ODbL 1.0", "licence": OSM_REGION_LICENCE, "credit": OSM_CREDIT, "size": 60_000_000,
     "most": 128 << 20, "step": 0.00001, "wait": 150,
     "about": ("a region 20 km across round your home place, or one you add: its major roads (64x), buildings (from "
               "64x by their size) and counties' boundaries; its size an estimate, some tens of MB in a city")},
)
SGP4_LICENCE = (
    "The sgp4 package (Brandon Rhodes) is free under the MIT licence: anyone may use, copy, change, merge, publish and "
    "pass it on, free of charge, as long as its copyright notice and the licence go with it. It comes with no "
    "warranty of any kind.")
SGP4_PYPI = "https://pypi.org/project/sgp4/"
# the sgp4 package the satellites are placed with (the library's Firewall base's SKY_PACKAGE), a wheel a machine (the
# user, 2026-11-26), their names, sizes and sha256 as PyPI's own file list of 2.27 gave them (2026-11-26): on x86-64
# with Python 3.11 or later its abi3 win_amd64 wheel, its C extension the faster; on any other machine (arm64 among
# them: PyPI has no Windows arm64 wheel of it) or Python, its pure Python wheel, the same math, slower
SGP4_WHEELS = {
    "win_amd64": {"name": "sgp4-2.27-cp311-abi3-win_amd64.whl", "folders": "d5/b5/"
                  "6e76ddece37a130c1c4c33a0ca2ae381c7aad733ca8e3d9b451594711fc0/", "size": 148_879,
                  "sha256": "827c63feb60987ad177c2c80f3a927e721ead2f444d6560cd2a4337ca90d2490"},
    "any": {"name": "sgp4-2.27-py3-none-any.whl", "folders": "78/cd/"
            "06dc91b31f2b919e788396c2cb5ad313d5ce0754321165343fd585c4be53/", "size": 123_299,
            "sha256": "5f3f5716649988b638fbe7fcda592830e0956f548ca273b93cfa5f75917b9087"},
}


def sgp4_wheel(machine: str | None = None, python: tuple | None = None) -> str:
    """The sgp4 wheel this machine gets (SGP4_WHEELS' key): win_amd64 on x86-64 (platform.machine AMD64) with Python
    3.11 or later, else the pure Python one."""
    import platform
    import sys
    machine = (platform.machine() if machine is None else machine).lower()
    python = tuple(sys.version_info[:2]) if python is None else tuple(python)
    return "win_amd64" if machine in ("amd64", "x86_64") and python >= (3, 11) else "any"


def sgp4_package(wheel: str | None = None) -> dict:
    """The sgp4 package's pin (the library's Package: version, url, name, size, sha256, licence) of a wheel of
    SGP4_WHEELS, this machine's when not given (sgp4_wheel)."""
    found = SGP4_WHEELS[sgp4_wheel() if wheel is None else wheel]
    return {"version": "2.27", "name": found["name"],
            "url": "https://files.pythonhosted.org/packages/" + found["folders"] + found["name"],
            "size": found["size"], "sha256": found["sha256"], "licence": SGP4_LICENCE, "licence_name": "MIT"}


SGP4_PACKAGE = sgp4_package()

INFRASTRUCTURE = (
    {**OSM, "id": "osm-datacentres", "title": "Data centres", "size": 2_000_000, "wait": 210,
     "about": "about 5,000 sites, and its few exchange points",
     "query": ('[out:json][timeout:180];(nwr["telecom"="data_center"];nwr["building"="data_center"];'
               'nwr["telecom"="internet_exchange"];);out tags center qt;')},
    # a submarine cable's telecom categories: the OSM wiki's own word for fibre (optical), the spellings mapped beside
    # it (taginfo, 2026-11-18: telephone 749, fibre_optic 366, fiber_optic 64, optical 5, telefon 2, telegraph,
    # communication and telephone/fibre_optic 1 each), telephone's and telegraph's; power, mooring, ferry, sensor and
    # the like are left out
    {**OSM, "id": "osm-cables", "title": "Submarine cables and landing stations", "size": 3_000_000, "wait": 210,
     "about": "about 1,200 cable ways and 60 landing stations",
     "query": ('[out:json][timeout:180];(way["seamark:type"="cable_submarine"]'
               '["seamark:cable_submarine:category"~"^(fibre_optic|fiber_optic|optical|telephone|telegraph|telefon|'
               'communication|telephone/fibre_optic)$"];'
               'way["communication"="line"]["location"="underwater"];way["communication"="line"]["submarine"="yes"];);'
               'out tags geom qt;nwr["telecom"="cable_landing_station"];out tags center qt;')},
    {**OSM, "id": "osm-lines", "title": "Telecom lines on land (partial)", "size": 15_000_000, "wait": 330,
     "about": "about 13,000 ways, none on power poles; no country is complete",
     "query": ('[out:json][timeout:300];(way["communication"="line"]["location"!="underwater"]["submarine"!="yes"]'
               '[!"power"];way["telecom"="line"];way["telecom"="cable"];);out tags geom qt;')},
    {"id": "wikidata", "title": "Exchange points, ground stations and teleports", "format": "sparql", "url": WDQS,
     "source": "Wikidata", "licence_name": "CC0", "licence": CC0, "credit": WIKIDATA_CREDIT, "size": 200_000,
     "wait": 90, "about": "about 340 places, some data centres among them",
     "query": ('SELECT DISTINCT ?item ?itemLabel ?kind ?coord ?operatorLabel WHERE { { VALUES ?kind { wd:Q1433061 '
               'wd:Q1349167 wd:Q10379228 } ?item wdt:P31 ?kind . } UNION { VALUES ?kind { wd:Q671224 } ?item '
               'wdt:P31/wdt:P279* ?kind . } OPTIONAL { ?item wdt:P625 ?own } OPTIONAL { ?item wdt:P159/wdt:P625 ?seat '
               '} OPTIONAL { ?item wdt:P131/wdt:P625 ?place } BIND(COALESCE(?own, ?seat, ?place) AS ?coord) '
               'FILTER(BOUND(?coord)) OPTIONAL { ?item wdt:P137 ?operator } SERVICE wikibase:label { '
               'bd:serviceParam wikibase:language "en" } }')},
    {"id": "emodnet-cables", "title": "Telecom cable routes in European waters", "format": "geojson",
     "url": EMODNET_WFS, "source": "EMODnet Human Activities, through its WFS", "licence_name": "CC BY 4.0",
     "licence": CC_BY, "credit": EMODNET_CREDIT, "size": 4_000_000, "wait": 120,
     "about": "actual routes in European waters, and French cables beyond, from six national sources",
     "query": ("service=WFS&version=1.1.0&request=GetFeature&typeName=" + ",".join(EMODNET_LAYERS)
               + "&outputFormat=application/json&srsName=EPSG:4326")},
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
    *GLOBE2_SETS,  # liminal-libs 1.104.0: fibre, roads and railways, backbones, RIPE Atlas, the satellites
    *MAPS_SETS,  # liminal-libs 1.108.0: the map's names, boundaries, towns, roads and buildings
)

OVERPASS_API = Api(
    name="Overpass API (OpenStreetMap)",
    maker="FOSSGIS (overpass-api.de), for OpenStreetMap",
    about=("A read-only API over OpenStreetMap's data, answering a query in Overpass QL with the map's elements that "
           "match it, by their tags. The globe's infrastructure is asked of its public server once a data set, on your "
           "click: the data centres and exchange points (each site's centre), the submarine cables of every telecom "
           "category with their routes and their landing stations, and the telecom lines on land (those on power poles "
           "left out), each with its tags alone (no node ids, no history, nothing of who mapped it). The answers are "
           "OpenStreetMap's contributors' work under the ODbL, credited on the globe, and are kept on this PC, so the "
           "globe asks nothing of anyone once they are in."),
    kind="query",
    base=OVERPASS,
    version="Overpass API 0.7.62, its public instance at overpass-api.de (two servers behind one name)",
    auth="none: no account and no key; the ODbL accepted on the page before a download",
    limits=("its usage policy: about 10,000 queries and 1 GB a day at most (a hundredth of that for regular use), no "
            "queries in parallel, an app naming itself in its User-Agent; HTTP 429 (too many) and 504 (no room now) "
            "when it is busy, which it often is; heavy and commercial use belong on servers of one's own. Asked once a "
            "data set on your click, the query's own time limit (180 or 300 s) waited for, once more a minute later "
            "when it is busy, ten minutes at most in all"),
    costs="",
    links=(
        Link("Overpass API", OSM_WIKI + "Overpass_API", "docs"),
        Link("Overpass QL", OSM_WIKI + "Overpass_API/Overpass_QL", "reference"),
        Link("The Overpass API user's manual", OVERPASS_DOC, "guide"),
        Link("The commons: the public instances' limits", OVERPASS_DOC + "preface/commons.html", "limits"),
        Link("Output formats", OVERPASS_DOC + "targets/formats.html", "reference"),
        Link("Telecoms in OpenStreetMap: their tags", OSM_WIKI + "Telecoms", "guide"),
        Link("OpenStreetMap's copyright and licence", "https://www.openstreetmap.org/copyright", "terms"),
        Link("The attribution guidelines", "https://osmfoundation.org/wiki/Licence/Attribution_Guidelines", "terms"),
        Link("The Open Database License 1.0", "https://opendatacommons.org/licenses/odbl/1-0/", "terms"),
    ),
    areas=(
        Area("Tag queries", "the elements that carry given tags, the whole planet or an area, as JSON",
             OSM_WIKI + "Overpass_API/Overpass_QL",
             covered=("three queries, one a data set: data centres and exchange points; submarine cables "
                      "(seamark:type=cable_submarine of the telecom categories: optical, fibre_optic and fiber_optic, "
                      "telephone, telegraph and their kin; communication=line under water) and landing stations; "
                      "telecom lines on land, those on power poles (power=*) left out")),
        Area("Places and routes", "an element's centre, its bounds or its whole geometry",
             OVERPASS_DOC + "targets/formats.html",
             covered="each site's centre (out tags center) and each line's route (out tags geom), their tags alone"),
        Area("Its usage policy", "the public instances' limits, and who should run a server of their own",
             OVERPASS_DOC + "preface/commons.html",
             covered=("one request a data set, on a click: no polling, no queries in parallel, the plugin's name and "
                      "version as its User-Agent")),
        Area("A region's roads and buildings", "the ways in a box, in XML, a piece at a time",
             OVERPASS_DOC + "targets/formats.html",
             covered=("liminal-libs 1.108.0: a region 20 km across round your home place or one you add, its major "
                      "roads, buildings and counties' boundaries (out tags geom, in XML), in pieces of 0.05 degrees "
                      "asked one after another, each read as it comes")),
        Area("Other outputs", "CSV, counts, and objects made by convert", OVERPASS_DOC + "targets/formats.html"),
        Area("History and changes", "the map as it was at a date, and what changed between two dates", OVERPASS_DOC),
        Area("A client's status", "its slots on the server and when they come free",
             OVERPASS_DOC + "preface/commons.html"),
    ),
    calls=(
        Call("GET https://overpass-api.de/api/interpreter?data=<query>", "a query's answer, as JSON", "Tag queries",
             used=("Download… and Update… on the World Wide Web tab's Internet infrastructure table, once you accept "
                   "the ODbL, run by the platform as a job (its progress in the plugin's panel; Cancel stops it): one "
                   "GET a data set, https on every hop, from overpass-api.de alone; stopped after 10 minutes, and when "
                   "the plugin is detached"),
             docs=OSM_WIKI + "Overpass_API/Overpass_QL"),
        Call("POST https://overpass-api.de/api/interpreter", "a query sent in the request's body", "Tag queries",
             docs=OSM_WIKI + "Overpass_API"),
        Call("GET https://overpass-api.de/api/status", "this client's slots, and the server's rate limit",
             "A client's status", docs=OVERPASS_DOC + "preface/commons.html"),
    ),
    verified=VERIFIED_NETSTAT,
)

WIKIDATA = Api(
    name="Wikidata Query Service",
    maker="the Wikimedia Foundation (Wikidata)",
    about=("The SPARQL endpoint over Wikidata, the free knowledge base: its items, their kinds and their statements, "
           "in the public domain (CC0). The globe asks it once, on your click, for the exchange points, data centres "
           "(of every kind: colocation centres among them), ground stations and teleports Wikidata knows with a place "
           "(each one's own coordinates, else its seat's or its town's), with their names and operators in English, "
           "and keeps the answer on this PC."),
    kind="query",
    base=WDQS,
    version="the Wikidata Query Service (SPARQL 1.1), as its user manual gives it",
    auth="none: no account and no key",
    limits=("a query runs 60 s at most; each client (its User-Agent and its address) has 60 s of processing a minute, "
            "30 failed queries a minute and 5 queries at once, and past them HTTP 429 with Retry-After (a client that "
            "goes on is banned for a while). Its User-Agent policy asks an automated client to name a contact: the "
            "plugin sends its name and version alone, so a refusal (HTTP 403) is said in words, and no contact is "
            "added. Asked once on your click, waited for 90 s"),
    costs="",
    links=(
        Link("The Wikidata Query Service user manual", WDQS_MANUAL, "docs"),
        Link("The SPARQL query service", WIKIDATA_WIKI + "Wikidata:SPARQL_query_service", "guide"),
        Link("Its query limits", WIKIDATA_WIKI + "Wikidata:SPARQL_query_service/query_limits", "limits"),
        Link("SPARQL 1.1 Query Language", "https://www.w3.org/TR/sparql11-query/", "spec"),
        Link("The User-Agent policy",
             "https://foundation.wikimedia.org/wiki/Policy:Wikimedia_Foundation_User-Agent_Policy", "terms"),
        Link("Wikidata's licensing", WIKIDATA_WIKI + "Wikidata:Licensing", "terms"),
        Link("CC0 1.0", "https://creativecommons.org/publicdomain/zero/1.0/", "terms"),
    ),
    areas=(
        Area("SPARQL queries", "items and their statements, matched by a query, as JSON", WDQS_MANUAL,
             covered=("one query: internet exchange points (Q1433061), data centres (Q671224, and its subclasses "
                      "through P279*), ground stations (Q1349167) and teleports (Q10379228), each with its place")),
        Area("The label service", "an item's name in a language asked for", WDQS_MANUAL,
             covered="each place's and its operator's name, in English"),
        Area("Its usage limits", "a query's time, a client's share, its User-Agent",
             WIKIDATA_WIKI + "Wikidata:SPARQL_query_service/query_limits",
             covered="one request, on a click, with the plugin's name and version"),
        Area("An item's own data", "an item's whole record as JSON (Special:EntityData)",
             WIKIDATA_WIKI + "Wikidata:Data_access"),
        Area("Federated queries", "a query that asks other SPARQL endpoints too", WDQS_MANUAL),
    ),
    calls=(
        Call("GET https://query.wikidata.org/sparql?format=json&query=<query>", "a query's results, as JSON",
             "SPARQL queries",
             used=("Download… and Update… on the World Wide Web tab's Internet infrastructure table, run by the "
                   "platform as a job: one GET, https on every hop, from query.wikidata.org alone"),
             docs=WDQS_MANUAL),
        Call("POST https://query.wikidata.org/sparql", "a query sent in the request's body (not cached)",
             "SPARQL queries", docs=WDQS_MANUAL),
        Call("GET https://www.wikidata.org/wiki/Special:EntityData/<item>.json", "an item's whole record",
             "An item's own data", docs=WIKIDATA_WIKI + "Wikidata:Data_access"),
    ),
    verified=VERIFIED_NETSTAT,
)

EMODNET = Api(
    name="EMODnet Human Activities (WFS)",
    maker="EMODnet (the European Commission's marine data network); data originator Cogea Srl",
    about=("The European Marine Observation and Data Network's Human Activities portal serves its layers through "
           "GeoServer as an OGC Web Feature Service. Its telecommunication cables' actual routes, as six national "
           "sources gave them (Germany's BSH, Spain's CICA, France's SHOM and SIGCables, Malta's IOI-MOC, the United "
           "Kingdom's OGA; Dutch cables withheld by their source), are asked once on your click, as GeoJSON with their "
           "coordinates longitude first, and drawn on the globe as submarine cables, credited as their record asks."),
    kind="query",
    base=EMODNET_WFS,
    version="WFS 1.1.0 (it offers 1.0.0, 1.1.0 and 2.0.0) on GeoServer, as its capabilities said on 2026-11-17",
    auth="none: no account and no key; CC BY 4.0 accepted on the page before a download",
    limits=("none named: its capabilities say Fees NONE and AccessConstraints NONE, and up to 1,000,000 features an "
            "answer; it is served behind Cloudflare. Asked once on your click, waited for 120 s"),
    costs="",
    links=(
        Link("EMODnet Human Activities", EMODNET_PORTAL + "human-activities", "docs"),
        Link("Cables, telecommunication, actual routes: the record", EMODNET_RECORD, "reference"),
        Link("The WFS's capabilities", EMODNET_WFS + "?service=WFS&request=GetCapabilities", "reference"),
        Link("GeoServer's WFS output formats", GEOSERVER_WFS + "outputformats/", "reference"),
        Link("GeoServer's axis ordering", GEOSERVER_WFS + "axis_order/", "guide"),
        Link("OGC Web Feature Service", "https://www.ogc.org/standards/wfs/", "spec"),
        Link("The EMODnet portal", EMODNET_PORTAL, "docs"),
        Link("CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/", "terms"),
    ),
    areas=(
        Area("Telecom cable routes", "the actual routes of telecommunication cables in European waters", EMODNET_RECORD,
             covered=("the six telecom layers in one GetFeature, as GeoJSON, longitude first (srsName=EPSG:4326, "
                      "which GeoServer reads as longitude and latitude; urn:ogc:def:crs:EPSG::4326 is latitude "
                      "first)")),
        Area("Its capabilities", "what the service offers: its layers, formats and coordinate systems",
             EMODNET_WFS + "?service=WFS&request=GetCapabilities"),
        Area("Power cables", "the same sources' power cables (the pcables layers): not telecom", EMODNET_RECORD),
        Area("The map service (WMS)", "the same layers drawn as pictures", EMODNET_PORTAL + "human-activities"),
        Area("The record's download", "the routes as a shapefile and a geodatabase in one zip", EMODNET_RECORD),
    ),
    calls=(
        Call("GET https://ows.emodnet-humanactivities.eu/geoserver/emodnet/wfs?service=WFS&version=1.1.0"
             "&request=GetFeature&typeName=<the six layers>&outputFormat=application/json&srsName=EPSG:4326",
             "the six layers' features, as GeoJSON", "Telecom cable routes",
             used=("Download… and Update… on the World Wide Web tab's Internet infrastructure table, run by the "
                   "platform as a job: one GET, https on every hop, from ows.emodnet-humanactivities.eu alone"),
             docs=GEOSERVER_WFS + "outputformats/"),
        Call("GET https://ows.emodnet-humanactivities.eu/geoserver/emodnet/wfs?service=WFS&request=GetCapabilities",
             "what the service offers", "Its capabilities", docs=GEOSERVER_WFS + "outputformats/"),
        Call("GET https://ows.emodnet-humanactivities.eu/geoserver/emodnet/wfs?service=WFS&request=DescribeFeatureType",
             "a layer's properties", "Its capabilities", docs="https://www.ogc.org/standards/wfs/"),
    ),
    verified=VERIFIED_NETSTAT,
)

TOPOLOGY_ZOO = Api(
    name="Internet Topology Zoo (GitHub)",
    maker="Adelaide University (S. Knight, H. Nguyen, N. Falkner, R. Bowden, M. Roughan); its repository on GitHub",
    about=("261 maps of networks' backbones (some networks mapped in several years), transcribed from the operators' "
           "own public maps of about 2010 and 2011: "
           "research and education networks (GÉANT, Internet2, ESnet, RENATER, NORDUnet and more) and carriers "
           "(Sprint, UUNET, Cogent, NTT, Hurricane Electric and more), each with its points of presence, their places "
           "(at their cities) and the links between them. Its repository keeps them as a long-term store, not updated. "
           "The globe asks for its archive of GML maps once, on your click (0.35 MB), unpacks it in memory alone, and "
           "draws each network's newest map as backbones and their points of presence, credited as its licence asks: "
           "logical links between cities, not the routes of fibre, and not today's networks."),
    kind="feed",
    base=ZOO_GML,
    version=("its repository's main branch as read on 2026-11-19: gml.tar.gz, 348,613 bytes, one GML file a map "
             "(the maps' own dates: about 2010 and 2011, older ones of some networks beside them)"),
    auth="none: no account and no key; CC BY 4.0 accepted on the page before a download",
    limits="none named for one file; asked once on your click, waited for 60 s",
    costs="",
    links=(
        Link("The Internet Topology Zoo's repository", ZOO_REPO, "docs"),
        Link("Its licence (CC BY 4.0)", ZOO_RAW + "LICENSE", "terms"),
        Link("Adelaide University's record (Research Data Australia)", ZOO_RECORD, "reference"),
        Link("The data set's DOI", ZOO_DOI, "reference"),
        Link("Its points of presence, as Netzschleuder keeps them", NETZSCHLEUDER, "reference"),
        Link("CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/", "terms"),
    ),
    areas=(
        Area("The networks' maps in GML", "every network's map in GML, one gzipped tar archive", ZOO_REPO,
             covered=("the archive, asked once on your click and unpacked in memory alone: of each network its newest "
                      "map, from 2000 on, its own points of presence with a place and the links between them")),
        Area("The same maps in GraphML", "the maps in GraphML (XML), in an archive of their own", ZOO_REPO),
        Area("Each network's own file", "one network's map, by its name, in GML or GraphML", ZOO_REPO),
        Area("The data set's records", "its record at Research Data Australia and its DOI at figshare", ZOO_RECORD),
    ),
    calls=(
        Call(f"GET {ZOO_GML}", "every network's map in GML, one gzipped tar archive", "The networks' maps in GML",
             used=("Download… and Update… on the World Wide Web tab's Internet infrastructure table, once you accept "
                   "CC BY 4.0, run by the platform as a job: one GET, https on every hop, from "
                   "raw.githubusercontent.com alone"),
             docs=ZOO_REPO),
        Call(f"GET {ZOO_RAW}graphml.tar.gz", "every network's map in GraphML, one gzipped tar archive",
             "The same maps in GraphML", docs=ZOO_REPO),
        Call(f"GET {ZOO_RAW}graphml/<network>.graphml", "one network's map in GraphML", "Each network's own file",
             docs=ZOO_REPO),
    ),
    verified=VERIFIED_GLOBE,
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
        Area("The towns and the counties", "the places of 500 people or more (cities500.zip) and the second-order "
             "divisions' names (admin2Codes.txt)", "https://download.geonames.org/export/dump/",
             covered=("liminal-libs 1.108.0: both files on one click, the towns drawn from 32x by their people and "
                      "each county named at the middle of its towns from 16x")),
        Area("Its other files", "all its places, by country, and the other towns' files",
             "https://download.geonames.org/export/dump/"),
        Area("Its web services", "searches and lookups, with an account", "https://www.geonames.org/export/"),
    ),
    calls=(
        Call(f"GET {GEONAMES_CITIES}", "the cities of 15,000 people or more", "The cities",
             used=("Download… on the World Wide Web tab's Internet infrastructure table, once, on your word, as a job "
                   "the page may cancel; https on every hop, to this host alone"),
             docs="https://download.geonames.org/export/dump/"),
        Call(f"GET {GEONAMES_PLACES}", "the places of 500 people or more", "The towns and the counties",
             used=("Download… of Cities, towns and counties on the World Wide Web tab, on your word, as a job the "
                   "page may cancel; https on every hop, to this host alone"), docs="https://download.geonames.org/export/dump/"),
        Call(f"GET {GEONAMES_PLACES.rsplit('/', 1)[0]}/{GEONAMES_DIVISIONS}", "the second-order divisions' names",
             "The towns and the counties", used="asked right after the places' file on the World Wide Web tab, on the "
             "same click",
             docs="https://download.geonames.org/export/dump/"),
    ),
    verified=ROUTERS_VERIFIED,
)

# liminal-libs 1.104.0: the cards of the globe's newer sources (GLOBE2_SETS above), their pages read on 2026-11-26
NATURAL_EARTH_API = Api(
    name="Natural Earth (1:10m roads and railways)",
    maker="Natural Earth (NACIS and its volunteers)",
    about=("A public domain map of the world at three scales. The globe asks for three of its 1:10m files once each, "
           "on your click: the major roads, North America's roads and the railways, each a zipped ESRI shapefile read "
           "in memory by the library "
           "(its shapefile reader: longitude and latitude in WGS 84 alone), ferries left out, a vertex kept every 0.05 "
           "degrees. They are drawn dashed, as a stand-in for fibre where none is mapped: a route found along them "
           "alone says so, and one along real fibre, cables or backbones is preferred wherever one is near enough."),
    kind="feed",
    base=NATURAL_EARTH_DOWNLOAD,
    version=("ne_10m_roads.zip 5.0.0 (8.66 MB), ne_10m_roads_north_america.zip 4.0.0 (45.57 MB) and "
             "ne_10m_railroads.zip 4.0.0 (14.42 MB), as their pages said on 2026-11-26; each link sends the file on to "
             "naciscdn.org, Natural Earth's own CDN"),
    auth="none: no account and no key",
    limits="none named; asked once a file on your click, the one redirect to naciscdn.org followed and no other",
    costs="",
    links=(
        Link("Natural Earth's 1:10m cultural vectors", NATURAL_EARTH_SITE + "downloads/10m-cultural-vectors/", "docs"),
        Link("Roads", NATURAL_EARTH_SITE + "downloads/10m-cultural-vectors/roads/", "reference"),
        Link("Railroads", NATURAL_EARTH_SITE + "downloads/10m-cultural-vectors/railroads/", "reference"),
        Link("Its terms of use (public domain)", NATURAL_EARTH_SITE + "about/terms-of-use/", "terms"),
    ),
    areas=(
        Area("Roads", "the world's major roads at 1:10m, with their kind, class and number", NATURAL_EARTH_SITE
             + "downloads/10m-cultural-vectors/roads/",
             covered="every road but the ferries (featurecla Ferry), as the roads layer"),
        Area("Railroads", "the world's railways at 1:10m", NATURAL_EARTH_SITE
             + "downloads/10m-cultural-vectors/railroads/",
             covered="every railway but the train ferries, as the railways layer"),
        Area("North America's roads", "a denser file of North America's roads (45.6 MB)", NATURAL_EARTH_SITE
             + "downloads/10m-cultural-vectors/roads/",
             covered="every road but the ferries, into the roads layer, its limit raised to 96 MB for it alone"),
        Area("Countries and states", "the countries and the states and provinces at 1:10m, their names, label "
             "points and ranks, and the states' boundary lines", NATURAL_EARTH_SITE
             + "downloads/10m-cultural-vectors/10m-admin-1-states-provinces/",
             covered=("liminal-libs 1.108.0: the countries' and the states' names at their label points, from the "
                      "zoom their ranks say (their records alone read), and the states' boundary lines")),
        Area("The rest of its map", "places, rivers, relief and more, at 1:10m, 1:50m and 1:110m",
             NATURAL_EARTH_SITE + "downloads/"),
    ),
    calls=(
        Call("GET " + NATURAL_EARTH_DOWNLOAD + "<file>.zip", "a zipped shapefile, sent on to naciscdn.org", "Roads",
             used=("Download… and Update… on the World Wide Web tab's Internet infrastructure table, run by the "
                   "platform as a job: one GET a file, https on every hop, its one redirect to naciscdn.org alone"),
             docs=NATURAL_EARTH_SITE + "downloads/10m-cultural-vectors/roads/"),
        Call("GET " + NATURAL_EARTH_DOWNLOAD + "ne_10m_admin_<0 or 1>_<file>.zip", "the countries' and the states' "
             "files, sent on to naciscdn.org", "Countries and states",
             used=("Download… of each of the three on the World Wide Web tab's Internet infrastructure "
                   "table, on your click, as the roads are"),
             docs=NATURAL_EARTH_SITE + "downloads/10m-cultural-vectors/10m-admin-0-countries/"),
    ),
    verified=VERIFIED_GLOBE2,
)

AFTERFIBRE_API = Api(
    name="AfTerFibre (NSRC)",
    maker="the Network Startup Resource Center (NSRC), its map now at opentelecomdata.org",
    about=("AfTerFibre maps Africa's terrestrial fibre, live and planned, from its operators' and contributors' "
           "reports. Its site no longer offers a file: its fibre is served only as its map's vector tiles (Mapbox "
           "Vector Tiles), so the globe asks for the 56 tiles that cover Africa at zoom 5, one after another on your "
           "one click, and reads them in memory (the library's tile reader). Of each route only who runs it, whose it "
           "is, whether it is lit and its country are kept: its contributors' names and e-mail addresses, in every "
           "tile, are never decoded or kept. Its undersea layer is TeleGeography's and is never asked for."),
    kind="feed",
    base=AFTERFIBRE_TILES,
    version="its map's tiles (layer fiber, zooms 2 to 14) as its TileJSON gave them on 2026-11-26",
    auth=("none: no account and no key; its licence unconfirmed (CC BY 4.0, as records elsewhere say), accepted on "
          "the page before a download"),
    limits="none named; 56 tiles asked one after another on your click, 2 MB a tile and 128 tiles at most",
    costs="",
    links=(
        Link("AfTerFibre's map", AFTERFIBRE_SITE, "docs"),
        Link("Its tiles' description (TileJSON)", "https://d316kar6yg8hyq.cloudfront.net/africa-fiber.json",
             "reference"),
        Link("The Mapbox Vector Tile specification", "https://github.com/mapbox/vector-tile-spec", "spec"),
        Link("CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/", "terms"),
    ),
    areas=(
        Area("Fibre on land", "Africa's terrestrial fibre routes, live and planned, by operator and country",
             AFTERFIBRE_SITE, covered="the fiber layer at zoom 5: who runs a route, whose it is, lit or not, country"),
        Area("Its finer zooms", "the same routes drawn closer, at zooms 6 to 14", AFTERFIBRE_SITE),
        Area("Its undersea layer", "submarine cables, another maker's (TeleGeography): not asked for", AFTERFIBRE_SITE),
    ),
    calls=(
        Call("GET https://d316kar6yg8hyq.cloudfront.net/africa-fiber/5/<x>/<y>.mvt", "one map tile of the fibre",
             "Fibre on land",
             used=("Download… and Update… on the World Wide Web tab's Internet infrastructure table, run by the "
                   "platform as a job: the 56 tiles one after another, https, from d316kar6yg8hyq.cloudfront.net "
                   "alone; a missing tile is an empty one, any other failure stops it with nothing kept"),
             docs="https://github.com/mapbox/vector-tile-spec"),
    ),
    verified=VERIFIED_GLOBE2,
)

TOPOHUB_API = Api(
    name="TopoHub (GitHub)",
    maker="Piotr Jurkiewicz (AGH University of Krakow); its repository on GitHub",
    about=("A collection of network topologies, among them a model of the world's backbones: its cities, the land "
           "links between them and the submarine cables' landing points and links, each link with its length. The "
           "globe asks for its world file once, on your click (1.04 MB), draws its links as the backbone model layer "
           "and its cities as a layer of their own, and gives its cities and links to the composite database as "
           "evidence of a model, the weakest kind: a model, not an operator's map. No licence is stated for its "
           "data."),
    kind="feed",
    base=TOPOHUB_WORLD,
    version="its master branch as read on 2026-11-26: data/backbone/world.json, networkx node-link JSON",
    auth="none: no account and no key",
    limits="none named for one file; asked once on your click, waited for 60 s",
    costs="",
    links=(
        Link("TopoHub's repository", TOPOHUB_REPO, "docs"),
        Link("Its backbone models", TOPOHUB_REPO + "/tree/master/data/backbone", "reference"),
        Link("Its licence (MIT)", TOPOHUB_REPO + "/blob/master/LICENSE", "terms"),
    ),
    areas=(
        Area("The world's backbone model", "cities, landing points and the links between them, with their lengths",
             TOPOHUB_REPO + "/tree/master/data/backbone",
             covered="world.json: each node with a place, each link between two of them, seacable or land"),
        Area("Its regions", "the same model by region, each also without its submarine cables",
             TOPOHUB_REPO + "/tree/master/data/backbone"),
        Area("Its other topologies", "networks of CAIDA, SNDlib, the Topology Zoo and Gabriel graphs", TOPOHUB_REPO),
    ),
    calls=(
        Call("GET " + TOPOHUB_WORLD, "the world's backbone model", "The world's backbone model",
             used=("Download… and Update… on the World Wide Web tab's Internet infrastructure table, run by the "
                   "platform as a job: one GET, https on every hop, from raw.githubusercontent.com alone"),
             docs=TOPOHUB_REPO),
    ),
    verified=VERIFIED_GLOBE2,
)

RIPE_ATLAS = Api(
    name="RIPE Atlas",
    maker="the RIPE NCC",
    about=("The RIPE NCC's network of probes and anchors that measure the internet. The globe asks for three "
           "things, each on your click: the archive of every probe and anchor (its place, country and networks), drawn "
           "as the probes layer; then, with it, the newest result of the built-in IPv4 traceroute (measurement 5151) "
           "of every connected probe, anchors among them, and of the IPv6 one (6152) of every connected probe with "
           "IPv6, 300 probes a request: a router answering within a millisecond of its probe is placed at the probe, "
           "and each two answering hops in a row are a link, both given to the composite database. Private addresses "
           "and this machine's own are never kept."),
    kind="rest",
    base="https://atlas.ripe.net/api/v2/",
    version="its REST API v2 and its probes archive's meta-latest, as read on 2026-11-26",
    auth="none for public measurements' results and the probes archive: no account and no key",
    limits=("its terms (3.5): commercial use needs the RIPE NCC's permission (art. 4.5), its databases passed on only "
            "with its written authorisation (art. 10.2); its latest results are cached for 5 minutes. Asked once on "
            "your click: the archive in one request, each measurement's results one request for each 300 probes "
            "(about 40 for IPv4: some 50 MB, its limit raised to 100 MB for it alone)"),
    costs="",
    links=(
        Link("RIPE Atlas's documentation", "https://atlas.ripe.net/docs/", "docs"),
        Link("Its probes archive", "https://ftp.ripe.net/ripe/atlas/probes/archive/", "reference"),
        Link("The built-in traceroute, IPv4 (5151)", "https://atlas.ripe.net/measurements/5151/", "reference"),
        Link("The built-in traceroute, IPv6 (6152)", "https://atlas.ripe.net/measurements/6152/", "reference"),
        Link("Its terms and conditions", "https://atlas.ripe.net/legal/", "terms"),
    ),
    areas=(
        Area("Probes and anchors", "every probe's and anchor's place, country, networks and status, daily",
             "https://ftp.ripe.net/ripe/atlas/probes/archive/",
             covered="meta-latest: each one's id, place, country, networks, whether an anchor, its status"),
        Area("Latest results", "a measurement's newest result from each probe asked",
             "https://atlas.ripe.net/docs/",
             covered="measurements 5151's and 6152's, every connected probe's, 300 a request"),
        Area("The daily dumps", "every public result of a day, about 72 GB: not asked for",
             "https://atlas.ripe.net/docs/"),
        Area("Measurements of one's own", "traceroutes and pings asked of probes, with an account and credits",
             "https://atlas.ripe.net/docs/"),
    ),
    calls=(
        Call("GET " + ATLAS_PROBES, "every probe and anchor, bzip2 JSON", "Probes and anchors",
             used=("Download… on the World Wide Web tab's Internet infrastructure table, run by the platform as a "
                   "job: one GET, https, from ftp.ripe.net alone"),
             docs="https://ftp.ripe.net/ripe/atlas/probes/archive/"),
        Call("GET " + ATLAS_LATEST + "?format=json&probe_ids=<300 probes>", "the probes' newest IPv4 traceroutes",
             "Latest results",
             used=("Download… on the World Wide Web tab once the probes are in, run by the platform as a job: one GET "
                   "for each 300 connected probes, one after another, https, from atlas.ripe.net alone"),
             docs="https://atlas.ripe.net/docs/"),
        Call("GET " + ATLAS_LATEST6 + "?format=json&probe_ids=<300 probes>", "the probes' newest IPv6 traceroutes",
             "Latest results",
             used=("Download… on the World Wide Web tab once the probes are in, as the IPv4 one: the connected probes "
                   "with IPv6 alone"),
             docs="https://atlas.ripe.net/docs/"),
    ),
    verified=VERIFIED_GLOBE2,
)

CELESTRAK_API = Api(
    name="CelesTrak (GP orbits)",
    maker="CelesTrak (T.S. Kelso); orbits from the US Space Force's 18th Space Defense Squadron",
    about=("CelesTrak publishes every tracked satellite's general perturbations elements, by group or by catalogue "
           "number. The globe asks for three constellations' orbits, each first on your click: Starlink's and "
           "OneWeb's "
           "groups, and HughesNet's three geostationary satellites by their numbers (one request each), as CSV, "
           "compressed. They are kept in the plugin's own database and placed with the sgp4 package, each satellite's "
           "footprint the ground that sees it 25 degrees above the horizon or more (a geostationary one's its full "
           "cap), all of a constellation's drawn as one area in its own colour. After your first download they are "
           "fetched again by themselves every 2 hours at the soonest while the World Wide Web tab is open."),
    kind="feed",
    base=CELESTRAK_GP,
    version="its GP data (CSV, the OMM fields) as its formats page gave it on 2026-11-26",
    auth="none: no account and no key",
    limits=("its usage policy: once an update at most (every 2 hours), compressed, only an OK answer used, any other "
            "stops the download and is said to you, nothing after a 500 or 503 for 15 minutes, and more than 50 "
            "errors in 2 hours blocks the address. Asked first on your click, then again by itself every 2 hours at "
            "the soonest while the World Wide Web tab is open (never while it is closed), Update… not offered before "
            "2 hours, any answer but OK stopping that until you update it yourself"),
    costs="",
    links=(
        Link("GP data formats", "https://celestrak.org/NORAD/documentation/gp-data-formats.php", "docs"),
        Link("Current GP element sets", "https://celestrak.org/NORAD/elements/", "reference"),
        Link("Its usage policy", "https://celestrak.org/usage-policy.php", "limits"),
    ),
    areas=(
        Area("Groups", "every satellite of a group (starlink, oneweb, ...)",
             "https://celestrak.org/NORAD/documentation/gp-data-formats.php",
             covered="GROUP=starlink and GROUP=oneweb, as CSV"),
        Area("Catalogue numbers", "one satellite by its number (CATNR)",
             "https://celestrak.org/NORAD/documentation/gp-data-formats.php",
             covered="CATNR=38551, 41893 and 57479: EchoStar XVII, XIX and XXIV, HughesNet's, each its full cap"),
        Area("Other formats", "TLE, XML, KVN and JSON", "https://celestrak.org/NORAD/documentation/gp-data-formats.php"),
        Area("The satellite catalogue", "every object's launch, owner and status (SATCAT)",
             "https://celestrak.org/satcat/"),
    ),
    calls=(
        Call("GET " + CELESTRAK_GP + "?GROUP=<group>&FORMAT=csv", "a group's orbits as CSV", "Groups",
             used=("Download… and Update… on the World Wide Web tab's Internet infrastructure table, run by the "
                   "platform as a job, then again by itself while the tab is open: one GET a constellation, gzip "
                   "asked, https, from celestrak.org alone"),
             docs="https://celestrak.org/NORAD/documentation/gp-data-formats.php"),
        Call("GET " + CELESTRAK_GP + "?CATNR=<number>&FORMAT=csv", "one satellite's orbit as CSV",
             "Catalogue numbers",
             used="HughesNet's three, on the World Wide Web tab, one after another on the one click",
             docs="https://celestrak.org/NORAD/documentation/gp-data-formats.php"),
    ),
    verified=VERIFIED_GLOBE2,
)

SGP4_API = Api(
    name="sgp4 (PyPI)",
    maker="Brandon Rhodes, on PyPI",
    about=("The SGP4 orbit propagator for Python: from a satellite's published elements, where it is at a given "
           "moment. The globe places the satellites with it, and with nothing else: it is offered on the World Wide "
           "Web tab beside the data sets, its size, sha256 and licence said first, downloaded on your click, every file "
           "checked against the wheel's RECORD, unpacked into the data folder's packages/ and imported from there "
           "alone. Nothing is installed into Python itself. Until it is downloaded the satellites' layer says it needs "
           "it and draws nothing."),
    kind="sdk",
    base=SGP4_PYPI,
    version=f"sgp4 {SGP4_PACKAGE['version']}, {SGP4_PACKAGE['name']}, as PyPI's file list gave it on 2026-11-26",
    auth="none: no account and no key; its MIT licence accepted on the page before the download",
    limits="one file asked once on your click, its size and sha256 checked",
    costs="",
    links=(
        Link("sgp4 on PyPI", SGP4_PYPI, "docs"),
        Link("Its source", "https://github.com/brandon-rhodes/python-sgp4", "source"),
    ),
    areas=(
        Area("Propagation", "a satellite's position and velocity at a moment, from its elements (TEME)", SGP4_PYPI,
             covered="every satellite of the downloaded constellations, now and a minute later"),
        Area("OMM elements", "a satellite set up from its OMM fields, as CelesTrak's CSV gives them", SGP4_PYPI,
             covered="each kept orbit"),
        Area("Arrays", "many satellites at many moments in one call (SatrecArray)", SGP4_PYPI,
             covered="a constellation at once"),
        Area("Two-line elements", "a satellite set up from its two TLE lines, and its elements written back",
             SGP4_PYPI),
    ),
    calls=(
        Call("GET " + SGP4_PACKAGE["url"], "the package's wheel", "Propagation",
             used=("Download the sgp4 package on the World Wide Web tab, run by the platform as a job: one GET, https, "
                   "from files.pythonhosted.org alone"),
             docs=SGP4_PYPI),
    ),
    verified=VERIFIED_GLOBE2,
)

GLOBE2 = (NATURAL_EARTH_API, AFTERFIBRE_API, TOPOHUB_API, RIPE_ATLAS, CELESTRAK_API, SGP4_API)
