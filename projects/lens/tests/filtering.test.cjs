'use strict';
// Run with Node.js 18+ using node --test tests/filtering.test.cjs.
const {readFileSync}=require('node:fs');
const {join}=require('node:path');
const {test}=require('node:test');
const assert=require('node:assert/strict');
const vm=require('node:vm');
const html=readFileSync(join(__dirname,'..','index.html'),'utf8');
const script=html.split('<script>')[1].split('</script>')[0];
new vm.Script(script); // syntax check for the complete application
const pure=script.slice(0,script.indexOf('// Minimal offline OOXML reader.'));
const api=vm.runInNewContext(pure+'\n({parseDelimited,detectDelimiter,inferType,makeDataset,groupsFor,filterRows,facetCounts,validRule,ruleOperators,typedValue})');
const data=api.makeDataset('fixture.csv',[
 ['ID','Name','Course','Year','Grade','Date','Note'],
 ['0001','Alex','A','2024','78','2024-01-01','First, record'],
 ['0001','Alex','B','2025','85','2025-03-02','More'],
 ['0002','Sam','A','2025','0','2025-03-02T18:00:00Z',''],
 ['0003','alex','C','2026','','2026-01-02','  '],
 ['0004','Taylor','B','2026','91','2026-06-30','Something'],
 ['0005','Casey','','2024','70','','End'],
]);
const noFilters=new Map();
const f=(pairs)=>new Map(pairs);
const value=(values,mode='include')=>({values:new Set(values),mode});
const rule=(field,op,value='',to='')=>({field,op,value,to});
const result=(filters=noFilters,rules=[],logic='all',query='',skip=-1)=>Array.from(api.filterRows(data,query,filters,skip,{rules,logic}),r=>r.sourceRow);
const counts=(id,filters=noFilters,rules=[],logic='all',query='')=>Object.fromEntries(Array.from(api.facetCounts(data,query,filters,id,{rules,logic}),x=>[x.value,x.count]));
const cases=[
 ['no filtering preserves source order',()=>assert.deepEqual(result(),[2,3,4,5,6,7])],
 ['include multiple values uses OR',()=>assert.deepEqual(result(f([[2,value(['A','B'])]])),[2,3,4,6])],
 ['exclude selected values',()=>assert.deepEqual(result(f([[2,value(['A','B'],'exclude')]])),[5,7])],
 ['different facets use AND',()=>assert.deepEqual(result(f([[2,value(['A','B'])],[3,value(['2025'])]])),[3,4])],
 ['exclude blank category',()=>assert.deepEqual(result(f([[2,value([''],'exclude')]])),[2,3,4,5,6])],
 ['include blank category',()=>assert.deepEqual(result(f([[2,value([''])]])),[7])],
 ['range is inclusive; zero retained',()=>assert.deepEqual(result(f([[4,{min:'0',max:'78'}]])),[2,4,7])],
 ['range excludes missing grades',()=>assert.deepEqual(result(f([[4,{min:'0'}]])),[2,3,4,6,7])],
 ['value and range intersect within field',()=>assert.deepEqual(result(f([[4,{...value(['78','85']),min:'80'}]])),[3])],
 ['date ranges include entire calendar day',()=>assert.deepEqual(result(f([[5,{min:'2025-03-02',max:'2025-03-02'}]])),[3,4])],
 ['search combines with facets',()=>assert.deepEqual(result(f([[2,value(['B'])]]),[],'all','alex'),[3])],
 ['facet counts omit own field filter',()=>assert.deepEqual(counts(2,f([[2,value(['A'])]])),{A:2,B:2,C:1,'':1})],
 ['facet counts react to another field',()=>assert.deepEqual(counts(2,f([[3,value(['2025'])]])),{A:1,B:1,C:0,'':0})],
 ['facet counts react to exclusions',()=>assert.deepEqual(counts(2,f([[3,value(['2025'],'exclude')]])),{A:1,B:1,C:1,'':1})],
 ['facet counts react to conditions and search',()=>assert.deepEqual(counts(2,noFilters,[rule(3,'gte','2025')],'all','alex'),{A:0,B:1,C:1,'':0})],
 ['facet counts omit own range but retain conditions',()=>assert.deepEqual(counts(3,f([[3,{min:'2026'}]]),[rule(3,'is','2025')]),{'2024':0,'2025':2,'2026':0})],
 ['condition all uses AND',()=>assert.deepEqual(result(noFilters,[rule(3,'gte','2025'),rule(2,'is','B')]),[3,6])],
 ['condition any uses OR',()=>assert.deepEqual(result(noFilters,[rule(2,'is','A'),rule(2,'is','C')],'any'),[2,4,5])],
 ['OR conditions remain constrained by facets and search',()=>assert.deepEqual(result(f([[3,value(['2025'])]]),[rule(2,'is','A'),rule(2,'is','B')],'any','alex'),[3])],
 ['no rules in any mode matches all',()=>assert.deepEqual(result(noFilters,[],'any'),[2,3,4,5,6,7])],
 ['text exact match case sensitive',()=>assert.deepEqual(result(noFilters,[rule(1,'is','Alex')]),[2,3])],
 ['contains case insensitive',()=>assert.deepEqual(result(noFilters,[rule(1,'contains','ALEX')]),[2,3,5])],
 ['negative text comparisons exclude blank cells',()=>assert.deepEqual(result(noFilters,[rule(2,'isnot','A')]),[3,5,6])],
 ['empty means exact empty, not whitespace',()=>assert.deepEqual(result(noFilters,[rule(6,'empty')]),[4])],
 ['not empty includes whitespace',()=>assert.deepEqual(result(noFilters,[rule(6,'notempty')]),[2,3,5,6,7])],
 ['leading-zero IDs match exactly',()=>assert.deepEqual(result(noFilters,[rule(0,'is','0001')]),[2,3])],
 ['leading-zero IDs do not equal numeric shorthand',()=>assert.deepEqual(result(noFilters,[rule(0,'is','1')]),[])],
 ['numeric not equals excludes blanks',()=>assert.deepEqual(result(noFilters,[rule(4,'isnot','78')]),[3,4,6,7])],
 ['numeric between inclusive',()=>assert.deepEqual(result(noFilters,[rule(4,'between','78','85')]),[2,3])],
 ['date equality matches calendar day',()=>assert.deepEqual(result(noFilters,[rule(5,'is','2025-03-02')]),[3,4])],
 ['strict date after excludes same day',()=>assert.deepEqual(result(noFilters,[rule(5,'greater','2025-03-02')]),[5,6])],
 ['date between inclusive',()=>assert.deepEqual(result(noFilters,[rule(5,'between','2024-01-01','2025-03-02')]),[2,3,4])],
 ['reject inverted numeric bounds',()=>assert.equal(api.validRule(data,rule(4,'between','90','1')),false)],
 ['reject missing upper bound',()=>assert.equal(api.validRule(data,rule(4,'between','78','')),false)],
 ['reject invalid calendar dates',()=>assert.equal(api.validRule(data,rule(5,'is','2025-02-30')),false)],
 ['reject missing numeric input, accept zero',()=>{assert.equal(api.validRule(data,rule(4,'is','')),false);assert.equal(api.validRule(data,rule(4,'is','0')),true)}],
 ['reject incompatible operators',()=>assert.equal(api.validRule(data,rule(0,'greater','1')),false)],
 ['empty condition requires no input',()=>assert.equal(api.validRule(data,rule(4,'empty')),true)],
 ['CSV quoting, multiline and leading zeros preserved',()=>assert.equal(JSON.stringify(api.parseDelimited('ID,Note\n0001,"one, two\nthree"',',')),JSON.stringify([['ID','Note'],['0001','one, two\nthree']]))],
 ['all source rows, values and array are frozen',()=>{assert.ok(Object.isFrozen(data.rows));for(const r of data.rows){assert.ok(Object.isFrozen(r));assert.ok(Object.isFrozen(r.values))}}],
 ['filter and group operations do not change source data',()=>{const before=JSON.stringify(data.rows);api.groupsFor(api.filterRows(data,'',f([[3,value(['2025'])]])),2);assert.equal(JSON.stringify(data.rows),before)}],
 ['unparseable numeric and date values are excluded',()=>{assert.ok(Number.isNaN(api.typedValue('  ','number')));assert.ok(Number.isNaN(api.typedValue('0x10','number')));assert.ok(Number.isNaN(api.typedValue('2025-02-30','date')))}],
];
for(const [name,fn] of cases)test(name,fn);
