// Scope abook's hard-coded home output to this project, without changing HOME.
const os = require('node:os');
const path = require('node:path');
if (!process.env.BRANDOS_ABOOK_HOME) throw new Error('Use scripts/abook.py');
os.homedir = () => path.resolve(process.env.BRANDOS_ABOOK_HOME);
if (process.env.BRANDOS_ABOOK_OFFLINE === '1') {
  const blocked = () => { throw new Error('abook está em modo local, sem chamadas de rede.'); };
  globalThis.fetch = blocked;
  for (const protocol of ['node:http', 'node:https']) {
    const transport = require(protocol);
    transport.request = blocked;
    transport.get = blocked;
  }
}
