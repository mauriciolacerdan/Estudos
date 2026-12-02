import { fireEvent, render, screen } from "@testing-library/react-native";
import { Profile } from "../../src/profile";

const { mockGoBack } = require("../../jestSetupFile") as {
  mockGoBack: jest.Mock;
};

beforeEach(() => {
  jest.clearAllMocks();
});

describe("Perfil", () => {
  it("deve voltar para a tela anterior ao pressionar o botão", async () => {
    // Arrange
    await render(<Profile />);

    // Act
    await fireEvent.press(screen.getByRole("button", { name: "Voltar" }));

    // Assert
    expect(mockGoBack).toHaveBeenCalledTimes(1);
  });

  it("deve renderizar o título e o nome recebido pela rota", async () => {
    // Arrange e Act
    await render(<Profile />);

    // Assert
    expect(screen.getByText("Página de perfil.")).toBeTruthy();
    expect(screen.getByText("Maurício Lacerda")).toBeTruthy();
  });
});
