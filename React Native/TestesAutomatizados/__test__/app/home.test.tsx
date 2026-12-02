import {
  render,
  fireEvent,
  screen,
  act,
  waitFor,
} from "@testing-library/react-native";
import { useNavigation } from "@react-navigation/native";
import { NativeStackNavigationProp } from "@react-navigation/native-stack";
import { StackParamList } from "../../App";
import Home from "../../src/home/index";

beforeEach(() => {
  jest.clearAllMocks();
});

// ========== Exemplo de matchers do Jest ==========
// Mais matchers: https://jestjs.io/docs/using-matchers
it("exemplo de matchers básicos", () => {
  const num1 = 10;
  const num2 = 20;
  const soma = num1 + num2;
  expect(soma).toBe(30); // igualdade exata
  expect(soma).toBeGreaterThan(20); // maior que 20
  expect(soma).toBeLessThan(50); // menor que 50
});

// describe agrupa testes relacionados; it define cada teste
// Padrão AAA: Arrange (preparar), Act (agir), Assert (verificar)

// ========== Renderização do Home ==========
describe("Home", () => {
  it("deve renderizar o título do Home", async () => {
    // Arrange:
    await render(<Home />);
    // Assert:
    expect(screen.getByText("Home Contador")).toBeTruthy();
  });
});

// ========== Contador ==========
describe("Contador", () => {
  it("deve incrementar o contador ao pressionar +", async () => {
    // Arrange:
    await render(<Home />);

    // Act:
    await fireEvent.press(screen.getByText("+"));
    await fireEvent.press(screen.getByText("+"));

    // Assert: getByTestId localiza o elemento pelo testID definido no Home.tsx:
    expect(screen.getByTestId("counter").props.children).toBe(2);
  });

  it("deve decrementar o contador ao pressionar -", async () => {
    await render(<Home />);
    await fireEvent.press(screen.getByText("-"));
    expect(screen.getByTestId("counter").props.children).toBe(-1);
  });
});

// ========== Título (recebido por props) ==========
describe("Componente Título", () => {
  it("deve renderizar o título recebido por props", async () => {
    await render(<Home title="Sujeito" />);
    expect(screen.getByText("Sujeito")).toBeTruthy();
  });

  it("deve aplicar o estilo esperado ao título", async () => {
    await render(<Home title="Sujeito" />);
    // toMatchObject verifica apenas as propriedades informadas:
    expect(screen.getByText("Sujeito").props.style).toMatchObject({
      fontSize: 28,
      color: "red",
      marginBottom: 20,
    });
  });
});

// ========== Mensagem com timer ==========
describe("Mensagem", () => {
  // Timers falsos controlam o setTimeout do Home sem esperar o tempo real
  beforeEach(() => {
    jest.useFakeTimers();
  });
  afterEach(() => {
    jest.useRealTimers();
  });
  it("deve trocar a mensagem após clicar em Acessar e esperar 1 segundo", async () => {
    // Arrange:
    await render(<Home />);
    expect(screen.getByTestId("message").props.children).toBe("Aguardando...");

    // Act: primeiro clica (agenda o timeout), depois avança o relógio:
    await fireEvent.press(screen.getByText("Acessar"));
    await act(async () => {
      jest.advanceTimersByTime(1000);
    });

    // Assert:
    expect(screen.getByTestId("message").props.children).toBe(
      "Bem vindo Matheus",
    );
  });
});

// ========== Formulário de login ==========
describe("Formulário de login", () => {
  it("deve autorizar o login com email e senha corretos", async () => {
    // Arrange: getByPlaceholderText localiza o input pelo placeholder
    await render(<Home />);
    const emailInput = screen.getByPlaceholderText("Digite seu email");
    const senhaInput = screen.getByPlaceholderText("Digite sua senha");

    // Act
    await fireEvent.changeText(emailInput, "teste@teste.com");
    await fireEvent.changeText(senhaInput, "123123");
    await fireEvent.press(screen.getByText("Login"));

    // Assert
    expect(screen.getByText("Login autorizado!")).toBeTruthy();
  });

  it("não deve autorizar o login com email incorreto", async () => {
    await render(<Home />);
    await fireEvent.changeText(
      screen.getByPlaceholderText("Digite seu email"),
      "outro@teste.com",
    );
    await fireEvent.changeText(
      screen.getByPlaceholderText("Digite sua senha"),
      "123123",
    );
    await fireEvent.press(screen.getByText("Login"));

    // queryByText retorna null se não encontrar (getByText lançaria erro).
    // Use query* para afirmar que algo NÃO está na tela.
    expect(screen.queryByText("Login autorizado!")).toBeNull();
  });
});

