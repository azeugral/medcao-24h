// WhatsApp da clínica (só números, com 55 e DDD). Vazio = copia a mensagem e abre o Direct.
const WHATSAPP = '';
const DIRECT = 'https://www.instagram.com/m/medcao24h/';
const ABRE = new Date('2027-01-04T00:00:00-03:00');
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const calmo = matchMedia('(prefers-reduced-motion:reduce)').matches;

/* céu e luzes conforme a hora */
const rampa = (x, a, b) => Math.min(1, Math.max(0, (x - a) / (b - a)));
const op = (sel, v) => $$(sel).forEach(e => e.style.opacity = v.toFixed(3));
const horas = $('#horas'), hora = $('#hora');
function pinta(min) {
  const h = min / 60;
  const noite = h < 12 ? 1 - rampa(h, 5, 7) : rampa(h, 17.6, 19.6);
  const tarde = h < 12 ? rampa(h, 4.8, 5.8) * (1 - rampa(h, 6.4, 8)) : rampa(h, 16.2, 17.8) * (1 - rampa(h, 18.6, 20.2));
  op('.c-noite', noite); op('.c-tarde', tarde); op('.estrelas', noite);
  op('.l-noite', noite);
  const luz = (liga, desliga) => h < 12 ? (h < desliga ? 1 : 0) : rampa(h, liga, liga + .25);
  op('.l-luz1', luz(18, 7)); op('.l-luz2', luz(18.8, 6.4)); op('.l-luz3', luz(19.5, 5.8));
  horas.value = min;
  hora.textContent = String(Math.floor(h) % 24).padStart(2, '0') + ':' + String(Math.round(min % 60)).padStart(2, '0');
}
let anima = 0;
horas.addEventListener('input', () => { cancelAnimationFrame(anima); pinta(+horas.value); });
if (calmo) pinta(1320);
else {
  const de = 14 * 60, ate = 22 * 60; pinta(de);
  addEventListener('load', () => {
    let t0;
    const passo = t => {
      t0 ??= t; const k = Math.min(1, (t - t0) / 3200);
      pinta(Math.round(de + (ate - de) * (k < .5 ? 2 * k * k : 1 - (-2 * k + 2) ** 2 / 2)));
      if (k < 1) anima = requestAnimationFrame(passo);
    };
    anima = requestAnimationFrame(passo);
  });
}

/* antes e depois da inauguração */
const agora = new Date(), dias = Math.ceil((ABRE - agora) / 864e5);
if (dias <= 0) {
  $('#status').textContent = 'Pronto atendimento 24 horas';
  $('#aviso').textContent = 'Venha direto: Rua Dona Margarida, 162, Centro. Pronto atendimento 24 horas.';
  const b = $('#aviso-bt'); b.textContent = 'Traçar rota'; b.href = b.dataset.depois;
  $('#ics').hidden = true;
} else $('#status').textContent = `Abrimos em 4 de janeiro, ${dias === 1 ? 'falta 1 dia' : `faltam ${dias} dias`}`;
const campoData = $('[name=data]');
if (dias <= 0) campoData.min = new Date(agora - agora.getTimezoneOffset() * 6e4).toISOString().slice(0, 10);

/* menu e barra */
const nav = $('#nav'), barra = $('#barra'), marcar = $('#marcar');
function rolo() {
  const passou = scrollY > $('.hero').offsetHeight * .6;
  nav.classList.toggle('on', passou);
  const r = marcar.getBoundingClientRect();
  barra.classList.toggle('on', passou && !(r.top < innerHeight * .6 && r.bottom > innerHeight * .4));
}
addEventListener('scroll', rolo, { passive: true }); rolo();
$$('[data-serv]').forEach(a => a.addEventListener('click', () => {
  const r = $(`[name=servico][value="${a.dataset.serv}"]`); if (r) r.checked = true;
}));

/* fotos ampliadas */
const dlg = $('#luz');
$$('.zoom').forEach(b => b.addEventListener('click', () => {
  const i = dlg.querySelector('img'); i.src = b.dataset.src; i.alt = b.dataset.alt; dlg.showModal();
}));
dlg.addEventListener('click', e => { if (e.target.tagName !== 'IMG') dlg.close(); });

/* pedido de agendamento */
const form = $('#form');
form.addEventListener('submit', async e => {
  e.preventDefault();
  const d = Object.fromEntries(new FormData(form));
  let ruim;
  ['nome', 'pet'].forEach(n => {
    const c = form.elements[n], vazio = !c.value.trim();
    c.parentElement.querySelector('.erro').hidden = !vazio; c.setAttribute('aria-invalid', vazio);
    if (vazio) ruim ??= c;
  });
  if (ruim) return ruim.focus();
  const data = d.data ? d.data.split('-').reverse().join('/') : 'a combinar';
  const texto = [`Olá, MedCão 24h! Sou *${d.nome.trim()}* e quero agendar um atendimento.`,
    `*Pet:* ${d.pet.trim()} (${d.especie})`, `*Atendimento:* ${d.servico}`,
    `*Quando:* ${data}, ${d.periodo.toLowerCase()}`, d.msg.trim() && `*Situação:* ${d.msg.trim()}`,
    '(pedido enviado pelo site)'].filter(Boolean).join('\n');
  const ret = $('#retorno'), copia = $('#copia');
  if (WHATSAPP) return void window.open(`https://wa.me/${WHATSAPP}?text=${encodeURIComponent(texto)}`, '_blank', 'noopener');
  const limpo = texto.replace(/\*/g, '');
  const copiou = navigator.clipboard?.writeText(limpo).then(() => true, () => false) ?? Promise.resolve(false);
  window.open(DIRECT, '_blank', 'noopener');
  const ok = await copiou;
  ret.hidden = false; copia.hidden = ok; copia.value = limpo;
  ret.textContent = ok ? 'Mensagem copiada. No Direct da MedCão, é só colar e enviar.' : 'Copie a mensagem abaixo e cole no Direct da MedCão.';
});

/* inauguração na agenda */
$('#ics').addEventListener('click', () => {
  const ics = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//LRGZ//MedCao//PT', 'BEGIN:VEVENT', 'UID:inauguracao@medcao24h', 'DTSTAMP:20261224T000000Z',
    'DTSTART;VALUE=DATE:20270104', 'DTEND;VALUE=DATE:20270105', 'SUMMARY:MedCão 24h começa a atender',
    'LOCATION:Rua Dona Margarida\\, 162\\, Centro\\, Santa Bárbara d’Oeste', 'END:VEVENT', 'END:VCALENDAR'].join('\r\n');
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([ics], { type: 'text/calendar' })); a.download = 'medcao-24h.ics'; a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 2000);
});
