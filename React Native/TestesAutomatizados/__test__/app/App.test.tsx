import { render, waitFor } from "@testing-library/react-native";
import App from "../../App";
import { NavigationContainer } from "@react-navigation/native";

beforeEach(() => {
  //Limpa os mocks em cada teste
  jest.clearAllMocks();
  jest.resetAllMocks();
});

// ========== Teste de renderização do component APP ==========
describe("App component", () => {
  it("should check render app component", async () => {
    await waitFor(() => {
      render(
        <NavigationContainer>
          <App />
        </NavigationContainer>,
      );
    });
  });
});
