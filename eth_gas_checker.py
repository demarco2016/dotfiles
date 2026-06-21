import urllib.request, json
from datetime import datetime
HEADERS = {'Content-Type': 'application/json', 'User-Agent': 'Mozilla/5.0'}
RPC = 'https://rpc.flashbots.net'
def rpc_call(m, p=[]):
    d = json.dumps({'jsonrpc':'2.0','method':m,'params':p,'id':1}).encode()
    r = urllib.request.Request(RPC, data=d, headers=HEADERS)
    with urllib.request.urlopen(r, timeout=10) as x: return json.loads(x.read().decode())
b = int(rpc_call('eth_getBlockByNumber',['latest',False])['result']['baseFeePerGas'],16)/1e9
u = lambda g: round((g*1e-9)*21000*3500, 4)
print('Base Fee:', round(b,3), 'Gwei')
print('Slow:', round(b+0.1,2), 'Gwei ~$' + str(u(b+0.1)))
print('Normal:', round(b+1.0,2), 'Gwei ~$' + str(u(b+1.0)))
print('Fast:', round(b+2.0,2), 'Gwei ~$' + str(u(b+2.0)))
