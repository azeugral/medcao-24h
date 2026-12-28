# gera index.html:  python build.py
MAPS="https://www.google.com/maps/dir/?api=1&destination=MedC%C3%A3o24h+Rua+Dona+Margarida+162+Santa+B%C3%A1rbara+d%27Oeste"
SERV=[
("consulta","Consultas","Consulta","p","A avaliação de rotina e o primeiro passo quando algo muda em casa.",
 ["Avaliação clínica de cães e gatos","Filhotes, adultos e idosos","Orientação de alimentação e rotina","Retorno para acompanhar o tratamento"],
 "Traga a carteirinha, exames antigos e os remédios em uso."),
("exame","Exames","Exame","m","Quando olhar e apalpar não basta, o exame mostra a causa.",
 ["Pedido conforme a suspeita clínica","Avaliação antes de cirurgias","Acompanhamento de doenças crônicas","Resultado explicado pelo veterinário"],
 "Siga o jejum que a equipe orientar."),
("cirurgia","Cirurgias","Cirurgia","c","Do preparo à recuperação, com a mesma equipe por perto.",
 ["Avaliação e exames antes do procedimento","Anestesia planejada para cada paciente","Observação no pós-operatório","Orientação para os cuidados em casa"],
 "Traga exames recentes e siga o jejum que a equipe orientar."),
("internacao","Internação","Internação","v","Para quem precisa de medicação ou observação sem intervalo.",
 ["Cuidado de dia, de noite e de madrugada","Medicação e alimentação no horário certo","Reavaliação ao longo da internação","Passagem para a reabilitação, se precisar"],
 "Traga os remédios em uso e a comida de costume."),
("pronto","Pronto atendimento 24h","Pronto atendimento","l","Para o que não pode esperar o dia amanhecer.",
 ["Sem hora marcada, todos os dias","Primeira avaliação na chegada","Internação e cirurgia no mesmo prédio","Entrada coberta, na esquina"],
 "Venha direto, só com o seu pet."),
("fisio","Fisioterapia e reabilitação","Fisioterapia","s","O centro da Fisio Care Pet funciona dentro da clínica.",
 ["Hidroterapia em esteira aquática","Laser, magneto e eletroterapia","Exercícios terapêuticos","Plano feito a partir de avaliação veterinária"],
 "Traga laudos, exames de imagem e a receita, se tiver."),
]
SINAIS=["Dificuldade para respirar","Convulsão ou desmaio","Atropelamento, queda ou briga","Suspeita de envenenamento","Barriga inchada e dura","Sangramento que não para","Sem conseguir urinar","Vômito ou diarreia com sangue"]
TER=[("Hidroterapia","Caminhada na esteira aquática. A água sustenta o peso e poupa as articulações."),
("Laserterapia","Luz aplicada sobre a região dolorida, para aliviar dor e inflamação."),
("Magnetoterapia","Campo magnético aplicado com o pet deitado e em repouso."),
("Eletroterapia","Estímulos leves para trabalhar músculos enfraquecidos."),
("Exercícios terapêuticos","Movimentos guiados para recuperar força, equilíbrio e confiança.")]
IND=["Pós-operatório","Dores articulares","Doenças neurológicas","Pets idosos","Controle de peso","Fortalecimento"]
DUV=[("A clínica funciona de madrugada?","Sim. O pronto atendimento é 24 horas, todos os dias, inclusive fins de semana e feriados."),
("Preciso agendar?","Consultas, exames, cirurgias e reabilitação são agendados. No pronto atendimento é só chegar."),
("Vocês atendem gatos?","Sim, cães e gatos."),
("Onde fica?","Rua Dona Margarida, 162, Centro de Santa Bárbara d’Oeste. Em frente ao DAE, na rua da Atlética Academia."),
("Como funciona a fisioterapia?","O centro da Fisio Care Pet fica dentro da clínica. O tratamento começa por uma avaliação, que define as terapias e a frequência."),
("O que levar na primeira consulta?","Carteirinha de vacinação, exames anteriores e o nome dos remédios que o pet já toma.")]
def radios(name,opts,sel=None):
    return ''.join(f'<label class="chip"><input type="radio" name="{name}" value="{o}"{" checked" if o==sel else ""}><span>{o}</span></label>' for o in opts)
