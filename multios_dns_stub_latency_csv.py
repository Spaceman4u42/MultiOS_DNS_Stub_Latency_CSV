import os,json
print(json.dumps(dict(tool='MultiOS_DNS_Stub_Latency_CSV',load=os.getloadavg())))
