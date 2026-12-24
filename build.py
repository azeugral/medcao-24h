# gera index.html:  python build.py
MAPS="https://www.google.com/maps/dir/?api=1&destination=MedC%C3%A3o24h+Rua+Dona+Margarida+162+Santa+B%C3%A1rbara+d%27Oeste"
def q(src,alt,w,h,cls='',cap='',zoom=False):
    img=f'<img src="img/{src}.webp" alt="{alt}" width="{w}" height="{h}">'
    inner=f'<span class="f">{img}</span>'
    if zoom: inner=f'<button type="button" class="zoom" data-src="img/{src}.webp" data-alt="{alt}">{inner}</button>'
    c=f'<figcaption>{cap}</figcaption>' if cap else ''
    return f'<figure class="q {cls}">{inner}{c}</figure>'
def layers(s):
    out=''
    for n in ['dia','noite','luz3','luz2','luz1']:
        out+=f'<picture><source media="(max-width:700px)" srcset="img/{n}-m.webp"><img class="l l-{n}" src="img/{n}.webp" alt="" fetchpriority="high"></picture>'
    return out
sinais=["Dificuldade para respirar","Convulsão ou desmaio","Atropelamento, queda ou briga","Suspeita de envenenamento","Barriga inchada e dura","Sangramento que não para","Sem conseguir urinar","Vômito ou diarreia com sangue"]
serv=[("Consultas","Avaliação clínica para o seu cão ou gato.","Consulta"),
("Exames","O diagnóstico começa aqui, para o tratamento ser o certo.","Exame"),
("Cirurgias","Procedimentos com acompanhamento antes, durante e depois.","Cirurgia"),
("Internação","Observação e cuidado para quem precisa ficar, de dia e de noite.","Outro"),
("Pronto atendimento 24h","Para o que não pode esperar o dia amanhecer.","Consulta"),
("Fisioterapia e reabilitação","Centro Fisio Care Pet dentro da clínica.","Fisioterapia")]
duv=[("Quando a MedCão 24h abre?","Os atendimentos começam em 4 de janeiro de 2027."),
("Funciona de madrugada?","Sim. A clínica terá pronto atendimento 24 horas."),
("Precisa agendar?","Consultas, exames e reabilitação podem ser pedidos pelo formulário desta página. Numa urgência depois da inauguração, venha direto."),
("Onde fica?","Rua Dona Margarida, 162, Centro de Santa Bárbara d’Oeste. Em frente ao DAE, na rua da Atlética Academia."),
("Tem fisioterapia para pets?","Sim, em parceria com a Fisio Care Pet: hidroterapia, laserterapia, magnetoterapia, eletroterapia e exercícios terapêuticos.")]
def radios(name,opts,sel=None):
    return ''.join(f'<label class="chip"><input type="radio" name="{name}" value="{o}"{" checked" if o==sel else ""}><span>{o}</span></label>' for o in opts)
