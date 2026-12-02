import { render, screen, userEvent } from "@testing-library/react-native";
import { Pratica } from "../../src/praticando/pratica";

describe("Componente de prática", () => {
  it("deve exibir uma mensagem de boas-vindas após o login", async () => {
    // Arrange
    const handleGetUserMock = jest.fn();
    const user = userEvent.setup();
    await render(<Pratica handleGetUser={handleGetUserMock} />);

    // Act
    await user.type(
      screen.getByPlaceholderText("Digite seu nome..."),
      "Matheus",
    );
    await user.press(screen.getByRole("button", { name: "Login" }));

    // Assert
    expect(screen.getByText("Bem-vindo, Matheus")).toBeTruthy();
    expect(handleGetUserMock).toHaveBeenCalledTimes(1);
  });

  it("não deve exibir uma mensagem quando o campo estiver vazio", async () => {
    // Arrange
    const handleGetUserMock = jest.fn();
    const user = userEvent.setup();
    await render(<Pratica handleGetUser={handleGetUserMock} />);

    // Act
    await user.press(screen.getByRole("button", { name: "Login" }));

    // Assert
    expect(screen.queryByText(/Bem-vindo/)).toBeNull();
    expect(handleGetUserMock).not.toHaveBeenCalled();
  });
});
