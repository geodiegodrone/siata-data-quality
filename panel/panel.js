const units={t:'Temperatura · °C',h:'Humedad relativa · %',pr:'Presión · hPa',vv:'Velocidad · m/s',vv_max:'Ráfaga · m/s',dv:'Dirección · °',dv_max:'Dirección de ráfaga · °',p:'Lluvia · mm',p1:'Lluvia 1 · mm',p2:'Lluvia 2 · mm',nivel:'Nivel · unidad sin confirmar',radiacion:'Radiación · W/m²'}
const methods={nivel:'Persistencia',t:'Regresión Ridge',p1:'Bosque de dos etapas',radiacion:'Bosque ajustado'}
const hour=3600000
// Reloj civil de Bogotá. La aritmética UTC evita emplear la zona del navegador.
const stamp=s=>Date.parse(s+':00:00Z')
const key=t=>new Date(t).toISOString().slice(0,13)
const fmt=n=>n==null?'—':n.toLocaleString('es-CO',{maximumFractionDigits:3})
function badge(f,n,a,b){
 if(n<2)return '<span class="badge">Sin evaluación</span>'
 const A=Math.floor(n*a/100),B=Math.max(A+1,Math.floor(n*b/100))
 const [c,label]=f<=A?['ok','✓ Aceptable']:f<=B?['warn','! Alerta']:['bad','▲ Crítico']
 return '<span class="badge '+c+'">'+label+' · '+fmt(100*(n-f)/n)+' %</span><small>'+f+' fallos de '+n+' oportunidades</small>'
}
function dates(from,to){
 for(const [id,text,value] of [['from','Desde',from],['to','Hasta',to]])
  el('filters').insertAdjacentHTML('beforeend','<label>'+text+'<input type="date" id="'+id+'" min="2025-11-30" max="2026-04-30" value="'+value+'"></label>')
}
function range(){
 const a=el('from'),b=el('to')
 if(!a.value||!b.value||!a.validity.valid||!b.validity.valid||a.value>b.value){
  el('view').textContent='Seleccione fechas válidas en orden, entre noviembre de 2025 y abril de 2026.'
  return
 }
 return [stamp(a.value+'T00'),stamp(b.value+'T00')+24*hour]
}
function slice(d,v,[a,b]){
 const t=stamp(d.inicio),i=Math.max(0,(a-t)/hour),j=Math.max(0,(b-t)/hour)
 return d.variables[v].horas.slice(i,j).map((r,k)=>({r,t:t+(i+k)*hour,flag:d.flags[i+k]}))
}
function cards(items){
 return '<div class="cards">'+items.map(([n,l])=>'<div>'+l+'<b>'+n+'</b></div>').join('')+'</div>'
}
async function dashboard(events){
 const net=JSON.parse(await read('red.json')), forecasts={}
 await Promise.all(Object.keys(methods).map(async v=>forecasts[v]=JSON.parse(await read(v+'.json'))))
 el('health').onclick=()=>{
  start('health','Salud de la red','Cuatro estaciones · Hora de Colombia (UTC−5) · Seleccione una variable para examinar su serie.')
  dates('2026-01-01','2026-04-30')
  function show(){
   const span=range();if(!span)return
   let rows='',missing=0,alerts=0,critical=0
   for(const [k,d] of Object.entries(net))for(const [v,f] of Object.entries(d.variables)){
    const a=slice(d,v,span)
    const [m,iv,n,s]=a.reduce((acc,{r})=>acc.map((x,i)=>x+r[i+1]),[0,0,0,0])
    const cells=[badge(m,a.length*60,1,5),badge(iv,f.dominio?a.length*60-m:0,0,1),badge(s,n,1,3)]
    missing+=m
    alerts+=cells.some(c=>c.includes('warn'))&&!cells.some(c=>c.includes("badge bad"))?1:0
    critical+=cells.some(c=>c.includes("badge bad"))?1:0
    rows+='<tr><td><b>'+k+'</b></td><td><button data-st="'+k+'" data-v="'+v+'">'+units[v]+' →</button></td><td>'+cells.join('</td><td>')+'<small>Umbral Δ '+fmt(f.limite)+'</small></td></tr>'
   }
   el('view').innerHTML=cards([[12,'Variables'],[critical,'Con estado crítico'],[alerts,'En alerta sin crítico'],[missing,'Minutos-variable ausentes']])+
   '<details><summary>Umbrales de fallos y acciones del turno</summary><p>Completitud 1 / 5 %, validez 0 / 1 %, consistencia 1 / 3 %. Hasta el primer límite es aceptable, hasta el segundo es alerta y por encima es crítico. Se redondea hacia abajo con al menos un caso en alerta. Menos de dos oportunidades queda sin evaluación.</p><p>En alerta revise reloj, unidades y sensores cercanos. En crítico active respaldo y contraste antes de descartar extremos. Diciembre calibra los saltos y se excluye de su evaluación. Se cuentan minutos dentro del soporte de cada archivo.</p></details><p>Porcentaje de cumplimiento y fallos sobre oportunidades · Umbral Δ en unidades de la variable</p><table><thead><tr><th>Estación<th>Variable<th>Completitud<th>Validez<th>Consistencia</tr></thead><tbody>'+rows+'</tbody></table>'
   for(const b of document.querySelectorAll('[data-v]'))b.onclick=()=>series(b.dataset.st,b.dataset.v,el('from').value,el('to').value)
  }
  el('filters').onchange=show;show()
 }
 function series(k='803',v='nivel',a='2026-03-12',b='2026-03-16'){
  start('series','Serie horaria','Hora colombiana · Fechas inclusivas · Las marcas de calidad y episodios corresponden a la estación.')
  const st=select('station','Estación',Object.keys(net));st.value=k
  const variable=select('variable','Variable',[])
  function options(){
   variable.replaceChildren()
   for(const name of Object.keys(net[st.value].variables))variable.add(new Option(units[name],name))
   variable.value=Object.keys(net[st.value].variables).find(x=>methods[x])||variable.value
  }
  options();variable.value=v;dates(a,b)
  function show(){
   const span=range();if(!span)return
   const name=variable.value,rows=slice(net[st.value],name,span)
   if(!rows.length){el('view').textContent='Sin horas en el soporte de esta estación.';return}
   const byHour=new Map(rows.map(r=>[r.t,r]))
   for(const r of rows)r.p=forecasts[name]?.[key(r.t)]
   for(const e of events)if(e.estacion===st.value){
    const t=Date.parse(e.inicio.slice(0,19)+'Z')
    for(let u=Math.floor(t/hour)*hour;u<t+e.minutos*60000;u+=hour){
     const row=byHour.get(u)
     if(row)(row.events??=new Set()).add(e.motivo)
    }
   }
   draw(rows,name)
  }
  st.onchange=options;el('filters').onchange=show;show()
 }
 el('series').onclick=()=>series()
 el('help').onclick=help
 el('health').click()
}
function draw(rows,v){
 const rain=['p','p1','p2'].includes(v),angle=v.startsWith('dv'),n=rows.length
 const values=rows.flatMap(({r,p})=>[r[0],p?.inf,p?.sup]).filter(Number.isFinite)
 const lo=angle?0:Math.min(0,...values),hi=angle?360:Math.max(1,...values)
 const w=880/n,x=i=>97+(i+.5)*w,y=z=>240-218*(z-lo)/(hi-lo)
 let s='<svg id="plot" viewBox="0 0 1000 380" role="img" aria-label="Observación y marcas por hora">'
 for(let j=0;j<=4;j++){
  const z=lo+j*(hi-lo)/4
  s+='<line x1="97" x2="977" y1="'+y(z)+'" y2="'+y(z)+'"/><text x="88" text-anchor="end" y="'+(y(z)+4)+'">'+fmt(z)+'</text>'
 }
 for(let j=0;j<6;j++){
  const i=Math.round(j*(n-1)/5)
  s+='<text x="'+x(i)+'" text-anchor="'+(j===5?'end':j===0?'start':'middle')+'" y="266">'+key(rows[i].t).slice(5).replace('T',' · ')+'h</text>'
 }
 const tags=[['Hueco','#866411'],['Episodio','#a73357'],['Bandera','#6350a7']]
 tags.forEach(([l],i)=>s+='<text x="10" y="'+(299+27*i)+'">'+l+'</text>')
 function line(get,color,dash){
  let path='',prev=false
  rows.forEach((a,i)=>{
   const z=get(a)
   if(Number.isFinite(z))path+=(prev?'L':'M')+x(i)+' '+y(z)
   prev=Number.isFinite(z)
  })
  return '<path d="'+path+'" fill="none" stroke="'+color+'" stroke-width="2" stroke-dasharray="'+dash+'"/>'
 }
 rows.forEach(({r,p,events,flag},i)=>{
  const rect=(top,height,color)=>'<rect x="'+(x(i)-w/2)+'" y="'+top+'" width="'+Math.max(w,1)+'" height="'+height+'" fill="'+color+'"/>'
  if(p)s+=rect(y(p.sup),y(p.inf)-y(p.sup),'#d6e5fa')
  if(r[0]!=null){
   if(rain)s+=rect(y(r[0]),y(0)-y(r[0]),'#006b70')
   else if(angle||n<200)s+='<circle cx="'+x(i)+'" cy="'+y(r[0])+'" r="2.3" fill="#006b70"/>'
  }
  ;[r[1],events,flag].forEach((b,j)=>{if(b)s+=rect(287+j*27,13,tags[j][1])})
 })
 if(!rain&&!angle)s+=line(a=>a.r[0],'#006b70','none')
 s+=line(a=>a.p?.pred,'#923908','6 4')+'<path id="guide" stroke="#142e45" stroke-width="1.4"/></svg>'
 const count=rows.filter(a=>a.p).length
 el('view').innerHTML=cards([[n,'Horas'],[rows.reduce((a,b)=>a+b.r[1],0),'Minutos ausentes'],[rows.filter(a=>a.events).length,'Horas con episodio'],[count,'Pronósticos']])+
 '<b>'+units[v]+'</b> · <strong>'+(rain?'Barras de acumulado':angle?'Puntos de media circular':'Línea observada')+'</strong> · '+
 (count?'<span style="color:#923908">– – '+methods[v]+' a 1 h</span> · Banda azul con cobertura objetivo del 90 %':methods[v]?'Sin pronósticos evaluables en este tramo':'Sin modelo en B para esta variable')+
 '<div id="chart">'+s+'</div><input id="cursor" aria-label="Hora de consulta" type="range" min="0" max="'+(n-1)+'"><div id="detail"></div><small>Deslice o use las flechas para consultar cada hora. Los huecos indican al menos un minuto ausente. Episodios de marzo y abril. Pronósticos retrospectivos de febrero a abril, solo en horas evaluables. El intervalo puede fallar en extremos.</small>'
 function inspect(i){
  const {r,t,p,events,flag}=rows[i]
  el('cursor').value=i
  el('guide').setAttribute('d','M'+x(i)+' 14V360')
  el('detail').textContent=key(t).replace('T',' ')+':00 COT · Observado '+fmt(r[0])+' · Faltan '+r[1]+' min · Códigos distintos de 1 '+(flag||'—')+' · Detección '+(events?[...events].join(', '):'—')+(p?' · Pronóstico '+fmt(p.pred)+' ['+fmt(p.inf)+' a '+fmt(p.sup)+']':'')
 }
 el('cursor').oninput=e=>inspect(+e.target.value)
 el('plot').onpointermove=el('plot').onclick=e=>{
  const box=el('plot').getBoundingClientRect()
  inspect(Math.min(n-1,Math.max(0,Math.floor(((e.clientX-box.left)*1000/box.width-97)/w))))
 }
 inspect(0)
}
function help(){
 start('help','Guía de lectura','Fuente · Cuatro archivos de evaluación SIATA. Última actualización de datos al 30 de abril de 2026. Uso histórico, sin conexión en vivo.')
 el('filters').onchange=null
 el('view').innerHTML='<h2>Variables y unidades inferidas</h2><table>'+Object.entries(units).map(([v,u])=>'<tr><th>'+v+'</th><td>'+u+'</td></tr>').join('')+'</table>'+
 '<h2>Cómo leer las marcas</h2><p>Hueco indica pérdida de minutos o centinelas. Bandera recoge códigos originales distintos de 1. El 1 es la referencia usual y el 2 es ambiguo. Los códigos son de fila y su interpretación es tentativa.</p>'+
 '<ul><li>367 · 154 saturación, 1511 pulso mínimo, 1567 posible calma.</li><li>803 · 151 y 251 niveles altos, 1504 lecturas negativas, 1502 y 2502 origen incierto.</li><li>6004 · 1582 señal baja, 1583 alta.</li><li>35 · 1511 y 1512 desacuerdo de canales, 151 asociado a centinelas, 251 y 2512 evidencia escasa.</li></ul>'+
 '<p>Episodio agrupa detecciones de C. IF es el modelo Isolation Forest. Rango, salto, persistencia y coherencia son reglas. Comunicación indica ausencia, sensor sugiere problemas de medición, configuración apunta a inconsistencias y evento físico requiere contraste de campo. Indeterminada conserva la duda. La severidad ordena la revisión técnica.</p>'+
 '<h2>Criterios y límites</h2><p>Reloj de 6004 desplazado −5 h por evidencia solar. Las ventanas de archivo difieren en sus extremos. Media con 54 minutos o más, dirección por vectores sin unir 359° con 1°, lluvia acumulada solo con 60 minutos. El guion señala falta de estimación o marca.</p>'+
 '<p>Completitud mide disponibilidad. Validez exige humedad entre 0 y 100, direcciones entre 0 y 360, temperatura desde −273,15 °C y demás magnitudes no negativas salvo nivel, sin dominio confirmado. Consistencia usa pares válidos desde enero y el percentil 99,5 del cambio absoluto de diciembre, circular para direcciones.</p>'+
 '<p>Las relaciones usan medias o acumulados horarios. Pearson mide asociación lineal y Spearman compara rangos. El ajuste resta la media de cada mes y hora. Ninguna correlación confirma causalidad. Las señales y pronósticos requieren revisión humana antes de emitir avisos.</p>'
}