def li(x):return ''.join(f'<li>{i}</li>' for i in x)
cards=''.join(f'''<article class="s s-{c}" id="s-{k}"><div class="s-i"><img src="img/s-{k}.webp" alt="" width="900" height="900" loading="lazy" decoding="async"></div>
<div class="s-t"><h3>{t}</h3><p>{d}</p><button class="ver" type="button" aria-haspopup="dialog" aria-label="Detalhes: {t}">Detalhes</button><div class="mais"><ul>{li(l)}</ul><p class="traga"><b>No dia</b> {tr}</p></div>
{'<a class="lk" href="'+MAPS+'" target="_blank" rel="noopener">Traçar rota</a>' if k=='pronto' else f'<a class="lk" href="#marcar" data-serv="{v}">Agendar<span> {t.split(" e ")[0].lower()}</span></a>'}</div></article>''' for k,t,v,c,d,l,tr in SERV)
html=f'''<!doctype html>
<html lang="pt-BR"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex">
<title>MedCão 24h · Clínica veterinária em Santa Bárbara d’Oeste</title>
<meta name="description" content="Clínica veterinária com pronto atendimento 24 horas no Centro de Santa Bárbara d’Oeste. Consultas, exames, cirurgias, internação e fisioterapia.">
<meta property="og:title" content="MedCão 24h · O amor por eles não tem hora">
<meta property="og:description" content="Clínica veterinária com pronto atendimento 24 horas em Santa Bárbara d’Oeste.">
<meta property="og:image" content="https://azeugral.github.io/medcao-24h/img/og.jpg">
<meta name="theme-color" content="#fff8ee">
<link rel="icon" href="img/favicon.png"><link rel="apple-touch-icon" href="img/apple.png">
<link rel="preload" href="fonts/m800.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/site.css?v=11">
<script src="js/hora.js?v=11"></script>
</head><body>
<a class="pular" href="#servicos">Ir para o conteúdo</a>
<header class="nav" id="nav"><div class="wrap nav-in">
 <a class="marca" href="#topo" aria-label="MedCão 24h, início"><img src="img/logo.webp" alt="" width="52" height="52"></a>
 <nav class="links" aria-label="Principal"><a href="#servicos">Serviços</a><a href="#fisio">Reabilitação</a><a href="#equipe">Equipe</a><a href="#onde">Onde fica</a><a href="#duvidas">Dúvidas</a></nav>
 <a class="bt cta" href="#marcar">Agendar</a>
 <button class="menu-bt" type="button" aria-label="Abrir menu" aria-expanded="false" aria-controls="menu"><i></i><i></i></button></div>
 <nav class="menu" id="menu" hidden aria-label="Menu"><a href="#servicos">Serviços</a><a href="#fisio">Reabilitação</a><a href="#equipe">Equipe</a><a href="#onde">Onde fica</a><a href="#duvidas">Dúvidas</a></nav>
</header>
<main>
<section class="hero" id="topo">
 <div class="h-txt wrap">
  <h1>O amor por eles não tem hora</h1>
  <p>Nosso cuidado também não. Clínica veterinária com pronto atendimento 24 horas no Centro de Santa Bárbara d’Oeste.</p>
  <div class="bts"><a class="bt cta" href="#marcar">Agendar atendimento</a><a class="bt claro" href="{MAPS}" target="_blank" rel="noopener">Como chegar</a></div>
 </div>
 <div class="palco" role="img" aria-label="Fachada da MedCão 24h na Rua Dona Margarida, com a luz deste momento do dia"><div class="cena" id="cena"></div></div>
 <noscript><style>.palco{{background:url(img/h/tarde-g.webp) 50% 100%/cover}}</style></noscript>
</section>

<section class="fatos"><ul class="wrap">
 <li><b>Aberto agora</b><span id="relogio">24 horas, todos os dias</span></li>
 <li><b>Tudo no mesmo prédio</b><span>Consultas, exames, cirurgias e internação</span></li>
 <li><b>Reabilitação própria</b><span>Centro Fisio Care Pet dentro da clínica</span></li>
 <li><b>No Centro</b><span>Em frente ao DAE, na rua da Atlética</span></li>
</ul></section>

<section class="sec" id="servicos"><div class="wrap">
 <div class="cab"><h2>Da consulta de rotina à madrugada difícil</h2><p>Seis frentes de atendimento para cães e gatos. Veja o que cada uma cobre e o que trazer no dia.</p></div>
 <div class="serv">{cards}</div>
</div></section>

<section class="sec coral" id="urgencia"><div class="wrap">
 <div class="cab"><h2>Nestes casos, venha direto</h2><p>São sinais que não esperam horário marcado. Coloque o pet no carro e siga para a Rua Dona Margarida, 162.</p></div>
 <ul class="sinais">{li(SINAIS)}</ul>
 <div class="bts"><a class="bt cta g" href="{MAPS}" target="_blank" rel="noopener">Traçar rota</a><a class="bt linha g" id="zap-u" href="#marcar">Avisar que estou indo</a></div>
</div></section>

<section class="sec ceu" id="fisio"><div class="wrap">
 <div class="cab"><h2>Voltar a andar, correr e brincar</h2><p>A Fisio Care Pet, rede especializada em reabilitação animal, tem um centro completo dentro da MedCão 24h.</p></div>
 <div class="duo">
  <div class="fotos"><div class="foto"><img src="img/fisio2.webp" alt="Profissional da Fisio Care Pet operando o equipamento de hidroterapia" width="800" height="1000" loading="lazy" decoding="async"></div><div class="foto"><img src="img/fisio1.webp" alt="Esteira aquática do centro de reabilitação" width="800" height="1000" loading="lazy" decoding="async"></div></div>
  <dl class="ter">{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in TER)}</dl>
 </div>
 <ul class="ind" aria-label="Indicações">{li(IND)}</ul>
 <div class="bts"><a class="bt cta g" href="#marcar" data-serv="Fisioterapia">Agendar avaliação</a></div>
</div></section>

<section class="sec" id="equipe"><div class="wrap">
 <div class="cab"><h2>Quem vai cuidar do seu pet</h2><p>Dois veterinários que você vai conhecer pelo nome.</p></div>
 <div class="equipe">
  <article><div class="ret foto"><img src="img/pabulo.webp" alt="Dr. Pabulo Mantovani, de jaleco branco e braços cruzados" width="1200" height="1380" loading="lazy" decoding="async"></div><h3>Dr. Pabulo Mantovani</h3><p class="cargo">Médico-veterinário, <span class="junto">CRMV-SP 30.240</span></p><p>“A MedCão nasceu do meu trabalho e da vontade de oferecer um atendimento veterinário cada vez mais completo aos nossos pacientes.”</p></article>
  <article><div class="ret foto"><img src="img/julia.webp" alt="Dra. Júlia Nocete sorrindo com um cachorro no colo" width="1200" height="1380" loading="lazy" decoding="async"></div><h3>Dra. Júlia Nocete</h3><p class="cargo">Médica-veterinária, <span class="junto">CRMV-SP 52.854</span></p><p>Formada pela UniFAJ em 2020, com experiência em clínica geral de cães e gatos.</p></article>
 </div>
 <div class="vozes"><h3>Quem já é paciente do Dr. Pabulo</h3><blockquote>Clínica excelente, veterinário Pabulo um grande profissional, super recomendo</blockquote><blockquote>Ótimos profissionais, e um ambiente aconchegante</blockquote><blockquote>Dr Pabulo e Dra Viviani sempre cuidaram das minhas crianças com amor.</blockquote><p>Avaliações no Google da MedCão Saúde Animal.</p></div>
</div></section>

<section class="sec pessego" id="marcar"><div class="wrap duo2">
 <div class="agenda-t"><h2>Agende o atendimento</h2>
 <ol class="passos"><li><b>Conte sobre o pet</b><span>Quem é o paciente e do que ele precisa.</span></li><li><b>Envie pelo WhatsApp</b><span>A mensagem já sai pronta, é só tocar em enviar.</span></li><li><b>Receba o horário</b><span>A equipe confirma na mesma conversa.</span></li></ol></div>
 <form id="form" novalidate>
  <div class="duas"><label>Seu nome<input name="nome" autocomplete="name" required><small class="erro" hidden>Escreva seu nome.</small></label>
  <label>Nome do pet<input name="pet" autocomplete="off" required><small class="erro" hidden>Escreva o nome do pet.</small></label></div>
  <fieldset><legend>Quem é o paciente</legend><div class="chips tres">{radios('especie',['Cachorro','Gato','Outro'],'Cachorro')}</div></fieldset>
  <fieldset><legend>Do que precisa</legend><div class="chips">{radios('servico',['Consulta','Exame','Cirurgia','Internação','Fisioterapia','Outro'],'Consulta')}</div></fieldset>
  <div class="duas"><label>Data desejada<input type="date" name="data"><small class="erro" hidden>Escolha de hoje em diante.</small></label>
  <label>Período<select name="periodo"><option>Manhã</option><option>Tarde</option><option>Noite</option><option>Madrugada</option></select></label></div>
  <label>O que está acontecendo<textarea name="msg" rows="3"></textarea></label>
  <button class="bt cta g" type="submit" id="enviar">Enviar pelo WhatsApp</button>
 </form>
</div></section>

<section class="onde" id="onde">
 <div class="onde-t"><h2>Rua Dona Margarida, 162</h2><p><span class="linha-e">Centro, Santa Bárbara d’Oeste, SP</span><span class="linha-e">Em frente ao DAE, na rua da Atlética Academia</span></p>
 <dl><div><dt>Funcionamento</dt><dd>24 horas, todos os dias</dd></div><div><dt>WhatsApp</dt><dd><a id="zap" href="#marcar">(19) 98221-4298</a></dd></div></dl>
 <div class="bts"><a class="bt cta g" href="{MAPS}" target="_blank" rel="noopener">Traçar rota</a></div></div>
 <iframe loading="lazy" title="Mapa até a MedCão 24h" src="https://www.google.com/maps?q=-22.7510122,-47.4115085&z=17&output=embed" referrerpolicy="no-referrer-when-downgrade"></iframe>
</section>

<section class="sec" id="duvidas"><div class="wrap">
 <div class="cab"><h2>Dúvidas comuns</h2><p>Não achou a sua? <a id="zap-d" href="#marcar">Mande uma mensagem no WhatsApp</a>.</p></div>
 <div class="faq">{''.join(f'<details><summary>{a}</summary><p>{b}</p></details>' for a,b in DUV)}</div>
</div></section>
</main>
<footer><div class="wrap">
 <img src="img/logo.webp" alt="MedCão 24h" width="110" height="110">
 <p>Rua Dona Margarida, 162, Centro<br>Santa Bárbara d’Oeste, SP</p>
 <p class="redes"><a href="https://www.instagram.com/medcao24h/" target="_blank" rel="noopener">Instagram</a><a href="https://www.facebook.com/profile.php?id=61594387195398" target="_blank" rel="noopener">Facebook</a></p>
 <p class="assina">Prévia de apresentação. Ainda não é o site oficial da clínica.<br>Site por <a href="https://lrgz.com.br">L R G Z</a></p>
</div></footer>
<div class="barra" id="barra"><a class="bt cta" href="#marcar">Agendar</a><a class="bt claro" href="{MAPS}" target="_blank" rel="noopener">Como chegar</a></div>
<dialog class="folha" id="folha" aria-labelledby="folha-t"><button class="fecha" type="button" aria-label="Fechar detalhes"></button><div class="folha-in"></div></dialog>
<script src="js/main.js?v=11"></script>
</body></html>'''
open('index.html','w',encoding='utf-8').write(html)
