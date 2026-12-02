import { render, screen } from "@testing-library/react-native";
import AxiosMockAdapter from "axios-mock-adapter";
import App from "../../App";
import api from "../../src/services/api";

const mock = new AxiosMockAdapter(api);

beforeEach(() => {
  mock.onGet("/next-api/?api=game&id=15").reply(200, {
    title: "Jogo inicial",
    image_url: "https://sujeitoprogramador.com/next-api/inicial.png",
  });
});

afterEach(() => {
  mock.reset();
});

describe("Aplicativo", () => {
  it("deve renderizar a tela inicial", async () => {
    // Arrange e Act
    await render(<App />);

    // Assert
    expect(await screen.findByText("App Contador")).toBeTruthy();
  });
});
