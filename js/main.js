(()=>{const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],D=window.HF,
calmo=matchMedia("(prefers-reduced-motion: reduce)").matches,foto=(n,cls,alt="",w=1200,h=1500)=>`<i class="ph ${cls}"><span>${n}.jpg<br>${w}×${h}</span><img src="assets/${n}.jpg" alt="${alt}" width="${w}" height="${h}" loading="lazy" onerror="this.remove()"></i>`;
const link=t=>D.wa+"?text="+encodeURIComponent(t);
$$(".wa").forEach(a=>{a.href=link("Olá! Quero conhecer a House Fitness.");a.target="_blank";a.rel="noopener"});

$("#vitrine").insertAdjacentHTML("beforeend",D.secoes.map((s,i)=>`<section id="${s.id}" class="sec ${i%2?"clara inv":""}">${foto("capa-"+s.id,"capa",s.nome+" na House Fitness",1200,1600)}<div><h2>${s.titulo}</h2><p>${s.texto}</p><div class="grade">${D.itens.filter(x=>x.sec==s.id).map(x=>`<button class="card" data-id="${x.id}" style="--a:${x.c[0]};--b:${x.c[1]}">${foto(x.id,"mini",x.nome)}<span><h3>${x.nome}</h3>${x.desc}<u>Ver detalhes</u></span></button>`).join("")}</div></div></section>`).join(""));
$("#carrossel").innerHTML=D.depo.map(d=>`<blockquote>“${d[0]}”<cite>${d[1]}, avaliação no Google</cite></blockquote>`).join("");

const lenis=window.Lenis&&!calmo?new Lenis({lerp:.1}):null;
if(lenis){const r=t=>{lenis.raf(t);requestAnimationFrame(r)};requestAnimationFrame(r)}
const menu=$("#menu"),bur=$("#burger");
const fechaMenu=()=>{menu.classList.remove("aberto");bur.setAttribute("aria-expanded","false");lenis&&lenis.start()};
bur.onclick=()=>{const o=menu.classList.toggle("aberto");bur.setAttribute("aria-expanded",o);lenis&&(o?lenis.stop():lenis.start())};
$$('a[href^="#"]').forEach(a=>a.onclick=e=>{e.preventDefault();fechaMenu();const el=$(a.getAttribute("href"));const off=el.classList.contains("sec")?-136:0;
lenis?lenis.scrollTo(el,{offset:off}):scrollTo({top:el.getBoundingClientRect().top+scrollY+off,behavior:"smooth"})});

/* detalhe: o hash é a fonte da verdade, então link compartilhado e botão voltar funcionam */
const det=$("#detalhe");let abriuAqui=false,foco,origem,anim;
function circulo(cores,abre,fim){$("#onda")?.remove();if(calmo)return fim();
 const [x,y]=origem,r=Math.hypot(Math.max(x,innerWidth-x),Math.max(y,innerHeight-y)),o=document.createElement("div");o.id="onda";
 Object.assign(o.style,{left:x-r+"px",top:y-r+"px",width:2*r+"px",height:2*r+"px",background:`linear-gradient(150deg,${cores[0]},${cores[1]})`});document.body.append(o);
 const q=[{transform:"scale(0)"},{transform:"scale(1)"}];anim=o.animate(abre?q:q.reverse(),{duration:550,easing:"cubic-bezier(.7,0,.2,1)",fill:"forwards"});anim.onfinish=()=>{fim()}}
function pinta(x){const letras=()=>{let i=0;return x.nome.split(" ").map(w=>`<span>${[...w].map(l=>`<b style="--i:${i++}">${l}</b>`).join("")}</span>`).join(" ")};
 det.style.setProperty("--a",x.c[0]);det.style.setProperty("--b",x.c[1]);
 det.innerHTML=`<button id="fechar">Fechar</button>${foto(x.id,"grande",x.nome)}<article><div class="letreiro" aria-hidden="true">${(x.nome+" · ").repeat(6)}</div><h2 id="dt" aria-label="${x.nome}">${letras()}</h2><p>${x.desc}</p><div class="quando"><h3>Quando</h3>${x.quando.map(q=>`<p>${q}</p>`).join("")}</div><ul>${x.dest.map((d,i)=>`<li style="--i:${i}">${d}</li>`).join("")}</ul><h3>Como é</h3><p>${x.sobre}</p><h3>Benefícios</h3><dl>${x.ben.map(b=>`<dt>${b[0]}</dt><dd>${b[1]}</dd>`).join("")}</dl><h3>Para quem é</h3><p>${x.pra}</p><p>Valor sob consulta.</p><a class="btn" target="_blank" rel="noopener" href="${link("Olá! Quero saber sobre "+x.nome+".")}">Perguntar no WhatsApp</a></article><div class="setas"><button data-d="-1" aria-label="Modalidade anterior">←</button><button data-d="1" aria-label="Próxima modalidade">→</button></div>`;
 det.scrollTop=0;$("#fechar").onclick=fechar;$$(".setas button").forEach(b=>b.onclick=()=>passa(+b.dataset.d))}
const atual=()=>D.itens.findIndex(i=>"#"+i.id==location.hash);
function passa(d){const n=D.itens.length,i=(atual()+d+n)%n;history.replaceState(null,"","#"+D.itens[i].id);sync();$(`.setas [data-d="${d}"]`).focus()}
function sync(){$("#anel")?.classList.remove("ver");const x=D.itens[atual()],aberto=!det.hidden&&!det.dataset.saindo;
 [$("header"),$("main"),$("footer")].forEach(e=>e.inert=!!x);
 document.documentElement.style.overflow=x?"hidden":"";
 if(x){lenis&&lenis.stop();det.setAttribute("data-lenis-prevent","");anim&&anim.cancel();$("#onda")?.remove();delete det.dataset.saindo;pinta(x);det.hidden=false;
  if(!aberto){origem=origem||[innerWidth/2,innerHeight/2];det.style.opacity=0;circulo(x.c,true,()=>{det.style.opacity="";$("#onda")?.remove();calmo||det.animate({opacity:[0,1]},250);$("#fechar").focus()})}return}
 lenis&&lenis.start();if(!aberto)return;det.dataset.saindo=1;
 const cores=[det.style.getPropertyValue("--a"),det.style.getPropertyValue("--b")];det.hidden=true;origem=origem||[innerWidth/2,innerHeight/2];
 circulo(cores,false,()=>{$("#onda")?.remove();delete det.dataset.saindo;foco&&foco.focus({preventScroll:true});foco=origem=null})}
function fechar(){if(abriuAqui){abriuAqui=false;history.back()}else{history.replaceState(null,"",location.pathname+location.search);sync()}}
$$(".card").forEach(c=>c.onclick=e=>{const r=c.getBoundingClientRect();origem=e.detail?[e.clientX,e.clientY]:[r.x+r.width/2,r.y+r.height/2];foco=c;abriuAqui=true;history.pushState(null,"","#"+c.dataset.id);sync()});
let tx,ty;det.addEventListener("touchstart",e=>{tx=e.touches[0].clientX;ty=e.touches[0].clientY},{passive:true});
det.addEventListener("touchend",e=>{const dx=e.changedTouches[0].clientX-tx,dy=e.changedTouches[0].clientY-ty;if(Math.abs(dx)>60&&Math.abs(dx)>Math.abs(dy)*1.5)passa(dx<0?1:-1)});
addEventListener("popstate",sync);addEventListener("keydown",e=>{if(e.key=="Escape"){if(!det.hidden)fechar();fechaMenu()}if(!det.hidden&&e.key=="ArrowRight")passa(1);if(!det.hidden&&e.key=="ArrowLeft")passa(-1)});

const abas=$$(".abas a"),ativa=()=>{let n=0;D.secoes.forEach((s,i)=>{if($("#"+s.id).getBoundingClientRect().top<innerHeight*.5)n=i});
 abas.forEach((a,i)=>a.classList.toggle("on",i==n));$("#pilula").style.transform=`translateX(${n*92}px)`};
addEventListener("scroll",ativa,{passive:true});ativa();

const car=$("#carrossel");let x0=null,s0;
car.onpointerdown=e=>{if(e.pointerType!="mouse")return;x0=e.clientX;s0=car.scrollLeft;car.setPointerCapture(e.pointerId)};
car.onpointermove=e=>{if(x0!==null)car.scrollLeft=s0+x0-e.clientX};
car.onpointerup=car.onpointercancel=()=>x0=null;

function numeros(){if(calmo)return;$$(".nums b").forEach(b=>{const n=+b.dataset.n,t0=performance.now(),dec=n%1?1:0;
 const f=t=>{const p=Math.min((t-t0)/1200,1);b.textContent=(n*p).toFixed(dec).replace(".",",");p<1&&requestAnimationFrame(f)};requestAnimationFrame(f)})}

const fr=$("#frase"),G=window.gsap&&window.ScrollTrigger&&!calmo?window.gsap:null;let entrada;
function palavras(el){[...el.childNodes].forEach(n=>{if(n.nodeType==3){const f=document.createDocumentFragment();n.textContent.split(/(\s+)/).forEach(t=>{if(!t)return;if(!t.trim())return f.append(t);const s=document.createElement("span");s.className="w";s.textContent=t;f.append(s)});n.replaceWith(f)}else palavras(n)})}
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
 addEventListener("pointermove",e=>{mx=e.clientX;my=e.clientY;p.style.transform=`translate(${mx}px,${my}px)`;a.classList.toggle("ver",!!e.target.closest(".card"))});
 (function segue(){ax+=(mx-ax)*.18;ay+=(my-ay)*.18;a.style.transform=`translate(${ax}px,${ay}px)`;requestAnimationFrame(segue)})();
 $$("main .btn").forEach(b=>{b.onpointermove=e=>{const r=b.getBoundingClientRect();b.style.translate=`${(e.clientX-r.x-r.width/2)*.22}px ${(e.clientY-r.y-r.height/2)*.35}px`};b.onpointerleave=()=>b.style.translate=""})}

