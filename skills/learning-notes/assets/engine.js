(function(){
  var P=window.PAGE||{},KEY='notes:'+document.title;
  function load(d){try{var v=localStorage.getItem(KEY);return v?JSON.parse(v):d}catch(e){return d}}
  function save(){try{localStorage.setItem(KEY,JSON.stringify(state))}catch(e){}}
  function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;')}
  var state=load({got:{},ladder:{}});state.got=state.got||{};state.ladder=state.ladder||{};
  var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* players: <button id="x" data-play="svgId" data-attr="data-w" data-glow> + PAGE.players[x] = [captions] */
  document.querySelectorAll('[data-play]').forEach(function(btn){
    var svg=document.getElementById(btn.getAttribute('data-play')),attr=btn.getAttribute('data-attr')||'data-w',
        msgs=(P.players||{})[btn.id]||[],msg=document.getElementById(btn.id+'-msg'),ms=+(btn.getAttribute('data-ms')||1900),glow=btn.hasAttribute('data-glow'),t=null;
    function to(n){svg.querySelectorAll('['+attr+']').forEach(function(g){var k=+g.getAttribute(attr);g.classList.toggle('on',glow&&k<=n);g.classList.toggle('off',k>n)});
      if(msg)msg.textContent=(n+1)+' of '+msgs.length+': '+msgs[n]}
    btn.onclick=function(){clearTimeout(t);if(reduce){to(msgs.length-1);return}var n=0;(function tick(){to(n);if(++n<msgs.length)t=setTimeout(tick,ms)})()}});

  /* ladders */
  var titles={};document.querySelectorAll('.scene').forEach(function(c){var w=c.querySelector('.when'),h=c.querySelector('h2');titles[c.id]=(w?w.textContent+': ':'')+(h?h.textContent:'')});
  function renderLadder(){var el=document.getElementById('ladder-list');if(!el)return;var ks=Object.keys(state.ladder);
    if(!ks.length){el.textContent='None yet. A part shows here when you press "Still unclear".';return}
    el.innerHTML='Parts where you used the ladder: '+ks.map(function(k){return '<a href="#'+k+'">'+esc(titles[k]||k)+'</a>'}).join(', ')}
  document.querySelectorAll('.ladder').forEach(function(L){
    var rungs=[].slice.call(L.querySelectorAll('.rung')),bar=L.querySelector('.rungs'),btn=L.querySelector('.next-rung'),sec=L.getAttribute('data-sec'),at=0,seen=0;
    bar.innerHTML=rungs.map(function(r,i){return '<button data-r="'+i+'">Rung '+(i+1)+': '+r.getAttribute('data-name')+'</button>'}).join('');
    function go(i){at=i;seen=Math.max(seen,i);rungs.forEach(function(r,j){r.hidden=j!==i});
      bar.querySelectorAll('button').forEach(function(b,j){b.setAttribute('aria-current',j===i);b.classList.toggle('seen',j<=seen&&j!==i)});btn.hidden=i===rungs.length-1}
    bar.onclick=function(e){var b=e.target.closest('button');if(b)go(+b.getAttribute('data-r'))};
    btn.onclick=function(){go(at+1);state.ladder[sec]=Math.max(state.ladder[sec]||0,at);save();renderLadder()};go(0)});

  /* quizzes: data-q starting with "r" count toward the revision score */
  var rev={},nrev=document.querySelectorAll('.quiz[data-q^="r"]').length;
  document.querySelectorAll('.quiz').forEach(function(Q){var rv=Q.querySelector('.reveal'),base=rv.textContent;
    Q.querySelectorAll('.opts button').forEach(function(b){b.onclick=function(){
      Q.querySelectorAll('.opts button').forEach(function(x){x.classList.remove('right','wrong')});
      var ok=b.hasAttribute('data-ok');b.classList.add(ok?'right':'wrong');if(!ok)Q.querySelector('[data-ok]').classList.add('right');
      rv.hidden=false;rv.textContent=(ok?'Correct. ':'Not quite. ')+base;
      var id=Q.getAttribute('data-q');if(/^r\d$/.test(id)){rev[id]=ok;var n=Object.keys(rev).length,c=Object.keys(rev).filter(function(k){return rev[k]}).length;
        var sc=document.getElementById('score');if(sc)sc.textContent='Score: '+c+' of '+n+(n===nrev?(c===n?'. You are done.':'. Open the parts named in the answers.'):'.')}}})});

  /* knowledge map: PAGE.kk = [text], PAGE.ch = [[sectionId, "ku"|"uu", text]], PAGE.uk = [[sectionId, text]] */
  function chip(h,t,c){return '<a class="mchip'+(c||'')+'" href="#'+h+'">'+esc(t)+'</a>'}
  function renderMap(){if(!document.getElementById('m-kk'))return;
    var kk=(P.kk||[]).map(function(t){return '<span class="mchip">'+esc(t)+'</span>'}),ku=[],uu=[];
    (P.ch||[]).forEach(function(c){if(state.got[c[0]])kk.push(chip(c[0],'✓ '+c[2],' learned'));else(c[1]==='ku'?ku:uu).push(chip(c[0],c[2]))});
    document.getElementById('m-kk').innerHTML=kk.join('');
    document.getElementById('m-ku').innerHTML=ku.join('')||'<span class="muted" style="font-size:13px">All learned</span>';
    document.getElementById('m-uu').innerHTML=uu.join('')||'<span class="muted" style="font-size:13px">All learned</span>';
    document.getElementById('m-uk').innerHTML=(P.uk||[]).map(function(u){return chip(u[0],u[1])}).join('');
    document.querySelectorAll('.got').forEach(function(b){var s=b.getAttribute('data-sec'),on=!!state.got[s];
      b.setAttribute('aria-pressed',on);b.textContent=on?'✓ Learned (press to undo)':'I get it';var el=document.getElementById(s);if(el)el.classList.toggle('done',on)})}
  document.querySelectorAll('.got').forEach(function(b){b.onclick=function(){var s=b.getAttribute('data-sec');if(state.got[s])delete state.got[s];else state.got[s]=1;save();renderMap()}});
  var rs=document.getElementById('reset');if(rs)rs.onclick=function(){state.got={};state.ladder={};save();renderMap();renderLadder()};
  /* print: open the folded blocks, then close them again */
  var shut=[];
  addEventListener('beforeprint',function(){shut=[].slice.call(document.querySelectorAll('details:not([open])'));shut.forEach(function(d){d.open=true})});
  addEventListener('afterprint',function(){shut.forEach(function(d){d.open=false});shut=[]});
  renderMap();renderLadder();
})();
