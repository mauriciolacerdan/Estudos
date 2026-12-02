# Estudos de Testes Automatizados (React Native)

App de estudos para praticar testes automatizados com Jest e Testing Library.

> Um teste automatizado garante que uma ação importante do app está sendo executada corretamente.

Vale escrever testes automatizados quando o custo de um erro é alto ou quando o código muda com frequência. O primeiro caso são as regras de negócio e fluxos críticos, como login, pagamento, cálculos e validações, onde uma falha causa prejuízo ou perda de confiança do usuário. O segundo são as partes do código que você altera com frequência: os testes avisam na hora se uma mudança quebrou algo que já funcionava (regressão), em vez de você descobrir manualmente.

Também compensa testar funções com lógica e casos extremos (valores vazios, nulos, limites), porque são baratas de testar e fáceis de errar. Outro caso é cada bug corrigido: escreva um teste que reproduz o erro, para ele não voltar. E, antes de refatorar um código sem testes, cubra o comportamento atual para ter segurança ao mexer.

Em compensação, o retorno é baixo em protótipos descartáveis, em telas puramente visuais que mudam o tempo todo e em código trivial, sem lógica, como um componente que só exibe um texto. Nesses casos o teste custa mais manutenção do que protege.

Na prática, comece pelos testes de unidade da lógica e pelos fluxos principais do usuário, que são os mais baratos e os que mais protegem, e só depois amplie a cobertura onde o risco justificar.

## Estrutura do projeto

```
.
├── App.tsx                  # Navegação entre as telas
├── assets/                  # Recursos estáticos
├── src/
│   ├── home/
│   │   └── index.tsx        # Tela inicial e exemplos de interface
│   ├── praticando/
│   │   └── pratica.tsx      # Exemplo de formulário e boas-vindas
│   ├── profile/
│   │   └── index.tsx        # Tela de perfil
│   └── services/
│       └── api.ts           # Cliente HTTP
├── __test__/
│   ├── app/
│   │   ├── App.test.tsx
│   │   ├── home.test.tsx
│   │   └── profile.test.tsx
│   └── praticando/
│       └── pratica.test.tsx
├── app.json                 # Configuração do Expo
├── index.ts                 # Ponto de entrada
├── jestSetupFile.js         # Mocks compartilhados de navegação
├── package.json             # Dependências e configuração do Jest
├── tsconfig.json            # Configuração do TypeScript
└── README.md
```

Os testes ficam em `__test__`, organizados por tela e funcionalidade.

## Como rodar

```bash
npm run test
```

## Padrão AAA

Estrutura padrão para escrever testes, em três etapas:

| Etapa   | Nome      | O que fazer                                                                   |
| ------- | --------- | ----------------------------------------------------------------------------- |
| Arrange | Organizar | Configurar o cenário: renderizar o componente, definir variáveis, criar mocks |
| Act     | Agir      | Executar o comportamento testado: clicar, digitar, chamar a função            |
| Assert  | Afirmar   | Verificar se o resultado ou o efeito foi o esperado (`expect`)                |

## Ferramentas

**Jest** é um framework de testes para JavaScript e TypeScript. Executa os testes, compara resultados, permite simular funções (mocks) e gera relatórios de cobertura.
[Documentação](https://jestjs-io.translate.goog/docs/getting-started?_x_tr_sl=en&_x_tr_tl=pt&_x_tr_hl=pt&_x_tr_pto=tc&_x_tr_hist=true)

**Testing Library** testa componentes de interface simulando o uso real: clicar em botões, preencher campos e verificar o que aparece na tela, em vez de checar detalhes internos do código.
[Documentação](https://testing-library.com/docs/react-native-testing-library/intro/)

## Instalação e configuração

- **React Native CLI:** o Jest já vem instalado.
- **Expo:** instalar e configurar conforme a [documentação](https://docs.expo.dev/develop/unit-testing/).
- **Testing Library:**

```bash
npm install --save-dev @testing-library/react-native
```

- **TypeScript (tipos):**

```bash
npm install --save-dev @types/jest @types/react-test-renderer
```

Configuração adicional no `package.json`: define o preset, quais arquivos `.ts` e `.tsx` entram na cobertura e o que ignorar.

```json
"jest": {
  "preset": "jest-expo",
  "setupFiles":[ //Serve para os testes de ReactNavigation.
      "<rootDir>/JestSetupFile.js"
    ],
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
```

### ReactNavigation

O `setupFiles` do Jest aponta para `jestSetupFile.js`, que configura os mocks de navegação usados pelos testes.

## O que está coberto nos testes

| Grupo               | Conceito praticado                                             |
| ------------------- | -------------------------------------------------------------- |
| Matchers básicos    | `toBe`, `toBeGreaterThan`, `toBeLessThan`                      |
| Aplicativo          | Renderização da tela inicial com `screen`                      |
| Contador            | `fireEvent.press`, `getByTestId`                               |
| Título              | Props e verificação de estilo (`toMatchObject`)                |
| Mensagem            | Timers falsos (`useFakeTimers`, `advanceTimersByTime`) e `act` |
| Formulário de login | `changeText`, `getByPlaceholderText`, `queryByText`            |
| API                 | Sucesso e falha de requisições HTTP                            |
| Prática             | Entrada de texto e mensagem de boas-vindas                     |
| Perfil e navegação  | Conteúdo da tela e retorno/navegação                           |

## Referências

- Matchers do Jest: [documentação](https://jestjs-io.translate.goog/docs/using-matchers?_x_tr_sl=en&_x_tr_tl=pt&_x_tr_hl=pt&_x_tr_pto=tc&_x_tr_hist=true)
