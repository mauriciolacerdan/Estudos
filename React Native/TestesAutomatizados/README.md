# Estudos de Testes Automatizados (React Native)

App de estudos para praticar testes automatizados com Jest e Testing Library.

> Um teste automatizado garante que uma ação importante do app está sendo executada corretamente.

## Estrutura do projeto

```
.
├── App.tsx                  # Tela de estudo (contador, título, mensagem com timer, login)
├── src/
│   └── __tests__/
│       └── App.test.tsx     # Testes do App, agrupados por funcionalidade
├── package.json             # Dependências e configuração do Jest
└── README.md
```

Os testes podem ficar em uma pasta `__tests__` central ou dentro da pasta de cada tela.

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

## O que está coberto nos testes

| Grupo               | Conceito praticado                                             |
| ------------------- | -------------------------------------------------------------- |
| Matchers básicos    | `toBe`, `toBeGreaterThan`, `toBeLessThan`                      |
| App                 | Renderização e `getByText`                                     |
| Contador            | `fireEvent.press`, `getByTestId`                               |
| Título              | Props e verificação de estilo (`toMatchObject`)                |
| Mensagem            | Timers falsos (`useFakeTimers`, `advanceTimersByTime`) e `act` |
| Formulário de login | `changeText`, `getByPlaceholderText`, `queryByText`            |

## Referências

- Matchers do Jest: [documentação](https://jestjs-io.translate.goog/docs/using-matchers?_x_tr_sl=en&_x_tr_tl=pt&_x_tr_hl=pt&_x_tr_pto=tc&_x_tr_hist=true)
