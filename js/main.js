const WHATSAPP = '5519982214298'; // número da clínica, só dígitos, com 55 e DDD
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const calmo = matchMedia('(prefers-reduced-motion:reduce)').matches;
const zap = t => `https://wa.me/${WHATSAPP}?text=${encodeURIComponent(t)}`;

/* fachada: a luz acompanha o relógio */
const cena = $('#cena'), raiz = document.documentElement, retrato = matchMedia('(max-aspect-ratio:1/1)');
const guarda = {};
function foto(f) {
  const k = f + (retrato.matches ? '-m' : '-g');
  if (!guarda[k]) { const i = new Image(); i.alt = ''; i.src = `img/h/${k}.webp?v=10`; guarda[k] = i; }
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
ilumina();
setInterval(ilumina, 30000);
document.addEventListener('visibilitychange', () => document.hidden || ilumina());
retrato.addEventListener('change', ilumina);

/* menu e barra */
const nav = $('#nav'), barra = $('#barra'), menu = $('#menu'), mb = $('.menu-bt');
const abre = v => { menu.hidden = !v; mb.setAttribute('aria-expanded', v); mb.setAttribute('aria-label', v ? 'Fechar menu' : 'Abrir menu'); };
mb.addEventListener('click', () => abre(menu.hidden));
menu.addEventListener('click', e => e.target.closest('a') && abre(false));
addEventListener('keydown', e => e.key === 'Escape' && abre(false));
addEventListener('click', e => menu.hidden || nav.contains(e.target) || abre(false));
const rolo = () => {
  const passou = scrollY > innerHeight * .8, r = $('#marcar').getBoundingClientRect(), p = $('footer').getBoundingClientRect();
  nav.classList.toggle('on', scrollY > 8);
  barra.classList.toggle('on', passou && !(r.top < innerHeight * .8 && r.bottom > 0) && p.top > innerHeight);
};
addEventListener('scroll', rolo, { passive: true }); rolo();

/* serviços: lista aberta no computador; no celular abre num painel por cima, sem mexer na grade */
const folha = $('#folha');
if (raiz.classList.contains('painel')) {
  const fecha = () => { raiz.classList.remove('preso'); if (folha.open) folha.close(); };
  $$('.ver').forEach(b => b.addEventListener('click', () => {
    const s = b.closest('.s'), c = s.cloneNode(true), dentro = $('.folha-in');
    const lk = c.querySelector('.lk'); lk.className = 'bt cta g'; lk.textContent = lk.textContent.trim();
    c.querySelector('h3').id = 'folha-t';
    dentro.replaceChildren(c.querySelector('h3'), c.querySelector('.s-t>p'), c.querySelector('.mais'), lk);
    if (lk.dataset.serv) lk.addEventListener('click', () => { marca(lk); fecha(); });
    folha.className = 'folha ' + [...s.classList].find(x => x.startsWith('s-'));
    raiz.classList.add('preso'); folha.showModal(); folha.scrollTop = 0;
  }));
  $('.fecha').addEventListener('click', fecha);
  folha.addEventListener('click', e => e.target === folha && fecha());
  folha.addEventListener('close', fecha);
  matchMedia('(max-width:760px)').addEventListener('change', e => e.matches || fecha());
}
function marca(a) { const r = $(`[name=servico][value="${a.dataset.serv}"]`); if (r) r.checked = true; }
$$('[data-serv]').forEach(a => a.addEventListener('click', () => marca(a)));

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
['#zap', '#zap-d'].forEach(s => Object.assign($(s), { href: zap('Olá, MedCão 24h!'), target: '_blank', rel: 'noopener' }));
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
  const c = form.elements.data, velha = c.validity.rangeUnderflow || c.validity.badInput;
  c.parentElement.querySelector('.erro').hidden = !velha; c.setAttribute('aria-invalid', velha); if (velha) ruim ??= c;
  if (ruim) return ruim.focus();
  const data = d.data ? d.data.split('-').reverse().join('/') : 'a combinar';
  window.open(zap([`Olá, MedCão 24h! Sou *${d.nome.trim()}* e quero agendar um atendimento.`, `*Pet:* ${d.pet.trim()} (${d.especie})`, `*Atendimento:* ${d.servico}`,
    `*Quando:* ${data}, ${d.periodo.toLowerCase()}`, d.msg.trim() && `*Situação:* ${d.msg.trim()}`, '(pedido enviado pelo site)'].filter(Boolean).join('\n')), '_blank', 'noopener');
});
