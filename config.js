/* =========================================================
   MIZULAB — CONFIGURAÇÕES EDITÁVEIS
   Edite apenas este arquivo para trocar contatos e projetos.
   ========================================================= */

window.MIZULAB = {

  /* ---------- WHATSAPP ----------
     Coloque o número com DDI + DDD + número, só dígitos.
     Exemplo: "5511987654321"  (55 = Brasil, 11 = DDD)
     Enquanto estiver vazio, os botões abrem o WhatsApp
     sem destinatário definido.                              */
  whatsapp: {
    numero: "5515991100200",   // (15) 99110-0200
    mensagem: "Olá, MizuLab! Vi o site de vocês e quero conversar sobre um site para o meu negócio."
  },

  /* ---------- E-MAIL (opcional) ----------
     Ex.: "contato@mizulab.com.br". Vazio = não aparece.     */
  email: "",

  /* ---------- REDES SOCIAIS (opcional) ----------
     Cole o link completo. Vazio = não aparece no site.      */
  redes: {
    instagram: "",
    linkedin: "",
    behance: "",
    tiktok: "",
    youtube: ""
  },

  /* ---------- PROJETOS DEMONSTRATIVOS ----------
     Cada item gera um cartão com uma prévia de site.
     Campos:
       categoria  - ramo do negócio (aparece no cartão)
       titulo     - nome do conceito
       tipo       - "Site institucional" | "Landing page" | "Loja virtual"
       filtro     - "institucional" | "landing" | "loja" (para os filtros)
       descricao  - o que o conceito mostra
       marca      - nome fictício que aparece dentro da prévia
       url        - endereço ilustrativo na barra do navegador
       chamada    - frase pequena acima do título da prévia
       titulo_site- título principal dentro da prévia
       botao      - texto do botão dentro da prévia
       layout     - "split" | "centered" | "shop" | "editorial"
       arte       - "sun" | "arch" | "blob" | "grid" | "plate"
       fonte      - "serif" | "sans"
       cores      - bg (fundo), fg (texto), ac (destaque), soft (apoio)
       imagem     - (opcional) caminho de uma imagem real do projeto,
                    ex.: "img/projeto-restaurante.jpg". Se preenchido,
                    substitui a prévia desenhada.                    */
  projetos: [
    {
      categoria: "Gastronomia",
      titulo: "Restaurante & bar",
      tipo: "Site institucional",
      filtro: "institucional",
      descricao: "Cardápio fácil de navegar, horários, mapa e reserva pelo WhatsApp em um toque.",
      marca: "Brasa Nobre",
      url: "seurestaurante.com.br",
      chamada: "Cozinha de brasa · Centro",
      titulo_site: "Fogo baixo, conversa longa.",
      botao: "Reservar mesa",
      layout: "split", arte: "sun", fonte: "serif",
      cores: { bg: "#1d1410", fg: "#f6e9d8", ac: "#e9a23b", soft: "#3a2a20" }
    },
    {
      categoria: "Saúde",
      titulo: "Clínica odontológica",
      tipo: "Site institucional",
      filtro: "institucional",
      descricao: "Especialidades, equipe, convênios e agendamento de avaliação em uma estrutura tranquila.",
      marca: "Clínica Lume",
      url: "suaclinica.com.br",
      chamada: "Odontologia para toda a família",
      titulo_site: "Cuidado que começa na primeira consulta.",
      botao: "Agendar avaliação",
      layout: "centered", arte: "arch", fonte: "sans",
      cores: { bg: "#f3f1ec", fg: "#1c2b27", ac: "#2f7a64", soft: "#dfe8e3" }
    },
    {
      categoria: "Moda",
      titulo: "Loja de roupas autorais",
      tipo: "Loja virtual",
      filtro: "loja",
      descricao: "Vitrine por coleções, página de produto com tamanhos e carrinho integrado a pagamento.",
      marca: "Rua Nove",
      url: "sualoja.com.br",
      chamada: "Coleção outono",
      titulo_site: "Tecidos que respiram.",
      botao: "Ver coleção",
      layout: "shop", arte: "blob", fonte: "sans",
      cores: { bg: "#efe6da", fg: "#161412", ac: "#c2410c", soft: "#e0d3c2" }
    },
    {
      categoria: "Serviços jurídicos",
      titulo: "Escritório de advocacia",
      tipo: "Site institucional",
      filtro: "institucional",
      descricao: "Áreas de atuação explicadas em linguagem simples e um caminho direto para o primeiro contato.",
      marca: "Pilar Advocacia",
      url: "seuescritorio.adv.br",
      chamada: "Direito empresarial e trabalhista",
      titulo_site: "Orientação jurídica sem juridiquês.",
      botao: "Falar com o escritório",
      layout: "editorial", arte: "grid", fonte: "serif",
      cores: { bg: "#2a1519", fg: "#f1e4d8", ac: "#d8b07a", soft: "#3f2328" }
    },
    {
      categoria: "Bem-estar",
      titulo: "Estúdio de treino",
      tipo: "Landing page",
      filtro: "landing",
      descricao: "Página única para divulgar turmas, horários e convidar para uma aula experimental.",
      marca: "Pulso Studio",
      url: "seuestudio.com.br",
      chamada: "Treino funcional em grupo",
      titulo_site: "Turma pequena, atenção individual.",
      botao: "Agendar aula",
      layout: "centered", arte: "blob", fonte: "sans",
      cores: { bg: "#121212", fg: "#f5f5f0", ac: "#b8a4ff", soft: "#24212e" }
    },
    {
      categoria: "Arquitetura",
      titulo: "Arquitetura e interiores",
      tipo: "Site institucional",
      filtro: "institucional",
      descricao: "Portfólio com fotos grandes, processo de trabalho explicado e formulário de briefing.",
      marca: "Casa Traço",
      url: "seuestudio.arq.br",
      chamada: "Residencial e comercial",
      titulo_site: "Projetos que cabem na sua rotina.",
      botao: "Ver portfólio",
      layout: "split", arte: "arch", fonte: "serif",
      cores: { bg: "#e8e2d6", fg: "#2b241c", ac: "#8a5a3b", soft: "#d6cbb8" }
    },
    {
      categoria: "Educação",
      titulo: "Curso livre",
      tipo: "Landing page",
      filtro: "landing",
      descricao: "Conteúdo do curso, perguntas frequentes e inscrição em uma página focada.",
      marca: "Oficina de Barro",
      url: "seucurso.com.br",
      chamada: "Cerâmica para iniciantes",
      titulo_site: "Aprenda a modelar do zero, no seu ritmo.",
      botao: "Quero me inscrever",
      layout: "split", arte: "plate", fonte: "serif",
      cores: { bg: "#f6e7d7", fg: "#3b1f12", ac: "#c4420d", soft: "#edd3bb" }
    },
    {
      categoria: "Alimentos",
      titulo: "Cafés especiais",
      tipo: "Loja virtual",
      filtro: "loja",
      descricao: "Catálogo por origem e torra, assinatura mensal e checkout simples no celular.",
      marca: "Grão Alto",
      url: "seucafe.com.br",
      chamada: "Torra semanal",
      titulo_site: "Cafés de pequenos produtores.",
      botao: "Comprar",
      layout: "shop", arte: "plate", fonte: "sans",
      cores: { bg: "#16201a", fg: "#efe9dc", ac: "#e6b85c", soft: "#233128" }
    }
  ]
};
