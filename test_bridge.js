/* Simulation locale du module Overwolf généré. Aucun appel réseau réel. */
'use strict';
const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');

async function main() {
  const calls = [], features = [], listeners = {};
  let sharing = false;
  const register = key => ({addListener: fn => {listeners[key] = fn;}});
  const proof = 'b'.repeat(64), auth = 'a'.repeat(64);
  const sandbox = vm.createContext({
    AbortController, setTimeout: () => 1, clearTimeout: () => {},
    setInterval: () => 1,
    fetch: async (url, opts) => {
      assert.equal(url, 'http://127.0.0.1:48954/');
      assert.equal(opts.redirect, 'error');
      assert.equal(opts.credentials, 'omit');
      const body = JSON.parse(opts.body);
      assert.equal(body.auth, auth);
      calls.push(body);
      return {ok: true, text: async () => proof + (sharing ? '+' : '')};
    },
    overwolf: {games: {
      getRunningGameInfo: cb => cb({isRunning: true, classId: 8954}),
      onGameInfoUpdated: register('game'),
      events: {
        setRequiredFeatures: (values, cb) => {features.push(Array.from(values)); cb({success: true, supportedFeatures: values});},
        getInfo: cb => cb({success: false}),
        onNewEvents: register('chat'),
        onError: register('error'),
        onInfoUpdates2: register('info2'),
        onInfoUpdates: register('info')
      }
    }}
  });
  const flush = async () => {for (let i=0;i<8;i++) await new Promise(resolve=>setImmediate(resolve));};
  let count=0;
  vm.runInContext(fs.readFileSync(process.argv[2], 'utf8'), sandbox, {timeout: 1000});
  await flush();
  assert.deepEqual(features[0], ['chat']); count++;
  // Only fully formed chat events are transferred; everything is captured in memory.
  listeners.chat({events:[{name:'other',data:'TestUser: Bonjour'},{name:'chat',data:'invalide'},{name:'chat',data:'TestUser: Bonjour'}]});
  await flush();
  assert.equal(calls.filter(x=>x.player).length,1); count++;
  const inventory = {match_info:{inventory:{MiscItems:[{ItemType:'/Lotus/Fictif/A',ItemCount:3}],Recipes:[],RawUpgrades:[]}}};
  listeners.info2({info:inventory}); await flush();
  assert.equal(calls.filter(x=>x.stock).length,0); count++;
  // Explicit opt-in switches the subscription and only complete inventory structures pass.
  sharing=true;
  await vm.runInContext('tick()', sandbox); await flush();
  assert.deepEqual(features.at(-1),['chat','match_info']); count++;
  listeners.info2({info:{match_info:{inventory:{MiscItems:[]}}}}); await flush();
  assert.equal(calls.filter(x=>x.stock).length,0); count++;
  listeners.info2({info:inventory});await flush();
  const stocks=calls.filter(x=>x.stock);
  assert.equal(stocks.length,1);assert.deepEqual(stocks[0].stock,[['/Lotus/Fictif/A',3,'MiscItems']]); count++;
  // Duplicate snapshot is not immediately transmitted again.
  listeners.info2({info:inventory});await flush();
  assert.equal(calls.filter(x=>x.stock).length,1); count++;
  sharing=false;await vm.runInContext('tick()',sandbox);await flush();
  listeners.info2({info:inventory});await flush();
  assert.equal(calls.filter(x=>x.stock).length,1); count++;
  listeners.error();
  let delayed;
  sandbox.overwolf.games.events.setRequiredFeatures=(values,cb)=>{delayed=cb;};
  await vm.runInContext('tick()',sandbox);await flush();
  listeners.error(); delayed({success:true,supportedFeatures:['chat']});
  assert.equal(vm.runInContext('subscribed',sandbox),false);count++;
  sandbox.overwolf.games.events.setRequiredFeatures=(values,cb)=>cb({success:true});
  await vm.runInContext('tick()',sandbox);await flush();
  listeners.chat({events:[null,{name:'chat',data:'TestUser\uE000: Exemple'}]});await flush();
  assert.equal(calls.at(-1).body,'Exemple');count++;
  console.log('JS Bridge : '+count+' scénarios réussis, aucun réseau.');
}
main().catch(e=>{console.error(e);process.exitCode=1;});
