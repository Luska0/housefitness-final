import re
def sub(f,a,b,c=1):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b,c))
sub('js/data.js','558487455882','5584987455882')
h='index.html'
sub(h,'style.css?v=1','style.css?v=2');sub(h,'data.js?v=1','data.js?v=2');sub(h,'main.js?v=1','main.js?v=2')
sub(h,'<video ','<div class="luz"></div><video ')
c='css/style.css'
s=open(c).read()
a=s.index('.grade{display:grid');b=s.index('.alunos{padding')
s=s[:a]+'''.grade{display:grid;gap:.8rem}.card{position:relative;overflow:hidden;display:flex;gap:1rem;align-items:center;text-align:left;font:inherit;color:var(--noite);background:linear-gradient(110deg,var(--a),var(--b) 160%);border:0;border-radius:18px;padding:.8rem;cursor:pointer;transition:transform .2s,box-shadow .3s}
.card::after{content:"";position:absolute;inset:0;pointer-events:none;opacity:0;background:radial-gradient(220px at var(--x,50%) var(--y,50%),#fffb,transparent);mix-blend-mode:soft-light;transition:opacity .3s}
.card i{position:relative;flex:none;isolation:isolate}.card i::before{content:"";position:absolute;inset:-12px;z-index:-1;border-radius:50%;background:var(--b);filter:blur(16px);opacity:0;transition:.4s}
.card img{width:96px;height:96px;object-fit:cover;border-radius:12px;transition:.4s}.card h3{font-size:1.35rem;margin-bottom:.3rem}
.card u{display:block;text-decoration:none;font:600 .95rem var(--det);max-height:0;opacity:0;transform:translateY(12px);transition:.35s}
.card:hover,.card:focus-visible{box-shadow:0 18px 40px #0005}.card:hover::after{opacity:1}.card:hover i::before{opacity:.9}.card:hover img{transform:translateY(-6px) scale(1.08)}.card:hover u,.card:focus-visible u{max-height:2em;opacity:1;transform:none}
@media(hover:none){.card u{max-height:2em;opacity:1;transform:none}}
'''+s[b:]
a=s.index('#detalhe{position:fixed');b=s.index('#fechar{')
s=s[:a]+'''#detalhe{position:fixed;inset:0;z-index:40;overflow-y:auto;overflow-x:hidden;display:grid;grid-template-columns:1fr 1fr;background:linear-gradient(150deg,var(--a),var(--b));color:var(--noite)}#detalhe[hidden]{display:none}
#detalhe>img{width:100%;height:100%;min-height:0;object-fit:cover}#detalhe article{position:relative;overflow:hidden;padding:12vh 6vw 110px;min-height:100%}
.letreiro{position:absolute;top:2vh;left:0;white-space:nowrap;font:900 18vh/1 Archivo;opacity:.09;pointer-events:none;animation:corre 30s linear infinite}@keyframes corre{to{transform:translateX(-50%)}}
#detalhe h2{position:relative;font-size:clamp(2.2rem,4.5vw,4.5rem)}#detalhe h2 span{display:inline-block;white-space:nowrap}#detalhe h2 b{display:inline-block;animation:entra .6s calc(.35s + var(--i)*.03s) both}
@keyframes entra{from{opacity:0;transform:translateY(.7em)}}#detalhe ul{list-style:none;margin:1.5rem 0}#detalhe li{padding:.6rem 0;border-top:1px solid #0003;animation:entra .5s calc(.7s + var(--i)*.12s) both}#detalhe h3{font:600 1.4rem var(--det);margin-bottom:.5rem}#detalhe .btn{margin-top:2rem;background:var(--noite);color:var(--parede)}
.setas{position:fixed;bottom:18px;right:18px;display:flex;gap:.6rem}.setas button,
'''+s[b:].replace('#fechar{position:fixed;top:18px;right:18px;z-index:1;','#fechar{position:fixed;top:18px;right:18px;z-index:2;',1)
# .setas compartilha o visual do botão fechar
s=s.replace(".setas button,\n#fechar{",".setas button{border:0;border-radius:99px;width:52px;height:52px;background:var(--noite);color:var(--parede);font-size:1.3rem;cursor:pointer}\n#fechar{")
s=s.replace('animation:boia 7s ease-in-out infinite alternate}@keyframes boia{to{transform:translateY(-18px)}}','animation:boia 7s ease-in-out infinite alternate}@keyframes boia{to{translate:0 -18px}}')
s=s.replace('#detalhe{display:block}#detalhe>img{height:42vh}#detalhe article{padding-top:3rem}','#detalhe{display:block}#detalhe>img{height:42vh}#detalhe article{padding-top:3rem}')
s=s.replace('@media(prefers-reduced-motion','''.luz{position:absolute;z-index:-2;inset:0;background:radial-gradient(45% 50% at 68% 42%,#ee7c3626,transparent)}
/* fundos: poeira na luz (Força), ondas de som (Ritmo), feixes (Luta, alunos) */
.sec,.alunos,.manifesto,.fim{position:relative;isolation:isolate}.sec::before,.alunos::before,.manifesto::before,.fim::before{content:"";position:absolute;inset:0;z-index:-1;pointer-events:none}
#forca::before,.manifesto::before,.fim::before{background:radial-gradient(2px 2px at 20% 30%,var(--lampada),transparent),radial-gradient(1.5px 1.5px at 70% 60%,var(--laranja),transparent),radial-gradient(2px 2px at 45% 85%,var(--lampada),transparent);background-size:240px 240px;opacity:.45;animation:sobepo 16s linear infinite}@keyframes sobepo{to{background-position:0 -240px}}
#ritmo::before{background:repeating-radial-gradient(circle at 100% 0,transparent 0 58px,#ee7c3633 59px 61px,transparent 62px 120px);animation:onda 5s ease-in-out infinite alternate}@keyframes onda{to{opacity:.3}}
#luta::before,.alunos::before{background:repeating-linear-gradient(115deg,transparent 0 140px,#ffd9a812 141px 143px,transparent 144px 280px);background-size:200% 100%;animation:feixe 18s linear infinite}@keyframes feixe{to{background-position:-200% 0}}
.w{display:inline-block}
.cur,.cur *{cursor:none!important}#ponto,#anel{position:fixed;left:0;top:0;z-index:100;pointer-events:none;border-radius:50%;translate:-50% -50%}#ponto{width:8px;height:8px;background:var(--laranja)}
#anel{width:34px;height:34px;border:1.5px solid var(--lampada);display:grid;place-content:center;font:600 .9rem var(--det);color:transparent;transition:width .25s,height .25s,background .25s}#anel.ver{width:76px;height:76px;background:var(--noite);color:var(--lampada)}
@media(prefers-reduced-motion''')
open(c,'w').write(s)

