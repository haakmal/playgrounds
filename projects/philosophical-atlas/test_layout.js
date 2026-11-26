// Small, dependency-free checks for title case and bounded graph relaxation.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(__dirname+'/index.html','utf8');
const labelCode=html.match(/const label=s=>[^;]+;/)?.[0];
assert(labelCode,'missing title-case formatter');
const title=vm.runInNewContext(labelCode+' label');
assert.equal(title('feminist philosophy'),'Feminist Philosophy');
assert.equal(title('a. j. ayer'),'A. J. Ayer');
assert.equal(title('philosophy-of-mind'),'Philosophy-Of-Mind');
const snippet=html.split('let layoutFrame=0,layoutStep=0,layoutAnchor=null;')[1]?.split('function catalogTargets(')[0];
assert(snippet,'missing bounded layout');
const nodes=new Map([
 ['autonomy',{id:'autonomy',x:0,y:0,visible:true}],
 ['agency',{id:'agency',x:0,y:0,visible:true}],
 ['free will',{id:'free will',x:4,y:5,visible:true}]
]);
const edges=new Map([['a',{a:'autonomy',b:'agency'}]]);
const queue=[];let renderCount=0;
const c={nodes,edges,label:title,isShown:n=>!!n.visible,isEdgeShown:()=>true,requestAnimationFrame:f=>{queue.push(f);return queue.length},cancelAnimationFrame:()=>{},renderPositions:()=>renderCount++};
vm.createContext(c);
vm.runInContext('let layoutFrame=0,layoutStep=0,layoutAnchor=null;'+snippet,c);
vm.runInContext("reflow('autonomy',70)",c);
let steps=0;while(queue.length&&steps<100){queue.shift()();steps++}
assert(steps>0&&steps<=70);
assert.equal(nodes.get('autonomy').x,0);
assert.equal(nodes.get('autonomy').y,0);
const a=nodes.get('agency'),b=nodes.get('free will');
assert(Math.hypot(a.x,a.y)>30,'reflow must separate overlapping nodes');
assert(Math.hypot(b.x,b.y)>30,'reflow must separate second node');
assert(renderCount>0);
assert(html.includes("filter(n=>!n.visible&&n.hiddenByUser)"),'hidden list must contain manual hides only');
console.log('Title-case, stable anchor, collision reflow, and hidden-node tests passed');
