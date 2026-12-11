# DoH IP blocklist (filtered)

IPv4 addresses of public DNS-over-HTTPS resolvers, for a UniFi firewall IP list (Source: Dynamic).

- Source: [dibdot/DoH-IP-blocklists](https://github.com/dibdot/DoH-IP-blocklists) `doh-ipv4.txt`
- Filtered: shared Cloudflare proxy and Vercel ranges are removed (they host thousands of unrelated sites). Cloudflare's own `cloudflare-dns.com` resolver IPs are kept.
- Format: one IPv4 per line, no comments.
- Updated daily by GitHub Actions.

Raw URL: `https://raw.githubusercontent.com/cookiebytespt/doh-blocklist/main/doh-ipv4.txt`
