// Essa é a tela de configurações dos testes
import { render, fireEvent } from "@testing-library/react-native";
import App from "../../App";

it("Test exemplo" /*descrição do teste*/, () => {
  // Exemplo de teste:
  const num1 = 10;
  const num2 = 20;
  const sum = num1 + num2;
  expect(1).toBe(1);
  expect(sum).toBe(30); // eu espero que a soma de num1 e num2 seja 30 e é feito o teste para ver o resultado, e caso de falha no teste ele avisa a linha e detalhes da falha no terminal
  expect(sum).toBeGreaterThan(20); // esse espera que o numero dentro do sum seja maior que 20
  expect(sum).toBeGreaterThan(50); // esse espera que o numero dentro do sum seja menor que 50

  // Nas documentações das bibliotecas que esta no readme tem mais opções de testes: https://jestjs-io.translate.goog/docs/using-matchers?_x_tr_sl=en&_x_tr_tl=pt&_x_tr_hl=pt&_x_tr_pto=tc&_x_tr_hist=true
});

// No describe voce pode rodar varios testes it para ficar mais organizadoo e melhor em vez de criar testes soutos
describe("App componente testes", () => {
  it("should Test render App component", async () => {
    const { getByText } = await render(<App />); //passando o app para ser renderizado dentro do teste / o getByText pega o texto e é assincrono entao precisa colocar async await
    expect(getByText("App Testes automatizados")).toBeTruthy(); // espero que tenha um texto especifico dentro do App
  });

  // Teste la do App.tsx testID="counter"
  // Seguindo o padão AAA, Triple A: Configuração, Ação, A(espera)
  it("deve alterar o contador ao pressionar o botão", async () => {
    // Configuração:
    const { getByText, getByTestId } = await render(<App />);//renderizar o componente do app, o getByText pega o texto e o outro pega pelo ID e é assincrono entao precisa colocar async await

    // Ação: 
    const button = getByText("+"); // pega na interface um elemento que tem o + e coloca dentro da variavel do button
    fireEvent.press(button); // Fazendo clique no button
    fireEvent.press(button); // Fazendo segundo clique

    // Verificar:
    const counterText = getByTestId("counter"); // pegando o elemento pelo ID
    expect(counterText.props.children).toBe(2); //espero que o elemento dentro desse texto seja igual a 2 pois deu 2 cliques
  });
  it("deve diminuir o contador ao clicar no botão", async () => {
    const { getByText, getByTestId } = await render(<App />);

    const button = getByText("-");
    fireEvent.press(button);

    const counterText = getByTestId("counter");

    expect(counterText.props.children).toBe(-1);
  });
});
