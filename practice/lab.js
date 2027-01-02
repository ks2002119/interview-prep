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
const reviews=()=>JSON.parse(practiceStorage.getItem('prep-reviews')||'{}')
function rate(id,passed){
  const data=reviews()
  const level=passed?Math.min(4,(data[id]?.level||0)+1):0
  const date=new Date()
  date.setDate(date.getDate()+[1,1,3,7,14][level])
  data[id]={level,due:date.getTime()}
  practiceStorage.setItem('prep-reviews',JSON.stringify(data))
}
window.addEventListener('graded',event=>rate(q.title,event.detail===8))
function dashboard() {
  const data = reviews()
  const tracked = Object.values(data)
  const due = tracked.filter(r => r.due <= Date.now()).length
  const mastered = tracked.filter(r => r.level === 4).length
  show(`<h2>Progress & revision</h2>
    <b>${tracked.length} tracked · ${due} due · ${mastered} mastered</b>
    <p>65 core problems and 4 warm-ups. Pass all eight tests to advance through reviews at 1, 3, 7 and 14 days. A missed problem returns tomorrow.</p>
    <input id="filter" type="search" placeholder="Search by number, title or topic" aria-label="Filter problems">
    <div id="queue"></div>`)
  const items = questions.map((item,index)=>({item,index,review:data[item.title]}))
  items.sort((a,b)=>(a.review?.due||Infinity)-(b.review?.due||Infinity))
  function render() {
    const query = $('filter').value.trim().toLowerCase()
    $('queue').replaceChildren()
    for (const {item,index,review} of items) {
      const title = (item.id ? item.id+' · ' : '')+item.title
      const topic = item.topic || 'Warm-up'
      if (!(title+' '+topic).toLowerCase().includes(query)) continue
      const row = document.createElement('div')
      row.className = 'review'
      const link = document.createElement('a')
      link.textContent = title
      link.href = '#'+(item.id || 'drill-'+index)
      link.onclick = event => {
        event.preventDefault()
        panel.close()
        $('question').selectedIndex = index
        load()
      }
      const label = document.createElement('small')
      label.textContent = topic
      if (review) {
        const date = review.due<=Date.now() ? 'Due now' : new Date(review.due).toLocaleDateString()
        label.textContent += ' · '+review.level+'/4 · '+date
      }
      row.append(link,label)
      $('queue').append(row)
    }
    if (!$('queue').childElementCount) $('queue').textContent='No matches'
  }
  $('filter').oninput = render
  render()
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
