// Portable UI smoke test with a minimal document. Only the local viewer is evaluated.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(__dirname+'/index.html','utf8');
const code=html.split('<script>')[1].split('</script>')[0];
function element(){return {children:[],value:'',append(child){this.children.push(child)},replaceChildren(){this.children=[]}}}
const ids={};const document={createElement:element,getElementById(k){return ids[k]??=element()}};
for(const [k,v] of Object.entries({split:'test',year:'all',mask:'7',clean:'0',filter:'011'}))document.getElementById(k).value=v;
vm.runInNewContext(code,{document});
function change(k,v){ids[k].value=v;ids[k].oninput()}
function check(n,g,r){assert.deepEqual([ids.count.textContent,ids.gains.textContent,ids.fixed.textContent],[n,g,r])}
check(35266,1043,175);
assert.equal(ids.rate.textContent,'16.8%');assert.equal(ids.lines.children.length,12);
ids.next.onclick();assert.equal(ids.status.textContent,'13–24 of 175');ids.prev.onclick();
change('clean','1');check(30007,936,126);
change('query','css.properties.scroll-margin-inline');change('year','2021');
assert.ok(ids.lines.children.length>0);
change('mask','1');assert.equal(ids.fixed.textContent,0);
change('query','');change('mask','7');change('clean','0');check(5320,218,33);
change('year','all');change('split','dev');check(11700,329,55);
change('filter','101');assert.equal(ids.lines.children.length,0);
change('split','test');assert.equal(ids.lines.children.length,2);
console.log('PASS viewer counters, rows, pagination, search, sample, clean, outcome, mask and year');
