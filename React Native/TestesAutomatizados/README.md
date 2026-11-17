# Esse é um app de estudos de testes automatizados

#### O teste automatizado serve para garantir que uma ação importante esta sendo executada corretamente


E usamos o padrão AAA (Arrange, Act, Assert — ou Organizar, Agir, Afirmar) é uma estrutura lógica e padronizada amplamente utilizada para escrever testes automatizados, especialmente testes de unidade. Ele divide cada teste em três etapas claras e sequenciais:
As 3 Etapas do AAA
• Arrange (Organizar / Preparar):
• É a fase de configuração do cenário do teste.
• Você instancia objetos, define variáveis de entrada, configura mocks/dublês de teste e prepara as pré-condições necessárias para que o código rode.
• Act (Agir / Executar):
• É a execução do comportamento que está sendo testado.
• Você chama o método, a função ou a rota específica passando os parâmetros preparados no passo anterior.
• Assert (Afirmar / Verificar):
• É a validação do re sultado.
• Você verifica se o retorno, o estado do objeto ou o efeito colateral foi exatamente o esperado (usando funções de asserção como assertEquals, expect, etc.).

A Jest é uma biblioteca/framework de testes JavaScript e TypeScript utilizada para executar testes automatizados no código. Ela permite verificar se funções, componentes e funcionalidades estão funcionando corretamente, identificando erros antes que cheguem ao usuário. Oferece recursos como execução de testes, comparação de resultados, simulação de funções (mocks) e geração de relatórios de cobertura.
Documentação do JEST: https://jestjs-io.translate.goog/docs/getting-started?_x_tr_sl=en&_x_tr_tl=pt&_x_tr_hl=pt&_x_tr_pto=tc&_x_tr_hist=true
react native cli ja vem instalado

para expo: https://docs.expo.dev/develop/unit-testing/
Tem que baixar e fazer as configurações de acordo com a documentação.
para o typescript eu instalei tambem: npm install --save-dev @types/jest @types/react-test-renderer
Alem disso eu adicionei essas coisas do package tambem, sao configurações especificas para estudar como a de olhar dentro de cada arquivo que seja ts ou tsx e coisas para ignorar:
"jest": {
"preset": "jest-expo",
"transformIgnorePatterns": [
"node_modules/(?!((jest-)?react-native|@react-native(-community)?)|expo(nent)?|@expo(nent)?/.*|@expo-google-fonts/.*|react-navigation|@react-navigation/.*|@sentry/react-native|native-base|react-native-svg)"
],
"collectCoverage": true,
"collectCoverageFrom": [
"**/*.{ts,tsx}",
"!**/coverage/**",
"!**/node_modules/**",
"!**/babel.config.js",
"!**/jest.setup.js"
]
}

Continuando:

### na _tests_ é aonde criei os testes que la tem o App.test.tsx e title...
A organização dos testes pode ser feito tanto pela pasta testes que tem os testes quanto dentro da pasta de uma tela por exemplo

para rodar o teste basta rodar: npm run test

Para testar os componentes foi usado essas duas bibliotecas:
A Testing Library é uma biblioteca utilizada para testar componentes de interface, especialmente em aplicações React e React Native. Ela permite simular as interações de um usuário com a aplicação, como clicar em botões, preencher campos e verificar se determinados textos ou elementos estão sendo exibidos corretamente. Seu principal objetivo é testar a aplicação considerando a experiência real do usuário, em vez de verificar apenas detalhes internos do código.
https://testing-library.com/docs/react-native-testing-library/intro/
instalação: npm install --save-dev @testing-library/react-native
