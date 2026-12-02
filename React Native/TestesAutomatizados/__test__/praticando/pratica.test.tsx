import { render, fireEvent } from "@testing-library/react-native";
import { Pratica } from "../../src/praticando/pratica";

describe("Welcome Component tests", () => {
  it("deve exibir uma mensagem de boas-vindas ao pressionar o botão de login", async () => {
    const handleGetUserMock = jest.fn();
    const { getByPlaceholderText, getByText } = await render(
      <Pratica handleGetUser={handleGetUserMock} />,
    );

    const input = getByPlaceholderText("Digite seu nome...");
    fireEvent.changeText(input, "Matheus");

    const button = getByText(/Login/i); // /Login/i dessa forma deixa de ser case sensitive
    fireEvent.press(button);

    expect(getByText("Bem vindo Matheus")).toBeTruthy();
    expect(handleGetUserMock).toHaveBeenCalled();
  });

  it("não deve exibir mensagem de boas-vindas quando o campo de entrada estiver vazio e o botão de login for pressionado", async () => {
    const handleGetUserMock = jest.fn();
    const { getByText, queryByText } = await render(
      <Pratica handleGetUser={handleGetUserMock} />,
    );

    const loginButton = getByText(/login/i);
    fireEvent.press(loginButton);

    const message = queryByText(/Bem vindo/);
    expect(message).toBeNull();
    expect(handleGetUserMock).not.toHaveBeenCalled();
  });
});