/* pausa o que está fora da tela */
const video=$(".hero video");if(calmo){video.removeAttribute("autoplay");video.pause()}
/* sem vídeo nem pôster, mostra o espaço reservado */
const semVideo=()=>{const t=new Image();t.onerror=()=>video.insertAdjacentHTML("afterend",'<p class="heroph">assets/hero.mp4 · 1920×1080<br>assets/hero-poster.jpg · 1920×1080</p>');t.src=video.poster};
video.querySelector("source").onerror=semVideo;if(video.networkState==3)semVideo()
const olho=new IntersectionObserver(l=>l.forEach(e=>{e.target.classList.toggle("fora",!e.isIntersecting);if(e.target.id=="inicio"&&!calmo)e.isIntersecting?video.play().catch(()=>{}):video.pause()}));
$$(".hero,.manifesto,.sec,.alunos,.fim").forEach(e=>olho.observe(e));

const L=$("#loader"),t0=performance.now(),dur=calmo?0:1300;
(function conta(t){const p=dur?Math.min((t-t0)/dur,1):1;$("#count").textContent=Math.round(p*100);$(".bar s").style.transform=`scaleX(${p})`;
 if(p<1)return requestAnimationFrame(conta);L.classList.add("sai");entrada&&entrada.play();setTimeout(()=>{L.remove();numeros()},850)})(t0);
sync();
})();