// ========== Testes requisições http ==========
import AxiosMockAdapter from "axios-mock-adapter"; //O AxiosMockAdapter simula respostas de uma API sem precisar de um backend real.
import api from "../../src/services/api";
const mock = new AxiosMockAdapter(api); //Criando mock da api
describe("Game component tests", () => {
  afterEach(() => {
    mock.reset(); //Limpa o mock após cada teste
  });

  it("Renderiza os dados do jogo corretamente na chamada da API.", async () => {
    mock.onGet("/next-api/?api=game&id=15").reply(200, {
      //Fazendo uma requisição do tipo GET na URL, retornando o status 200 (sucesso) e os dados apresentados abaixo:
      title: "Jogo Mock Teste",
      image_url: "https://sujeitoprogramador.com/next-api/foto15.png",
    });

    const { getByText, getByTestId } = await render(<Home />);

    // Assertw
    await waitFor(() => {
      expect(getByText("Jogo Mock Teste")).toBeTruthy();
      expect(getByTestId("avatarGame").props.source.uri).toBe(
        "https://sujeitoprogramador.com/next-api/foto15.png",
      );
    });
  });

  it("Deve exibir uma mensagem de erro quando a chamada da API falhar.", async () => {
    mock.onGet("/next-api/?api=game&id=15").networkError(); // networkError é simulação de erro na internet.
    const { findByText } = await render(<Home />);

    //Esperar pela mensagem de erro na tela.
    const erroMessage = await findByText("Erro ao buscar dados");
    expect(erroMessage).toBeTruthy();
  });

  it("Deve renderizar os dados do jogo ao clicar no botão", async () => {
    mock.onGet("/next-api/?api=game&id=2").reply(200, {
      title: "Grand Theft Auto V",
      image_url: "https://sujeitoprogramador.com/next-api/foto2.png",
    });

    const { getByText, getByTestId } = await render(<Home />);
    const button = getByText("Mudar game");

    fireEvent.press(button);

    await waitFor(() => {
      expect(getByText("Grand Theft Auto V")).toBeTruthy();
      expect(getByTestId("avatarGame").props.source.uri).toBe(
        "https://sujeitoprogramador.com/next-api/foto2.png",
      );
    });
  });

  it("Deve exibir uma mensagem de erro quando a chamada da API falhar.", async () => {
    mock.onGet("/next-api/?api=game&id=2").networkError();

    const { getByText, findByText } = await render(<Home />);
    const button = getByText("Mudar game");

    fireEvent.press(button);

    const errorMessage = await findByText("Erro ao buscar dados");
    expect(errorMessage).toBeTruthy();
  });

  it("deve renderizar o componente pratica", async () => {
    const { getByPlaceholderText, getByText } = await render(<Home />);

    const input = getByPlaceholderText("Digite seu nome...");
    const loginButton = getByText(/login/i);

    fireEvent.changeText(input, "Lucas");
    fireEvent.press(loginButton);

    expect(input).toBeTruthy();
    expect(loginButton).toBeTruthy();
  });
});

// ========== Testes React Navigation ==========
describe("Testes React Navigation", () => {
  // Testando useNavigation com useRoute:
  it("deve navegar para a tela de Perfil quando o botão for pressionado e levar parametros", async () => {
    const { getByText } = await render(<Home />);

    const button = getByText("Perfil");
    fireEvent.press(button);

    const { navigate } =
      useNavigation<NativeStackNavigationProp<StackParamList>>();

    await waitFor(() => {
      expect(navigate).toHaveBeenCalledWith("profile", {
        name: "Maurício Lacerda", // testando o envio do parametro
      });
    });
  });
});

// ========== Tem como fazer varios outros testes que esta na documentação, inclusive de função ==========