j='js/main.js'
sub(j,'<img src="${img(x.img)}" alt="" loading="lazy"><span><h3>${x.nome}</h3>${x.desc}</span>','<i><img src="${img(x.img)}" alt="" loading="lazy"></i><span><h3>${x.nome}</h3>${x.desc}<u>Ver detalhes</u></span>')
s=open(j).read()
a=s.index('/* detalhe:');b=s.index('const abas=')
s=s[:a]+'''/* detalhe: o hash é a fonte da verdade, então link compartilhado e botão voltar funcionam */
const det=$("#detalhe");let abriuAqui=false,foco,origem,anim;
const circulo=r=>`circle(${r} at ${origem[0]}px ${origem[1]}px)`,opc={duration:calmo?0:650,easing:"cubic-bezier(.7,0,.2,1)"};
function pinta(x){const letras=()=>{let i=0;return x.nome.split(" ").map(w=>`<span>${[...w].map(l=>`<b style="--i:${i++}">${l}</b>`).join("")}</span>`).join(" ")};
 det.style.setProperty("--a",x.c[0]);det.style.setProperty("--b",x.c[1]);
 det.innerHTML=`<button id="fechar">Fechar</button><img src="${img(x.img)}" alt="${x.nome}"><article><div class="letreiro" aria-hidden="true">${(x.nome+" · ").repeat(6)}</div><h2 id="dt" aria-label="${x.nome}">${letras()}</h2><p>${x.desc}</p><ul>${x.dest.map((d,i)=>`<li style="--i:${i}">${d}</li>`).join("")}</ul><h3>Quando</h3>${x.quando.map(q=>`<p>${q}</p>`).join("")}<p>Valor sob consulta.</p><a class="btn" target="_blank" rel="noopener" href="${link("Olá! Quero saber sobre "+x.nome+".")}">Perguntar no WhatsApp</a></article><div class="setas"><button data-d="-1" aria-label="Modalidade anterior">←</button><button data-d="1" aria-label="Próxima modalidade">→</button></div>`;
 det.scrollTop=0;$("#fechar").onclick=fechar;$$(".setas button").forEach(b=>b.onclick=()=>passa(+b.dataset.d))}
const atual=()=>D.itens.findIndex(i=>"#"+i.id==location.hash);
function passa(d){const n=D.itens.length,i=(atual()+d+n)%n;history.replaceState(null,"","#"+D.itens[i].id);sync();$(`.setas [data-d="${d}"]`).focus()}
function sync(){const x=D.itens[atual()],aberto=!det.hidden&&!det.dataset.saindo;
 [$("header"),$("main"),$("footer")].forEach(e=>e.inert=!!x);
 document.documentElement.style.overflow=x?"hidden":"";
 if(x){lenis&&lenis.stop();det.setAttribute("data-lenis-prevent","");anim&&anim.cancel();delete det.dataset.saindo;pinta(x);det.hidden=false;
  if(!aberto){origem=origem||[innerWidth/2,innerHeight/2];anim=det.animate({clipPath:[circulo("0px"),circulo("150%")]},opc);$("#fechar").focus()}return}
 lenis&&lenis.start();if(!aberto)return;det.dataset.saindo=1;
 anim=det.animate({clipPath:[circulo("150%"),circulo("0px")]},{...opc,fill:"forwards"});
 anim.onfinish=()=>{det.hidden=true;delete det.dataset.saindo;anim.cancel();foco&&foco.focus({preventScroll:true});foco=origem=null}}
function fechar(){if(abriuAqui){abriuAqui=false;history.back()}else{history.replaceState(null,"",location.pathname+location.search);sync()}}
$$(".card").forEach(c=>c.onclick=e=>{const r=c.getBoundingClientRect();origem=e.detail?[e.clientX,e.clientY]:[r.x+r.width/2,r.y+r.height/2];foco=c;abriuAqui=true;history.pushState(null,"","#"+c.dataset.id);sync()});
let tx,ty;det.addEventListener("touchstart",e=>{tx=e.touches[0].clientX;ty=e.touches[0].clientY},{passive:true});
det.addEventListener("touchend",e=>{const dx=e.changedTouches[0].clientX-tx,dy=e.changedTouches[0].clientY-ty;if(Math.abs(dx)>60&&Math.abs(dx)>Math.abs(dy)*1.5)passa(dx<0?1:-1)});
addEventListener("popstate",sync);addEventListener("keydown",e=>{if(e.key=="Escape"){if(!det.hidden)fechar();fechaMenu()}if(!det.hidden&&e.key=="ArrowRight")passa(1);if(!det.hidden&&e.key=="ArrowLeft")passa(-1)});

'''+s[b:]

