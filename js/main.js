const WHATSAPP = '5519982214298'; // número da clínica, só dígitos, com 55 e DDD
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const calmo = matchMedia('(prefers-reduced-motion:reduce)').matches;
const zap = t => `https://wa.me/${WHATSAPP}?text=${encodeURIComponent(t)}`;

/* fachada: a câmera chega uma vez, depois a luz acompanha o relógio */
const cena = $('#cena'), raiz = document.documentElement, retrato = matchMedia('(max-aspect-ratio:1/1)');
const guarda = {};
function foto(f) {
  const k = f + (retrato.matches ? '-m' : '-g');
  if (!guarda[k]) { const i = new Image(); i.alt = ''; i.src = `img/h/${k}.webp`; guarda[k] = i; }
  return guarda[k];
}
const pronta = i => i.decode().catch(() => {});
let vez = 0;
async function ilumina() {
  const d = HORA.agora(), f = HORA.fase(d), v = ++vez;
  $('#relogio').textContent = `São ${String(d.getHours()).padStart(2, '0')}:${String(d.getMinutes()).padStart(2, '0')} e a equipe está de plantão`;
  const pares = f.k < .04 ? [f.a] : f.k > .96 ? [f.b] : [f.a, f.b], im = pares.map(foto);
  await Promise.all(im.map(pronta));
  if (v !== vez) return;
  raiz.dataset.fase = f.forte;
  im.forEach((i, n) => { i.style.opacity = n ? f.k : 1; i.style.zIndex = n; });
  cena.querySelectorAll('img').forEach(i => im.includes(i) || i.remove());
  im.forEach(i => i.isConnected || cena.prepend(i));
  cena.classList.add('on');
}
function chega() {
  const fim = () => { ilumina(); };
  if (calmo || navigator.connection?.saveData) return fim();
  const f = HORA.fase(HORA.agora()).forte, v = document.createElement('video');
  v.muted = v.playsInline = true; v.preload = 'auto'; v.setAttribute('muted', ''); v.setAttribute('playsinline', '');
  v.src = `video/${f}-${retrato.matches ? 'm' : 'g'}.mp4`; v.className = 'chega';
  let feito = false;
  const some = async () => { if (feito) return; feito = true; await ilumina(); v.classList.add('fim'); setTimeout(() => v.remove(), 700); };
  const espera = setTimeout(some, 1600);
  v.addEventListener('playing', () => { clearTimeout(espera); if (!feito) cena.classList.add('on'); }, { once: true });
  v.addEventListener('ended', some); v.addEventListener('error', some);
  cena.append(v); v.play().catch(some); ilumina.cedo = foto(f);
}
chega();
setInterval(ilumina, 30000);
document.addEventListener('visibilitychange', () => document.hidden || ilumina());
retrato.addEventListener('change', ilumina);

/* menu e barra */
const nav = $('#nav'), barra = $('#barra'), menu = $('#menu'), mb = $('.menu-bt');
const abre = v => { menu.hidden = !v; mb.setAttribute('aria-expanded', v); mb.setAttribute('aria-label', v ? 'Fechar menu' : 'Abrir menu'); };
mb.addEventListener('click', () => abre(menu.hidden));
menu.addEventListener('click', e => e.target.closest('a') && abre(false));
addEventListener('keydown', e => e.key === 'Escape' && abre(false));
const rolo = () => {
  const passou = scrollY > innerHeight * .8, r = $('#marcar').getBoundingClientRect(), p = $('footer').getBoundingClientRect();
  nav.classList.toggle('on', scrollY > 8);
  barra.classList.toggle('on', passou && !(r.top < innerHeight * .8 && r.bottom > 0) && p.top > innerHeight);
};
addEventListener('scroll', rolo, { passive: true }); rolo();

/* serviços: abertos no computador, recolhidos no celular */
if (matchMedia('(max-width:760px)').matches) $$('.mais').forEach(d => d.open = false);
$$('[data-serv]').forEach(a => a.addEventListener('click', () => { const r = $(`[name=servico][value="${a.dataset.serv}"]`); if (r) r.checked = true; }));

/* entradas */
if ('IntersectionObserver' in window && !calmo) {
  raiz.classList.add('anima');
  const o = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('visto'); o.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' });
  const ve = (e, i) => { e.classList.add('entra'); e.style.setProperty('--i', i); o.observe(e); };
  $$('main h2').forEach(h => {
    h.innerHTML = h.textContent.trim().split(/\s+/).map((p, i) => `<span class="pl" style="--i:${i}">${p}</span>`).join(' ');
    o.observe(h);
  });
  ['.cab p', '.serv .s', '.sinais li', '.ter>div', '.ind li', '.equipe article', '.vozes>*', '.passos li', '#form', '.onde-t>:not(h2)', '.faq details', '.sec .wrap>.bts', '.fatos li'].forEach(q => {
    const l = $$(q), por = q === '.serv .s' ? 2 : 6;
    l.forEach(e => ve(e, [...e.parentElement.children].filter(x => l.includes(x)).indexOf(e) % por));
  });
  $$('.foto').forEach((e, i) => { e.style.setProperty('--i', i % 2); o.observe(e); });
}

/* contato */
$('#zap').href = zap('Olá, MedCão 24h!'); $('#zap').target = '_blank'; $('#zap').rel = 'noopener';
Object.assign($('#zap-u'), { href: zap('Olá, MedCão 24h! Estou levando meu pet para o pronto atendimento agora.'), target: '_blank', rel: 'noopener' });
const form = $('#form'), hoje = new Date();
form.elements.data.min = new Date(hoje - hoje.getTimezoneOffset() * 6e4).toISOString().slice(0, 10);
form.addEventListener('submit', e => {
  e.preventDefault();
  const d = Object.fromEntries(new FormData(form)); let ruim;
  ['nome', 'pet'].forEach(n => {
    const c = form.elements[n], vazio = !c.value.trim();
    c.parentElement.querySelector('.erro').hidden = !vazio; c.setAttribute('aria-invalid', vazio); if (vazio) ruim ??= c;
  });
  if (ruim) return ruim.focus();
  const data = d.data ? d.data.split('-').reverse().join('/') : 'a combinar';
  window.open(zap([`Olá, MedCão 24h! Sou *${d.nome.trim()}* e quero agendar um atendimento.`, `*Pet:* ${d.pet.trim()} (${d.especie})`, `*Atendimento:* ${d.servico}`,
    `*Quando:* ${data}, ${d.periodo.toLowerCase()}`, d.msg.trim() && `*Situação:* ${d.msg.trim()}`, '(pedido enviado pelo site)'].filter(Boolean).join('\n')), '_blank', 'noopener');
});
