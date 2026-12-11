import ipaddress,re,sys
shared={'cloudflare':["173.245.48.0/20","103.21.244.0/22","103.22.200.0/22","103.31.4.0/22","141.101.64.0/18","108.162.192.0/18","190.93.240.0/20","188.114.96.0/20","197.234.240.0/22","198.41.128.0/17","162.158.0.0/15","104.16.0.0/13","104.24.0.0/14","172.64.0.0/13","131.0.72.0/22"],
'vercel':["76.76.21.0/24","66.33.60.0/24","216.198.79.0/24","64.29.17.0/24","216.150.1.0/24","216.150.16.0/24"]}
nets={k:[ipaddress.ip_network(n) for n in v] for k,v in shared.items()}
keep,drop=[],{}
for line in open(sys.argv[1]):
    m=re.match(r'\s*(\d+\.\d+\.\d+\.\d+)\s*(?:#\s*(.*))?',line)
    if not m: continue
    ip=ipaddress.ip_address(m.group(1)); names=m.group(2) or ''
    hit=next((k for k,v in nets.items() if any(ip in n for n in v)),None)
    if hit and 'cloudflare-dns.com' not in names:
        drop.setdefault(hit,[]).append(str(ip)); continue
    if ip.is_private or ip.is_reserved or ip.is_loopback: drop.setdefault('private',[]).append(str(ip)); continue
    keep.append(ip)
keep=sorted(set(keep))
open(sys.argv[2],'w').write('\n'.join(map(str,keep))+'\n')
print('kept',len(keep)); print({k:len(v) for k,v in drop.items()})
