const vm=require('node:vm'),fs=require('node:fs'),assert=require('node:assert/strict');
const events={},on=k=>({addListener:f=>events[k]=f}),pending=[];
const env=vm.createContext({AbortController,setTimeout,clearTimeout,setInterval:()=>0,
fetch:(url,opt)=>{
assert.equal(url,'http://127.0.0.1:48954/');
const p=fetch(url,opt);pending.push(p);return p},
overwolf:{games:{getRunningGameInfo:f=>f({isRunning:true,classId:8954}),onGameInfoUpdated:on('game'),
events:{onError:on('error'),onNewEvents:on('chat'),onInfoUpdates2:on('info'),onInfoUpdates:on('old'),
setRequiredFeatures:(list,f)=>f({success:true,supportedFeatures:list}),getInfo:f=>f({success:false})}}}});
(async()=>{
vm.runInContext(fs.readFileSync(process.argv[2],'utf8'),env);
for(let i=0;i<100&&!vm.runInContext('subscribed',env);i++)await new Promise(r=>setTimeout(r,25));
assert(vm.runInContext('subscribed && stock',env));
await vm.runInContext('tick()',env);
events.chat({events:[{name:'chat',data:'TestUser\uE000: Exemple'},{name:'chat',data:'Inconnu: Exemple'}]});
events.info({info:{match_info:{inventory:JSON.stringify({MiscItems:[{ItemType:'/Lotus/Test/A',ItemCount:3}],Recipes:[],RawUpgrades:[]}),highlighted:{name:'/Lotus/Test/A'}}}});
const replies=await Promise.all(pending);assert.equal(replies.length,6);assert(replies.every(x=>x.status===200));
console.log('6 HTTP 200');
})().catch(()=>{process.exitCode=1});
