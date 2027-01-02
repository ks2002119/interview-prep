const panel = $('panel')
const content = $('content')
function show(html) {
  content.innerHTML = html
  if (!panel.open) panel.showModal()
  panel.scrollTop = 0
}
const lessons = [
  ['Sliding window','sliding-window','Keep the sum at most 5. Because all numbers are positive, removing the leftmost item always reduces the sum.',[1,2,1,5,2]],
  ['Prefix sum','prefix-sum','Add each value once. The difference between two running totals is the sum of the items between their boundaries.',[10,4,-8,7]],
  ['Frequency counting','hash-counting','Keep one count per distinct character. Repeated characters update the same entry.',Array.from('abacaba')],
  ['Binary search','binary-search-arrays','Find 11 in sorted data. Each comparison eliminates the midpoint and all candidates on one side.',[1,3,4,6,8,9,11,13]]
]
function trace(index) {
  const values=lessons[index][3]
  const frames=[]
  let left=0, sum=0
  const counts={}
  function record(right, current, message){
    frames.push({left,right,current,message})
  }
  if(index===3){
    let right=values.length-1
    while(left<=right){
      const mid=Math.floor((left+right)/2)
      const value=values[mid]
      record(right,mid,value===11?'Found 11 at index '+mid:value+' is '+(value<11?'too small. Keep the right side.':'too large. Keep the left side.'))
      if(value===11) break
      if(value<11) left=mid+1
      else right=mid-1
    }
  } else {
    values.forEach((value,right)=>{
      if(index===2){
        counts[value]=(counts[value]||0)+1
        record(right,right,JSON.stringify(counts))
        return
      }
      sum+=value
      record(right,right,'Add '+value+' → sum '+sum)
      while(index===0 && sum>5){
        const removed=values[left++]
        sum-=removed
        record(right,left-1,'Remove '+removed+' → sum '+sum)
      }
    })
  }
  return frames
}
$('learn').onclick=()=>{
  show('<h2>Algorithm walkthroughs</h2><select id="topic" aria-label="Topic"></select><p id="idea"></p><div class="cells" id="cells"></div><pre id="step"></pre><button id="prev">Previous</button><button id="next" class="primary">Next step</button><p><a id="guide">Read the full lesson</a> · <a href="../dsa/#complexity">Big-O and constraints</a></p><h3>Advanced structures</h3><div id="advanced"></div>')
  lessons.forEach(([name])=>$('topic').add(new Option(name)))
  let step=0
  function draw(){
    const i=$('topic').selectedIndex
    const [,slug,description,values]=lessons[i]
    const frames=trace(i)
    const frame=frames[step]
    $('idea').textContent=description
    $('guide').href='../dsa/#'+slug
    $('cells').replaceChildren(...values.map((v,j)=>{
      const cell=document.createElement('span')
      cell.textContent=v
      cell.className=j===frame.current?'current':j>=frame.left&&j<=frame.right?'active':''
      return cell
    }))
    $('step').textContent='Step '+(step+1)+' of '+frames.length+' · '+frame.message+'\nActive indices '+frame.left+' through '+frame.right
    $('prev').disabled=step===0
    $('next').disabled=step===frames.length-1
  }
  $('topic').onchange=()=>{step=0;draw()}
  $('prev').onclick=()=>{step--;draw()}
  $('next').onclick=()=>{step++;draw()}
  draw()
  for(const file of ['01-bloom-filter','02-count-min-sketch','03-sparse-storage']){
    const link=document.createElement('a')
    link.href='https://github.com/ks2002119/interview-prep/blob/main/source/daily/'+file+'.md'
    link.textContent=file.slice(3).replaceAll('-',' ')
    $('advanced').append(link,document.createElement('br'))
  }
}
const reviews=()=>JSON.parse(localStorage.getItem('prep-reviews')||'{}')
function rate(id,passed){
  const data=reviews()
  const level=passed?Math.min(4,(data[id]?.level||0)+1):0
  const date=new Date()
  date.setDate(date.getDate()+[1,1,3,7,14][level])
  data[id]={level,due:date.getTime()}
  localStorage.setItem('prep-reviews',JSON.stringify(data))
}
window.addEventListener('graded',event=>rate(q.title,event.detail===8))
async function dashboard(){
  show('<h2>Progress & revision</h2><p>Loading study plan…</p>')
  const data=reviews()
  const items=questions.map(item=>({name:item.title,topic:'Lab'}))
  try{
    const response=await fetch('../dsa/pages/study-plan.html')
    if(!response.ok) throw Error()
    const page=new DOMParser().parseFromString(await response.text(),'text/html')
    for(const row of page.querySelectorAll('tbody tr')){
      for(const link of row.querySelectorAll('a[href^="https://leetcode.com/problems/"]')){
        if(!items.some(item=>item.url===link.href)) items.push({name:link.textContent,url:link.href,topic:row.cells[0].textContent})
      }
    }
  } catch {items[0].topic='Lab · Core list unavailable'}
  if(!panel.open || !content.querySelector('p')?.textContent.includes('Loading study')) return
  const tracked=Object.values(data)
  show('<h2>Progress & revision</h2><b>'+tracked.length+' tracked · '+tracked.filter(r=>r.due<=Date.now()).length+' due · '+tracked.filter(r=>r.level===4).length+' mastered</b><p>Pass independently to review in 1, 3, 7 and 14 days. A retry returns tomorrow. Lab scores update automatically. Rate external exercises after solving them.</p><div id="queue"></div>')
  items.sort((a,b)=>(data[a.name]?.due||Infinity)-(data[b.name]?.due||Infinity))
  for(const item of items){
    const row=document.createElement('div')
    row.className='review'
    const link=document.createElement('a')
    link.textContent=item.name
    link.href=item.url||'#'
    if(item.url){link.target='_blank';link.rel='noopener'}
    else link.onclick=e=>{e.preventDefault();panel.close();$('question').selectedIndex=questions.findIndex(v=>v.title===item.name);load()}
    const label=document.createElement('small')
    const r=data[item.name]
    label.textContent=item.topic+(r?' · '+r.level+'/4 · '+(r.due<=Date.now()?'Due now':new Date(r.due).toLocaleDateString()):'')
    row.append(link,label)
    if(item.url) for(const action of ['Retry','Solved']){
      const button=document.createElement('button')
      button.textContent=action
      button.onclick=()=>{rate(item.name,action==='Solved');dashboard()}
      row.append(button)
    }
    $('queue').append(row)
  }
}
$('progress').onclick=dashboard
$('mock').onclick=()=>{
  show('<h2>Timed mock interview</h2><p>Choose a practice focus. These are custom drills. Each opens a fresh timed problem with your practice draft saved separately.</p>')
  for(const [name,index,focus] of [
    ['Google',1,'Explain your invariant and prove the runtime.'],
    ['Meta',2,'Clarify edge cases, then implement and test aloud.'],
    ['OpenAI',0,'Follow up with an online version for a continuous stream.']
  ]){
    const button=document.createElement('button')
    button.textContent=name+' · '+questions[index].minutes+' min'
    const note=document.createElement('p')
    note.textContent=focus
    button.onclick=()=>{
      panel.close()
      $('question').selectedIndex=index
      load()
      key='stride-mock-'+index
      state={mode:name+' mock · '+focus,remaining:q.minutes*60,source:starter,end:Date.now()+q.minutes*60000}
      write(starter)
      save()
      $('level').textContent=state.mode
      $('solution').replaceChildren()
      $('out').textContent='Run examples when ready.'
      controls()
    }
    content.append(button,note)
  }
}
