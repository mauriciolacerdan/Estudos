import { fireEvent, render } from "@testing-library/react-native";
import { Form } from "../../src/Form";

describe("Component Form", () => {
  it("should call handleLogin with the username and password when button pressed", async () => {
    const { getByText, getByPlaceholderText } = await render(<Form />);

    const emailInput = getByPlaceholderText("Digite seu email"); // No getByPlaceholderText Voce pega a referencia do input pelo placeholder
    const passwordInput = getByPlaceholderText("Digite sua senha");
    const button = getByText("Login");

    fireEvent.changeText(emailInput, "teste@teste.com"); // Ação de digitar no input
    fireEvent.changeText(passwordInput, "123123");

    fireEvent.press(button); // Ação de pressionar o botão

    expect(getByText("Login autorizado!")).toBeTruthy(); // Espero que depois dessas ações tenha um Text Login autorizado, que seja verdadeiro
  });

  // Nesse exemplo abaixo mostra de outra forma:
  it("should check render text user", async () => {
    const { getByText, getByPlaceholderText, queryByText } = await render(
      <Form />,
    );
    const emailInput = getByPlaceholderText("Digite seu email");
    const passwordInput = getByPlaceholderText("Digite sua senha");
    const button = getByText("Login");
    fireEvent.changeText(emailInput, "matheus@matheus.com");
    fireEvent.changeText(passwordInput, "123123");
    fireEvent.press(button);

    const textUser = queryByText("Login autorizado!"); // queryByText retorna nulo caso falha o teste e nao retorna como falha para fazer aas expectativas abaixo:
    expect(textUser).not.toBeTruthy();
    expect(textUser).toBeNull(); // Ou dessa forma
  });
});
