// Offline CLI adapter. Reuse the same geometry for the browser, SVG and draw.io.
import { readFileSync } from 'node:fs'
const {model, icons: awsIcons} = JSON.parse(readFileSync(0, 'utf8'))
const check = (ok, msg) => { if (!ok) throw Error(msg) }
function clean(value, field, limit) {
  check(typeof value === 'string' && value.trim() && value.length <= limit &&
        !/[\u0000-\u001f\u007f\ud800-\udfff\ufffe\uffff]/u.test(value), 'Check ' + field + ' (1-' + limit + ' characters).')
  return value.trim()
}
const frameStyles={
 cloud:['#232f3e','#ffffff'],account:['#bf3d80','#ffffff'],region:['#147a9a','#fbfdff'],vpc:['#6978c2','#fbfbff'],
 private:['#1678ac','#edf7ff'],public:['#3b8a52','#f1fcf4'],zone:['#208aad','#ffffff'],tier:['#71829d','#f5f8fb']
}
const nodeTypes=Object.keys(awsIcons)
const flowStyles={request:['#344d69','Request'],trust:['#8d45a4','Identity & access'],logs:['#008378','Telemetry'],event:['#c85d18','Events']}
function topology(d,refs){
 if(d==null)return null
 const {nodes,groups=[],links=[]}=d
 check(Array.isArray(nodes)&&nodes.length>=1&&nodes.length<=48,'Use 1–48 architecture components.')
 check(Array.isArray(groups)&&groups.length<=24&&Array.isArray(links)&&links.length<=96,'Use up to 24 groups and 96 connections.')
 const cells=new Set(),keys=new Set(),point=n=>Number.isInteger(n)&&n>0&&n<=12
 const line=(s,k,n)=>clean(s,k,n,true).replace(/\s+/g,' ')
 const boxes=nodes.map(n=>{
  check(n&&typeof n.id==='string'&&/^[a-zA-Z][a-zA-Z0-9_-]{0,30}$/.test(n.id)&&!keys.has(n.id),'Use a unique short component ID starting with a letter.')
  check(nodeTypes.includes(n.icon),'Choose a supported official AWS icon for '+n.id+'.')
  const pos=n.col+','+n.row
  check(point(n.col)&&point(n.row)&&!cells.has(pos),'Each service needs its own grid position from 1 to 12.')
  keys.add(n.id);cells.add(pos)
  return {id:n.id,icon:n.icon,col:n.col,row:n.row,role:line(n.role,'Component role',32),taskIds:refs(n.taskIds)}
 })
 const boundaries=groups.map(g=>{
  check(g&&typeof g.kind==='string'&&Object.hasOwn(frameStyles,g.kind)&&[g.left,g.right,g.top,g.bottom].every(point)&&g.left<=g.right&&g.top<=g.bottom,'Use a valid group and grid bounds.')
  check(boxes.some(n=>n.col>=g.left&&n.col<=g.right&&n.row>=g.top&&n.row<=g.bottom),'Each boundary must contain a component.')
  return {kind:g.kind,label:line(g.label,'Group label',26),left:g.left,right:g.right,top:g.top,bottom:g.bottom}
 })
 const paths=links.map(e=>{
  check(e&&keys.has(e.from)&&keys.has(e.to)&&e.from!==e.to,'Connect two different components in the diagram.')
  const kind=e.kind??'request'
  check(typeof kind==='string'&&Object.hasOwn(flowStyles,kind),'Choose a connection type.')
  return {from:e.from,to:e.to,label:line(e.label,'Connection label',24),kind}
 })
 return {nodes:boxes,groups:boundaries,links:paths}
}
function iconKey(k){
 return ['Service','Category'].includes(awsIcons[k]?.group)?k+'~48':k
}
const iconCache = Object.fromEntries(nodeTypes.map(k => [iconKey(k), awsIcons[k].image]))
// Shared rendering code starts here.
// One layout is authoritative for the web view, SVG, PNG and editable mxGraph.
function drawLayout(plan){
 const d=plan.diagram
 const cols=Math.max(3,...d.nodes.map(n=>n.col),...d.groups.map(g=>g.right)),rows=Math.max(...d.nodes.map(n=>n.row),...d.groups.map(g=>g.bottom))
 const inside=(g,h)=>g.left>=h.left&&g.right<=h.right&&g.top>=h.top&&g.bottom<=h.bottom
 const groups=d.groups.slice().sort((a,b)=>(b.right-b.left+b.bottom-b.top)-(a.right-a.left+a.bottom-a.top))
 const depth=groups.map((g,i)=>groups.slice(0,i).filter(h=>inside(g,h)).length)
 const max=Math.max(0,...depth)
 // Leave room for the component when several boundaries share a column.
 const extra=Math.max(0,max-1)*10
 const cell=Math.max(d.nodes.length>12?300:260,260+2*extra)
 const step=180+Math.max(0,max-1)*40+(cell-260)
 const x=col=>cell*(col-.5),y=row=>170+max*40+step*(row-1)
 const width=cols*cell,height=y(rows)+170+extra
 const frames=groups.map((g,i)=>{
  const space=12+depth[i]*10,top=y(g.top)-90-40*(max-depth[i])
  return {...g,x:x(g.left)-cell/2+space,y:top,w:(g.right-g.left+1)*cell-space*2,h:y(g.bottom)+110+extra-space-top}
 })
 const diagramNodes=d.nodes.map(n=>{
  const name=awsIcons[n.icon].name
  const size=awsIcons[n.icon].group==='Group'?32:48
  return {...n,name,x:x(n.col),y:y(n.row),size}
 })
 const nodesByID=new Map(diagramNodes.map(n=>[n.id,n]))
 const segments=[],warnings=[],labels=[]
 const corners=frames.map(f=>({x:f.x,y:f.y,w:Math.min(f.w,48+f.label.length*8),h:33}))
 const avoid=diagramNodes.map(n=>({x:n.x-110,y:n.y-33,w:220,h:120})).concat(corners)
 const hits=(a,b,r)=>Math.min(a[0],b[0])<r.x+r.w&&Math.max(a[0],b[0])>r.x&&Math.min(a[1],b[1])<r.y+r.h&&Math.max(a[1],b[1])>r.y
 const textObstacles=diagramNodes.flatMap(n=>[{x:n.x-32,y:n.y-32,w:64,h:64},{x:n.x-106,y:n.y+29,w:212,h:58}]).concat(corners,frames.flatMap(f=>[{x:f.x-4,y:f.y,w:8,h:f.h},{x:f.x+f.w-4,y:f.y,w:8,h:f.h},{x:f.x,y:f.y-4,w:f.w,h:8},{x:f.x,y:f.y+f.h-4,w:f.w,h:8}]))
 const taken=new Map()
 function pin(n,side){
  const k=n.id+side,idx=taken.get(k)||0
  const off=[0,-13,13,-19,19][idx%5]
  return side==='R'?[n.x+30,n.y+off]:side==='L'?[n.x-30,n.y+off]:side==='B'?[n.x+off,n.y+88]:[n.x+off,n.y-30]
 }
 const use=(n,side)=>taken.set(n.id+side,(taken.get(n.id+side)||0)+1)
 const ordered=d.links.map((e,i)=>({...e,i})).sort((a,b)=>{
  const span=e=>Math.abs(nodesByID.get(e.from).col-nodesByID.get(e.to).col)+Math.abs(nodesByID.get(e.from).row-nodesByID.get(e.to).row)
  const diagonal=e=>Number(nodesByID.get(e.from).col!==nodesByID.get(e.to).col&&nodesByID.get(e.from).row!==nodesByID.get(e.to).row)
  return diagonal(a)-diagonal(b)||span(a)-span(b)
 })
 const edges=ordered.map(e=>{
  const a=nodesByID.get(e.from),b=nodesByID.get(e.to),dx=b.x-a.x,dy=b.y-a.y
  const exit=dx>0?'R':'L',entry=dx>0?'L':'R',down=dy>0?'B':'T',up=dy>0?'T':'B'
  const choices=[]
  function option(u,v,mid){
   const start=pin(a,u),end=pin(b,v)
   const pts=[start,...mid(start,end),end].filter((q,i,ar)=>!i||ar[i-1][0]!==q[0]||ar[i-1][1]!==q[1])
   let score=pts.length*80,collisions=0,crossings=0
   for(let i=1;i<pts.length;i++){
    const s=pts[i-1],t=pts[i]
    if(s[0]!==t[0]&&s[1]!==t[1])return
    score+=Math.abs(t[0]-s[0])+Math.abs(t[1]-s[1])
    for(const r of avoid)if(r!==avoid[diagramNodes.indexOf(a)]&&r!==avoid[diagramNodes.indexOf(b)]&&hits(s,t,r))collisions++
    for(const [m,n] of segments){
     if(hits(s,t,{x:Math.min(m[0],n[0])-3,y:Math.min(m[1],n[1])-3,w:Math.abs(m[0]-n[0])+6,h:Math.abs(m[1]-n[1])+6})){
      if((m[1]===n[1])===(s[1]===t[1]))score+=4000
      crossings++
     }
    }
    for(const r of labels)if(hits(s,t,r))score+=500
   }
   choices.push({pts,u,v,score:score+collisions*50000+crossings*220,collisions})
  }
  const alongX=x=>(s,t)=>[[x,s[1]],[x,t[1]]]
  const alongY=y=>(s,t)=>[[s[0],y],[t[0],y]]
  if(dx&&dy===0)option(exit,entry,()=>[])
  if(dy&&dx===0)option(down,up,()=>[])
  if(dx&&dy){
   option(down,entry,(s,t)=>[[s[0],t[1]]])
   option(exit,up,(s,t)=>[[t[0],s[1]]])
  }
  if(dx){
   for(const k of [a.x+Math.sign(dx)*(cell/2-10),b.x-Math.sign(dx)*(cell/2-10),(a.x+b.x)/2])option(exit,entry,alongX(k))
   for(const side of ['T','B'])option(side,side,alongY(side==='T'?Math.min(a.y,b.y)-68:Math.max(a.y,b.y)+112))
  }
  if(dy){
   for(const k of [a.y+(dy>0?112:-68),b.y+(dy>0?-68:112)])option(down,up,alongY(k))
   for(const side of ['L','R'])option(side,side,alongX(side==='L'?Math.min(a.x,b.x)-120:Math.max(a.x,b.x)+120))
  }
  const choice=choices.sort((p,q)=>p.score-q.score)[0]
  const {pts,u,v}=choice
  if(choice.collisions)warnings.push(e.from+' → '+e.to+' crosses another component')
  use(a,u);use(b,v)
  const w=Math.ceil(e.label.length*7.25)+14
  const options=[]
  for(let i=1;i<pts.length;i++){
   const s=pts[i-1],t=pts[i],cx=(s[0]+t[0])/2,cy=(s[1]+t[1])/2
   segments.push([s,t])
   if(s[1]===t[1]&&Math.abs(t[0]-s[0])>w+8){
    for(const shift of [0,-36,36,-60,60,-82,82])if(Math.abs(shift)+w/2+3<=Math.abs(t[0]-s[0])/2)options.push([cx+shift,cy-15],[cx+shift,cy+16])
   }else if(s[0]===t[0]&&Math.abs(t[1]-s[1])>=36){
    options.push([cx+w/2+5,cy,'vertical'],[cx-w/2-5,cy,'vertical'])
   }
  }
  let label
  for(const [cx,cy] of options.sort((a,b)=>a.length-b.length)){
   const r={x:cx-w/2,y:cy-10,w,h:20}
   if(r.x>=0&&r.x+w<=width&&![...textObstacles,...labels].some(f=>f.x<r.x+w&&f.x+f.w>r.x&&f.y<r.y+20&&f.y+f.h>r.y)&&!segments.some(([s,t])=>hits(s,t,r))){
    label=r;labels.push(r);break
   }
  }
  if(!label)warnings.push('Make room for “'+e.label+'”')
  return {...e,pts,labelBox:label}
 }).sort((a,b)=>a.i-b.i)
 return {width,height,frames,nodes:diagramNodes,edges,warnings}
}
function xml(s){
 return String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&apos;'}[c]))
}
function architectureDrawing(plan){
 const layout=drawLayout(plan),{width:W,height:H,frames,nodes,edges,warnings}=layout
 const svg=[],mx=[],ink='#232f3e',muted='#4b6078'
 let id=0
 const next=()=>'v'+(++id)
 function vertex(key,parent,value,style,x,y,w,h){
  mx.push(`<mxCell id="${key}" value="${xml(value)}" style="${xml(style)}" vertex="1" parent="${parent}"><mxGeometry x="${x}" y="${y}" width="${w}" height="${h}" as="geometry"/></mxCell>`)
 }
 function textAt(s,x,y,w,size=16,color=ink,align='center',bold=false,p=null){
  const pos=align==='left'?x:align==='right'?x+w:x
  const anchor=align==='left'?'start':align==='right'?'end':'middle'
  svg.push(`<text x="${pos}" y="${y+size*.34}" text-anchor="${anchor}" fill="${color}" font-size="${size}" font-weight="${bold?700:400}">${xml(s)}</text>`)
  const left=align==='center'?x-w/2:x
  vertex(next(),p?.key||'1',s,`text;html=0;align=${align};verticalAlign=middle;spacing=0;fontFamily=Arial;fontSize=${size};fontColor=${color};fontStyle=${bold?1:0};strokeColor=none;fillColor=none;resizable=1;`,left-(p?.left||0),y-size/2-3-(p?.top||0),w,size+6)
 }
 function putIcon(key,x,y,size,p=null){
  const b=iconCache[iconKey(key)]
  check(!!b,'Waiting for '+awsIcons[key].name+' artwork. Reopen Architecture to retry.')
  svg.push(`<image x="${x}" y="${y}" width="${size}" height="${size}" xlink:href="data:image/svg+xml;base64,${b}"/>`)
  vertex(next(),p?.key||'1','',`shape=image;imageAspect=1;aspect=fixed;html=0;image=data:image/svg+xml,${b};`,x-(p?.left||0),y-(p?.top||0),size,size)
 }
 function line(points,color,dash='',arrow=false){
  const path=points.map(a=>a.join(',')).join(' ')
  svg.push(`<polyline points="${path}" fill="none" stroke="${color}" stroke-width="1.9" stroke-linejoin="round" stroke-linecap="round" ${dash?'stroke-dasharray="'+dash+'"':''}/>`)
  if(arrow){
   const [x,y]=points.at(-1),[a,b]=points.at(-2),dx=Math.sign(x-a),dy=Math.sign(y-b)
   line([[x-9*dx+5*dy,y-9*dy+5*dx],[x,y],[x-9*dx-5*dy,y-9*dy-5*dx]],color)
  }
 }
 function lines(s,limit){
  if(s.length<=limit)return [s]
  const words=s.split(' '),options=[]
  for(let i=1;i<words.length;i++)if(i!==1||!['Amazon','AWS'].includes(words[0]))options.push([words.slice(0,i).join(' '),words.slice(i).join(' ')])
  const pair=options.sort((a,b)=>Math.abs(a[0].length-a[1].length)-Math.abs(b[0].length-b[1].length))[0]
  if(pair&&pair.every(l=>l.length<=limit))return pair
  return [Array.from(s).slice(0,limit-1).join('').replace(/\s+\S*$/,'')+'…']
 }
 const heading=lines(plan.name,Math.max(30,Math.floor((W-265)/16)))
 heading.forEach((s,i)=>textAt(s,20,heading.length===1?38:22+i*28,W-250,25,ink,'left',true))
 textAt('Proposed architecture',W-240,38,220,16,muted,'right')
 for(const g of frames){
  const [color,bg]=frameStyles[g.kind],dashed=['region','zone','tier'].includes(g.kind)
  svg.push(`<rect x="${g.x}" y="${g.y}" width="${g.w}" height="${g.h}" fill="${bg}" stroke="${color}" stroke-width="1.6" ${dashed?'stroke-dasharray="7 4"':''}/>`)
  vertex(next(),'1','',`rounded=0;fillColor=${bg};strokeColor=${color};strokeWidth=1.6;dashed=${dashed?1:0};`,g.x,g.y,g.w,g.h)
  const has=Object.hasOwn(awsIcons,g.kind)
  if(has)putIcon(g.kind,g.x,g.y,32)
  textAt(g.label,g.x+(has?41:10),g.y+16,g.w-46,16,color,'left',true)
 }
 for(const n of nodes){
  const p={key:'node-'+n.id,left:n.x-110,top:n.y-30}
  const name=lines(n.name,24),sub=lines(n.role,29)
  vertex(p.key,'1','','group;connectable=1;',p.left,p.top,220,118)
  svg.push(`<g id="${p.key}" role="img" aria-label="${xml(n.name+' · '+n.role)}"><title>${xml(n.name+' · '+n.role)}</title>`)
  putIcon(n.icon,n.x-n.size/2,n.y-n.size/2,n.size,p)
  name.forEach((s,i)=>textAt(s,n.x,n.y+40+i*18,220,16,ink,'center',false,p))
  const short=sub.length+name.length>3?[Array.from(n.role).slice(0,26).join('')+'…']:sub
  short.forEach((s,i)=>textAt(s,n.x,n.y+42+(i+name.length)*18,220,14,muted,'center',false,p))
  svg.push('</g>')
 }
 const styleFor=k=>k==='request'?'':k==='trust'?'7 5':k==='logs'?'2 5':'10 4 2 4'
 for(const e of edges){
  const [color]=flowStyles[e.kind],dash=styleFor(e.kind)
  svg.push(`<g><title>${xml(e.from+' → '+e.to+' · '+e.label)}</title>`)
  line(e.pts,color,dash,true)
  svg.push('</g>')
  const a=nodes.find(n=>n.id===e.from),b=nodes.find(n=>n.id===e.to)
  const port=(key,n,q)=>key+'X='+((q[0]-n.x+110)/220).toFixed(4)+';'+key+'Y='+((q[1]-n.y+30)/118).toFixed(4)+';'+key+'Perimeter=0;'
  const style=`edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=10;html=0;endArrow=open;endFill=0;strokeColor=${color};strokeWidth=1.9;dashed=${dash?1:0};dashPattern=${dash||'1 1'};`+port('exit',a,e.pts[0])+port('entry',b,e.pts.at(-1))
  mx.push(`<mxCell id="edge-${e.i}" edge="1" source="node-${e.from}" target="node-${e.to}" parent="1" style="${style}" value="${e.labelBox?'':xml(e.label)}"><mxGeometry relative="1" as="geometry"><Array as="points">${e.pts.slice(1,-1).map(([x,y])=>'<'+'mxPoint x="'+x+'" y="'+y+'"/>').join('')}</Array></mxGeometry></mxCell>`)
  if(e.labelBox){
   const {x,y,w}=e.labelBox
   textAt(e.label,x+w/2,y+10,w,14,color)
  }
 }
 let cursor=18
 for(const kind of [...new Set(edges.map(e=>e.kind))].sort((a,b)=>Object.keys(flowStyles).indexOf(a)-Object.keys(flowStyles).indexOf(b))){
  const [color,description]=flowStyles[kind]
  line([[cursor,H-30],[cursor+37,H-30]],color,styleFor(kind),true)
  vertex(next(),'1','',`shape=line;strokeWidth=2;strokeColor=${color};dashed=${styleFor(kind)?1:0};dashPattern=${styleFor(kind)||'1 1'};`,cursor,H-31,37,2)
  textAt(description,cursor+46,H-30,146,14,muted,'left')
  cursor+=description.length*7+75
 }
 if(W-cursor>260)textAt('AWS Architecture Icons  ·  July 2026',W-285,H-30,265,14,muted,'right')
 const desc=edges.map(e=>e.from+' to '+e.to+' ('+e.label+')').join('. ')
 return {...layout,
  svg:`<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" role="img" font-family="Arial, sans-serif"><title>${xml(plan.name)} · Proposed architecture</title><desc>${xml(desc)}</desc><rect width="100%" height="100%" fill="#fff"/>${svg.join('')}</svg>`,
  drawio:`<mxfile host="app.diagrams.net" compressed="false"><diagram name="Proposed architecture" id="architecture"><mxGraphModel grid="1" gridSize="10" page="1" pageScale="1" pageWidth="${W}" pageHeight="${H}" background="#ffffff"><root><mxCell id="0"/><mxCell id="1" parent="0"/>${mx.join('')}</root></mxGraphModel></diagram></mxfile>`
 }
}
// Shared rendering code ends here.

try {
  const name = clean(model.name, 'title', 90)
  const diagram = topology(model.diagram, (ids = []) => {
    check(Array.isArray(ids) && new Set(ids).size === ids.length &&
          ids.every(id => typeof id === 'string' && /^T-[0-9]{3,6}$/.test(id) && Number(id.slice(2)) > 0),
          'Use unique, stable task IDs.')
    return ids
  })
  check(diagram, 'Missing diagram.')
  const {svg, drawio, warnings} = architectureDrawing({name, diagram})
  check(!warnings.length, 'Adjust the diagram layout. ' + warnings.join(' / '))
  process.stdout.write(JSON.stringify({
    'architecture.json': JSON.stringify({name,diagram}, null, 2) + '\n',
    'architecture.svg': svg,
    'architecture.drawio': drawio
  }))
} catch (e) {
  console.error(e.message)
  process.exitCode = 1
}
