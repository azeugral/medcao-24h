/* Hora do dia: usa o relógio do visitante e o nascer/pôr do sol de Santa Bárbara d'Oeste na data de hoje.
   Para conferir um horário específico: ?h=19:10 */
/* o painel de detalhes só entra onde o navegador tem <dialog>; sem ele, a lista fica aberta no cartão */
if (window.HTMLDialogElement && HTMLDialogElement.prototype.showModal) document.documentElement.classList.add('painel');
window.HORA = (() => {
  const q = new URLSearchParams(location.search).get('h');
  const agora = () => {
    const d = new Date();
    if (q && /^\d{1,2}(:\d{2})?$/.test(q)) { const [h, m = 0] = q.split(':').map(Number); d.setHours(h, m); }
    return d;
  };
  const sol = d => {
    const n = Math.floor((d - new Date(d.getFullYear(), 0, 0)) / 864e5), r = Math.PI / 180, b = 2 * Math.PI * (n - 81) / 364;
    const dec = 23.45 * r * Math.sin(b), eq = 9.87 * Math.sin(2 * b) - 7.53 * Math.cos(b) - 1.5 * Math.sin(b);
    const meio = 720 + (47.41 - 45) * 4 - eq;
    const w = Math.acos((Math.sin(-.833 * r) - Math.sin(-22.75 * r) * Math.sin(dec)) / (Math.cos(-22.75 * r) * Math.cos(dec))) / r * 4;
    return { nasce: meio - w, meio, poe: meio + w };
  };
  /* devolve a fase de base, a próxima e quanto da próxima já aparece */
  const fase = d => {
    const { nasce, meio, poe } = sol(d), t = d.getHours() * 60 + d.getMinutes();
    const A = [[0, 'noite'], [nasce - 50, 'noite'], [nasce + 8, 'amanhecer'], [nasce + 100, 'manha'], [meio - 40, 'manha'], [meio + 50, 'tarde'],
      [poe - 120, 'tarde'], [poe - 30, 'dourada'], [poe + 16, 'crepusculo'], [poe + 58, 'noite'], [1441, 'noite']];
    const i = A.findIndex((a, k) => t >= a[0] && t < A[k + 1][0]);
    const [t0, a] = A[i], [t1, b] = A[i + 1], k = a === b ? 0 : (t - t0) / (t1 - t0);
    return { a, b, k: Math.round(k * 100) / 100, forte: k < .5 ? a : b };
  };
  const f = fase(agora()), em = matchMedia('(max-aspect-ratio:1/1)').matches ? 'm' : 'g';
  document.documentElement.dataset.fase = f.forte;
  const l = document.createElement('link'); l.rel = 'preload'; l.as = 'image'; l.href = `img/h/${f.forte}-${em}.webp?v=10`; l.fetchPriority = 'high'; document.head.append(l);
  return { agora, fase };
})();