a=s.index('const fr=$("#frase");')
s=s[:a]+'''const fr=$("#frase"),G=window.gsap&&window.ScrollTrigger&&!calmo?window.gsap:null;let entrada;
function palavras(el){[...el.childNodes].forEach(n=>{if(n.nodeType==3){const f=document.createDocumentFragment();n.textContent.split(/(\\s+)/).forEach(t=>{if(!t)return;if(!t.trim())return f.append(t);const s=document.createElement("span");s.className="w";s.textContent=t;f.append(s)});n.replaceWith(f)}else palavras(n)})}
if(G){G.registerPlugin(ScrollTrigger);lenis&&lenis.on("scroll",ScrollTrigger.update);
 palavras(fr);G.fromTo("#frase .w",{opacity:.12},{opacity:1,stagger:.1,ease:"none",scrollTrigger:{trigger:fr,start:"top 80%",end:"bottom 45%",scrub:true}});
 $$("main h2").forEach(h=>{palavras(h);G.from(h.querySelectorAll(".w"),{y:40,opacity:0,stagger:.08,duration:.7,scrollTrigger:{trigger:h,start:"top 85%"}})});
 G.set(".card",{y:60,opacity:0});ScrollTrigger.batch(".card",{start:"top 92%",once:true,onEnter:l=>G.to(l,{y:0,opacity:1,stagger:.12,duration:.7,clearProps:"transform,opacity"})});
 $$(".hero h1 span").forEach(sp=>{const alvo=sp.querySelector("em")||sp;sp.setAttribute("aria-hidden","true");alvo.innerHTML=[...alvo.textContent].map(l=>`<span class="w">${l}</span>`).join("")});
 $(".hero h1").setAttribute("aria-label","Sua segunda casa.");
 entrada=G.timeline({paused:true,defaults:{ease:"power3.out"}})
  .from(".luz",{scale:1.35,opacity:0,duration:2.2},0)
  .from(".hero h1 .w",{y:90,opacity:0,stagger:.045,duration:.7},.1)
  .from(".hero video",{y:120,scale:.8,opacity:0,duration:1.2},.5)
  .from([".frame",".heroacts",".nums","header"],{opacity:0,stagger:.2,duration:.6,clearProps:"opacity"},1.2);
 const par={trigger:".hero",start:"top top",end:"bottom top",scrub:true};
 G.to(".hero h1",{yPercent:-18,ease:"none",scrollTrigger:par});G.to(".hero video",{yPercent:14,ease:"none",scrollTrigger:{...par}})}

/* cards: inclinação e brilho; cursor e botões magnéticos só com mouse */
if(matchMedia("(hover:hover) and (pointer:fine)").matches&&!calmo){
 $$(".card").forEach(c=>{c.onpointermove=e=>{const r=c.getBoundingClientRect(),x=(e.clientX-r.x)/r.width,y=(e.clientY-r.y)/r.height;c.style.setProperty("--x",x*100+"%");c.style.setProperty("--y",y*100+"%");c.style.transform=`perspective(800px) rotateX(${(.5-y)*10}deg) rotateY(${(x-.5)*8}deg)`};c.onpointerleave=()=>c.style.transform=""});
 document.body.insertAdjacentHTML("beforeend",'<div id="ponto"></div><div id="anel">Ver</div>');document.documentElement.classList.add("cur");
 const p=$("#ponto"),a=$("#anel");let mx=-99,my=-99,ax=-99,ay=-99;
 addEventListener("pointermove",e=>{mx=e.clientX;my=e.clientY;p.style.left=mx+"px";p.style.top=my+"px";a.classList.toggle("ver",!!e.target.closest(".card"))});
 (function segue(){ax+=(mx-ax)*.18;ay+=(my-ay)*.18;a.style.left=ax+"px";a.style.top=ay+"px";requestAnimationFrame(segue)})();
 $$("main .btn").forEach(b=>{b.onpointermove=e=>{const r=b.getBoundingClientRect();b.style.translate=`${(e.clientX-r.x-r.width/2)*.22}px ${(e.clientY-r.y-r.height/2)*.35}px`};b.onpointerleave=()=>b.style.translate=""})}

'''+s[s.index('const L=$("#loader")'):]
s=s.replace('setTimeout(()=>{L.remove();numeros()},850)','entrada&&entrada.play();setTimeout(()=>{L.remove();numeros()},850)')
open(j,'w').write(s)
