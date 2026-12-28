const fs=require("fs"),vm=require("vm"),assert=require("assert")
const html=fs.readFileSync('SARMAL.html','utf8')
const script=html.split('<script>')[1].split('</script>')[0]
const ids={},document={getElementById(id){return ids[id]??={add(){}}}}
const scope={document,Option:function(n,i){this.name=n;this.id=i}}
vm.runInNewContext(script,scope)
let bad=0, count=0
for(let i=0;i<27;i++){
ids.case.value=i;ids.case.onchange()
if(ids.idx.disabled)bad++
for(let j=0;j<=ids.idx.max;j++){
ids.idx.value=j;ids.idx.oninput()
assert(ids.plot.innerHTML.includes('<ellipse'))
assert(!/NaN|undefined/.test(ids.plot.innerHTML+ids.read.innerHTML))
count++}}
assert.equal(bad,6);console.log('portal tests',count,'reachable incl 6 excluded starts')
