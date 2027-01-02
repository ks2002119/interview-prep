const $=id=>document.getElementById(id)
const questions=[
  {title:'First non-repeating character',method:'firstUniqChar',minutes:15,
   prompt:'Given a string s, return the zero-based index of the first character that occurs exactly once in the entire string. Return -1 if no such character exists.',
   cases:[['leetcode',0],['loveleetcode',2],['aabb',-1],['',-1],['z',0],['abacb',3],['a'.repeat(99999)+'z',99999],['abcabc',-1]],
   answer:'        from collections import Counter\n        counts = Counter(s)\n        for i, char in enumerate(s):\n            if counts[char] == 1:\n                return i\n        return -1'},
  {title:'Longest distinct substring',method:'lengthOfLongestSubstring',minutes:20,
   prompt:'Return the length of the longest contiguous substring of s in which every character is distinct.',
   cases:[['abcabcbb',3],['bbbbb',1],['pwwkew',3],['',0],['a',1],['abba',2],['dvdf',3],['ab'.repeat(50000),2]],
   answer:'        left = best = 0\n        last = {}\n        for i, char in enumerate(s):\n            left = max(left, last.get(char, -1) + 1)\n            last[char] = i\n            best = max(best, i - left + 1)\n        return best'}
]
questions.push(
  {title:'Balanced brackets',method:'balanced',minutes:15,
   prompt:'Return 1 if all brackets are correctly matched and nested, otherwise 0. The empty string is balanced.',
   limits:'Up to 100,000 characters drawn from ()[]{}.',
   cases:[['([])',1],['([)]',0],[')',0],['',1],['[{',0],['{}[]',1],['(]',0],['('.repeat(50000)+')'.repeat(50000),1]],
   answer:'        stack = []\n        pairs = {")":"(", "]":"[", "}":"{"}\n        for c in s:\n            if c in pairs:\n                if not stack or stack.pop() != pairs[c]:\n                    return 0\n            else:\n                stack.append(c)\n        return int(not stack)'},
  {title:'Maximum running balance',method:'peak',minutes:15,
   prompt:'Starting at zero, add 1 for each + and subtract 1 for each -. Return the highest balance reached, including the starting balance.',
   limits:'Up to 100,000 characters drawn from + and -.',
   cases:[['++-+',2],['---',0],['-++',1],['',0],['+',1],['+-+',1],['---+++++',2],['+'.repeat(100000),100000]],
   answer:'        total = best = 0\n        for c in s:\n            total += 1 if c == "+" else -1\n            best = max(best, total)\n        return best'}
)
for(const question of questions.slice(2)) $('question').add(new Option(question.title))
const editor=window.CodeMirror ? CodeMirror.fromTextArea($('code'),{mode:'python',theme:'material-palenight',lineNumbers:true,indentUnit:4,extraKeys:{Tab:cm=>cm.replaceSelection('    ')}}):null
const read=()=>editor?editor.getValue():$('code').value
const write=s=>editor?editor.setValue(s):$('code').value=s
let q,key,state,starter,worker,limit,busy=false,ready=false,startedAt
const attempts=()=>JSON.parse(localStorage.getItem('stride-log')||'[]')
function save(){state.source=read();localStorage.setItem(key,JSON.stringify(state))}
function tick(){
  const remaining=state.end?Math.max(0,Math.ceil((state.end-Date.now())/1000)):state.remaining
  document.querySelector('time').textContent=[Math.floor(remaining/60),remaining%60].map(v=>String(v).padStart(2,'0')).join(':')
  $('start').textContent=state.done?'New attempt':state.end?(remaining?'Pause':'Time up'):remaining===q.minutes*60?'Start timer':'Resume'
  $('start').disabled=busy||(!remaining&&!state.done)
}
function load(mock=false){
  const i=$('question').selectedIndex
  q=questions[i];key=(mock===true?'stride-mock-':'stride-')+i
  starter='class Solution:\n    def '+q.method+'(self, s: str) -> int:\n        pass'
  state=JSON.parse(localStorage.getItem(key))||{source:starter,remaining:q.minutes*60}
  write(state.source)
  $('level').textContent=state.mode || 'Assessment 1   /   '+(i===1?'Medium':'Easy')+'   ·   '+q.minutes+' min'
  for(const id of ['title','prompt']) $(id).textContent=q[id]
  $('examples').replaceChildren(...q.cases.slice(0,3).map(([s,v])=>{
    const row=document.createElement('pre');row.textContent='Input    s = '+JSON.stringify(s)+'\nOutput   '+v;return row
  }))
  $('limits').textContent=q.limits || '0 ≤ len(s) ≤ 100,000 · Lowercase English letters only.'
  $('extra').textContent='Submit to check 5 hidden cases and finish your attempt. Progress stays in this browser.'
  $('out').textContent=state.report||'Run the examples to see your results and print output.'
  $('solution').innerHTML=state.done?'<details><summary>Show reference solution</summary><pre></pre></details>':''
  if(state.done) $('solution').querySelector('pre').textContent=starter.slice(0,-12)+q.answer
  controls()
}
function controls(){
  for(const id of ['run','submit']) $(id).disabled=busy||!ready||(id==='submit'&&state.done)
  $('question').disabled=$('reset').disabled=busy
  if(editor)editor.setOption('readOnly',busy)
  $('code').disabled=busy;tick()
}
function launch(){
  ready=false;controls()
  worker=new Worker('worker.js')
  worker.onerror=()=>failure('Python failed to load.')
  worker.onmessage=({data})=>{
    if(data.error)return failure(data.error)
    if(data.ready){ready=true;$('status').textContent='Python ready';controls();return}
    clearTimeout(limit);busy=false
    const passed=data.results.filter(([ok])=>ok).length
    const report=passed+'/'+data.results.length+' passed\n'+data.results.slice(0,3).map(([ok,detail],i)=>
      (ok?'✓':'×')+' Example '+(i+1)+' · Expected '+q.cases[i][1]+'\n'+detail).join('\n')
    $('out').textContent=report
    if(data.results.length>3){
      state.remaining=state.end?Math.max(0,Math.ceil((state.end-startedAt)/1000)):state.remaining
      state.end=null;state.done=true;state.report=report
      const log=attempts()
      log.unshift({mode:state.mode,title:q.title,date:new Date().toLocaleString(),passed,seconds:q.minutes*60-state.remaining,code:read()})
      localStorage.setItem('stride-log',JSON.stringify(log.slice(0,50)));save();load(Boolean(state.mode));window.dispatchEvent(new CustomEvent('graded',{detail:passed}))
    }
    controls()
  }
}
function failure(message){
  clearTimeout(limit);worker.terminate();busy=ready=false
  $('status').textContent='Offline';$('out').textContent=message+' Reload to retry. Your draft is saved.';controls()
}
function run(all){
  startedAt=Date.now();busy=true;controls();$('out').textContent='Running…'
  limit=setTimeout(()=>{worker.terminate();busy=false;$('out').textContent='Stopped after 10 seconds. Check for an infinite loop.';$('status').textContent='Restarting…';launch()},10000)
  worker.postMessage({source:read(),method:q.method,cases:all?q.cases:q.cases.slice(0,3)})
}
$('start').onclick=()=>{
  if(state.done){localStorage.removeItem(key);load();return}
  if(state.end){state.remaining=Math.max(0,Math.ceil((state.end-Date.now())/1000));state.end=null}
  else state.end=Date.now()+state.remaining*1000
  save();tick()
}
$('run').onclick=()=>run(false)
$('submit').onclick=()=>run(true)
$('question').onchange=load
$('reset').onclick=()=>{if(confirm('Replace your draft with the starter code?')){write(starter);save()}}
$('history').onclick=()=>{
  const log=attempts();$('records').textContent=log.length?'':'No submissions yet.'
  for(const entry of log){
    const row=document.createElement('pre')
    row.textContent=(entry.mode || 'Practice')+' · '+entry.title+' · '+entry.date+'\n'+entry.passed+'/8 passed · '+entry.seconds+'s on timer\n'+entry.code
    $('records').append(row)
  }
  $('log').showModal()
}
load()
if(editor)editor.on('change',save);else $('code').oninput=save
setInterval(tick,500);launch()
