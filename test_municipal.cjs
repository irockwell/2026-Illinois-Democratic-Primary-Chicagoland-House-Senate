const fs=require('fs'), assert=require('assert'),vm=require('vm');
const s=fs.readFileSync('index.html','utf8');
let ctx={};vm.createContext(ctx);
function chunk(a,b){return s.slice(s.indexOf(a),s.indexOf(b,s.indexOf(a)))}
vm.runInContext(chunk("const RACE_CONFIG", "map = L.map(")+chunk("var munisPerRace =", "function showMuniPanel("),ctx);
ctx.municipalWeights=JSON.parse(fs.readFileSync('municipal_weights.json'));
ctx.electionData={features:[...ctx.activeCounties].flatMap(c=>JSON.parse(fs.readFileSync((c==='cook'?'':c+'_')+'election_data.json')).features)};
ctx.buildMuniList();
for(let race of ctx.allRaces){
 let n=0;for(let m of ctx.munisPerRace[race]){
 let d=ctx.getMuniTotals(m,race);assert(Number.isInteger(d.total)&&d.total>=0);n+=d.partial;
 }
 console.log(race,ctx.munisPerRace[race].size,n);
}
for(let m of ['Oak Park','Chicago','Naperville','Barrington','Aurora']){
 let d=ctx.getMuniTotals(m,'race6');console.log(m,d.precinctCount,d.partial,d.total);
}
assert.equal(ctx.getMuniTotals('Oak Park','race6').precinctCount,32);
assert(ctx.getMuniTotals('Naperville','race6').partial>0);
let full=ctx.getMuniTotals('Naperville','race6').total;ctx.activeCounties.delete('will');ctx.buildMuniList();assert(ctx.getMuniTotals('Naperville','race6').total<full);