html=f'''<!doctype html>
<html lang="pt-BR"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex">
<title>MedCão 24h · Clínica veterinária em Santa Bárbara d’Oeste</title>
<meta name="description" content="Clínica veterinária e pronto atendimento 24 horas na Rua Dona Margarida, 162, Centro. Consultas, exames, cirurgias, internação e fisioterapia.">
<meta property="og:title" content="MedCão 24h · O cuidado não tem hora">
<meta property="og:description" content="Clínica veterinária 24h em Santa Bárbara d’Oeste.">
<meta property="og:image" content="https://azeugral.github.io/medcao-24h/img/og.jpg">
<meta name="theme-color" content="#14060a">
<link rel="icon" href="img/favicon.png"><link rel="apple-touch-icon" href="img/apple.png">
<link rel="preload" href="fonts/m800.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/site.css">
</head><body>
<header class="nav" id="nav">
 <a class="marca" href="#topo" aria-label="Início"><img src="img/logo.webp" alt="MedCão 24h" width="50" height="50"></a>
 <nav><a href="#urgencia">Urgência</a><a href="#servicos">Serviços</a><a href="#fisio">Reabilitação</a><a href="#equipe">Equipe</a><a href="#onde">Onde fica</a></nav>
 <a class="bt p" href="#marcar">Agendar</a>
</header>
<main>
<section class="hero" id="topo">
 <div class="ceu" aria-hidden="true"><i class="c-dia"></i><i class="c-tarde"></i><i class="c-noite"></i><i class="estrelas"></i></div>
 <div class="h-txt">
  <h1>MedCão 24h</h1>
  <p class="mote">O amor por eles não tem hora.<br>Nosso cuidado também não.</p>
  <p class="status" id="status">Atendimentos a partir de 4 de janeiro de 2027</p>
  <div class="botoes"><a class="bt p" href="#marcar">Agendar</a><a class="bt" href="{MAPS}" target="_blank" rel="noopener">Como chegar</a></div>
 </div>
 <div class="predio" role="img" aria-label="Fachada da MedCão 24h, na Rua Dona Margarida, acendendo ao anoitecer"><div class="cena">{layers('')}</div></div>
 <div class="relogio"><output id="hora" for="horas">22:00</output><input type="range" id="horas" min="0" max="1439" step="5" value="1320" aria-label="Arraste para ver a clínica em cada hora do dia"></div>
</section>

<section id="urgencia" class="sec">
 <h2>Quando vir correndo</h2>
 <p class="lede">Se o seu pet apresentar um destes sinais, não espere passar.</p>
 <ul class="sinais">{''.join(f'<li>{s}</li>' for s in sinais)}</ul>
 <div class="aviso"><p id="aviso">A MedCão 24h abre em 4 de janeiro. Até lá, numa urgência, procure um hospital veterinário aberto agora.</p>
 <a class="bt p" id="aviso-bt" href="https://www.google.com/maps/search/hospital+veterin%C3%A1rio+24h+Santa+B%C3%A1rbara+d%27Oeste" data-depois="{MAPS}" target="_blank" rel="noopener">Ver quem está aberto</a></div>
</section>

<section id="servicos" class="sec">
 <h2>Tudo no mesmo endereço</h2>
 <div class="serv">{''.join(f'<article><h3>{t}</h3><p>{d}</p><a href="#marcar" data-serv="{v}">Agendar</a></article>' for t,d,v in serv)}</div>
</section>

<section id="fisio" class="sec">
 <h2>Cada movimento importa</h2>
 <p class="lede">A Fisio Care Pet, rede especializada em reabilitação animal, tem um centro dentro da MedCão 24h.</p>
 <div class="trio">{q('fisio1','Esteira aquática sendo preparada no centro de reabilitação',800,1000,zoom=True)}{q('fisio2','Profissional da Fisio Care Pet operando o equipamento de hidroterapia',800,1000,zoom=True)}{q('fisio3','Painel e estrutura da esteira aquática',800,1000,zoom=True)}</div>
 <ul class="terapias"><li>Hidroterapia</li><li>Laserterapia</li><li>Magnetoterapia</li><li>Eletroterapia</li><li>Exercícios terapêuticos</li></ul>
 <p class="nota">Para dores articulares, problemas de locomoção, pós-operatório e controle de peso, sempre com avaliação veterinária.</p>
</section>

<section id="equipe" class="sec">
 <h2>Quem vai cuidar do seu pet</h2>
 <div class="equipe">
  <article>{q('pabulo','Dr. Pabulo Mantovani, médico-veterinário',800,1000)}<h3>Dr. Pabulo Mantovani</h3><p class="cargo">Médico-veterinário</p><blockquote>“A MedCão nasceu do meu trabalho e da vontade de oferecer um atendimento veterinário cada vez mais completo aos nossos pacientes.”</blockquote></article>
  <article>{q('julia','Dra. Júlia Nocete com um cachorro no colo',800,1000)}<h3>Dra. Júlia Nocete</h3><p class="cargo">Médica-veterinária · CRMV-SP 52.854</p><p class="bio">Formada pela UniFAJ em 2020, com experiência em clínica geral de cães e gatos.</p></article>
 </div>
</section>

<section id="obra" class="sec">
 <h2>Construída para atender a qualquer hora</h2>
 <p class="lede">Do tijolo à fachada, na Rua Dona Margarida.</p>
 <div class="obra">{''.join(q(f'obra{i}',a,1000,800,zoom=True) for i,a in [(4,'Alvenaria das salas em construção'),(3,'Estrutura do segundo andar'),(2,'Prédio fechado, antes da pintura'),(5,'Fachada pintada, com a sinalização de pronto atendimento')])}</div>
</section>

<section id="vozes" class="sec">
 <h2>Quem já confia no Dr. Pabulo</h2>
 <div class="vozes"><blockquote>Clínica excelente, veterinário Pabulo um grande profissional, super recomendo</blockquote><blockquote>Ótimos profissionais, e um ambiente aconchegante</blockquote><blockquote>Dr Pabulo e Dra Viviani sempre cuidaram das minhas crianças com amor.</blockquote></div>
 <p class="nota">Avaliações no Google da MedCão Saúde Animal, a clínica atual do Dr. Pabulo.</p>
</section>

<section id="marcar" class="sec">
 <h2>Agende o atendimento</h2>
 <ol class="passos"><li><b>Preencha</b><span>Conte quem é o pet e o que ele precisa.</span></li><li><b>Envie</b><span>A mensagem segue pronta para a clínica.</span></li><li><b>Confirme</b><span>A equipe responde com o horário.</span></li><li><b>Venha</b><span>Traga carteirinha e exames, se tiver.</span></li></ol>
 <form id="form" novalidate>
  <div class="duas"><label>Seu nome<input name="nome" autocomplete="name" required><small class="erro" hidden>Escreva seu nome.</small></label>
  <label>Nome do pet<input name="pet" required><small class="erro" hidden>Escreva o nome do pet.</small></label></div>
  <fieldset><legend>Quem é o paciente</legend>{radios('especie',['Cachorro','Gato','Outro'],'Cachorro')}</fieldset>
  <fieldset><legend>Do que precisa</legend>{radios('servico',['Consulta','Exame','Cirurgia','Fisioterapia','Outro'],'Consulta')}</fieldset>
  <div class="duas"><label>Data desejada<input type="date" name="data" min="2027-01-04"></label>
  <label>Período<select name="periodo"><option>Manhã</option><option>Tarde</option><option>Noite</option><option>Madrugada</option></select></label></div>
  <label>O que está acontecendo<textarea name="msg" rows="4"></textarea></label>
  <button class="bt p" type="submit" id="enviar">Enviar pedido</button>
  <p class="retorno" id="retorno" role="status" hidden></p>
  <textarea id="copia" readonly hidden rows="8" aria-label="Mensagem para copiar"></textarea>
 </form>
</section>

<section id="onde" class="sec">
 <h2>Rua Dona Margarida, 162</h2>
 <p class="lede">Centro de Santa Bárbara d’Oeste. Em frente ao DAE, na rua da Atlética Academia.</p>
 <div class="mapa"><iframe title="Mapa até a MedCão 24h" src="https://www.google.com/maps?q=-22.7510122,-47.4115085&z=17&output=embed" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
 <div class="botoes"><a class="bt p" href="{MAPS}" target="_blank" rel="noopener">Traçar rota</a><button class="bt" type="button" id="ics">Salvar a inauguração na agenda</button></div>
</section>

<section id="duvidas" class="sec">
 <h2>Perguntas frequentes</h2>
 <div class="faq">{''.join(f'<details><summary>{a}</summary><p>{b}</p></details>' for a,b in duv)}</div>
</section>
</main>
<footer>
 <img src="img/logo.webp" alt="MedCão 24h" width="120" height="120">
 <p>Rua Dona Margarida, 162 · Centro · Santa Bárbara d’Oeste, SP</p>
 <p><a href="https://www.instagram.com/medcao24h/" target="_blank" rel="noopener">Instagram</a><a href="https://www.facebook.com/profile.php?id=61594387195398" target="_blank" rel="noopener">Facebook</a></p>
 <p class="assina">Prévia de apresentação. Ainda não é o site oficial da clínica.</p>
 <p class="assina">Site por <a href="https://lrgz.com.br">L R G Z</a></p>
</footer>
<div class="barra" id="barra"><a class="bt p" href="#marcar">Agendar</a><a class="bt" href="{MAPS}" target="_blank" rel="noopener">Como chegar</a></div>
<dialog id="luz"><img alt=""><button type="button" class="bt">Fechar</button></dialog>
<script src="js/main.js"></script>
</body></html>'''
open('index.html','w',encoding='utf-8').write(html)
